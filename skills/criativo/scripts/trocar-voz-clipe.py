#!/usr/bin/env python3
"""Converte a voz de um clipe inteiro com ElevenLabs e preserva seu vídeo original."""
import argparse
import json
import os
from pathlib import Path
import subprocess

import requests


def run(*args):
    subprocess.run(args, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)


def duration(path):
    return float(subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "csv=p=0", str(path)
    ], text=True).strip())


def post_audio(url, audio, key, fields=None):
    with audio.open("rb") as handle:
        response = requests.post(
            url,
            headers={"xi-api-key": key, "Accept": "audio/mpeg"},
            data=fields or {}, files={"audio": (audio.name, handle, "audio/wav")},
            timeout=300,
        )
    if not response.ok:
        raise RuntimeError(f"ElevenLabs HTTP {response.status_code}: {response.text[:500]}")
    return response.content


parser = argparse.ArgumentParser()
parser.add_argument("source", type=Path)
parser.add_argument("destination", type=Path)
parser.add_argument("--isolate", action="store_true")
args = parser.parse_args()
key = os.environ["ELEVENLABS_API_KEY"]
voice = os.environ.get("VOZ_ID") or Path(os.environ["VOZ_ID_ARQUIVO"]).read_text().strip()  # id da voz clonada da oferta/idioma (ex.: VOZ_ID_ARQUIVO=<oferta>/criativos/_producao/voz-neutra/voz-id.txt)
args.destination.parent.mkdir(parents=True, exist_ok=True)
work = args.destination.parent / (args.destination.stem + "-voz")
work.mkdir(exist_ok=True)
raw = work / "original.wav"
run("ffmpeg", "-y", "-i", str(args.source), "-vn", "-ac", "1", "-ar", "44100", str(raw))
input_audio = raw
if args.isolate:
    isolated = work / "isolado.mp3"
    isolated.write_bytes(post_audio("https://api.elevenlabs.io/v1/audio-isolation", raw, key))
    input_audio = isolated
    print("música isolada", isolated)
with input_audio.open("rb") as handle:
    response = requests.post(
        f"https://api.elevenlabs.io/v1/speech-to-speech/{voice}?output_format=mp3_44100_128",
        headers={"xi-api-key": key, "Accept": "audio/mpeg"},
        data={"model_id": "eleven_multilingual_sts_v2", "voice_settings": json.dumps({"stability": 0.5, "similarity_boost": 0.85})},
        files={"audio": (input_audio.name, handle, "audio/mpeg" if input_audio.suffix == ".mp3" else "audio/wav")},
        timeout=300,
    )
if not response.ok:
    raise RuntimeError(f"ElevenLabs HTTP {response.status_code}: {response.text[:500]}")
converted = work / "convertido.mp3"
converted.write_bytes(response.content)
original_length, new_length = duration(args.source), duration(converted)
if abs(original_length - new_length) > 0.45:
    raise RuntimeError(f"duração da voz mudou: clipe {original_length:.2f}s, voz {new_length:.2f}s")
run("ffmpeg", "-y", "-i", str(args.source), "-i", str(converted),
    "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac",
    "-af", "apad", "-t", str(original_length), str(args.destination))
print("pronto", args.destination, f"{original_length:.2f}s", f"voz {new_length:.2f}s")
