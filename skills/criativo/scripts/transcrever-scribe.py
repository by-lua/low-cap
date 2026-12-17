#!/usr/bin/env python3
"""Transcreve um áudio/vídeo com Scribe e salva palavras com timestamps."""
import argparse
import json
import os
from pathlib import Path
import subprocess

import requests

parser = argparse.ArgumentParser()
parser.add_argument("source", type=Path)
parser.add_argument("output", type=Path)
args = parser.parse_args()
args.output.parent.mkdir(parents=True, exist_ok=True)
audio = args.output.with_suffix(".mp3")
subprocess.run(["ffmpeg", "-y", "-i", str(args.source), "-vn", "-ac", "1", "-ar", "44100", str(audio)],
               check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
with audio.open("rb") as handle:
    response = requests.post(
        "https://api.elevenlabs.io/v1/speech-to-text",
        headers={"xi-api-key": os.environ["ELEVENLABS_API_KEY"]},
        data={"model_id": "scribe_v1", "language_code": "spa", "timestamps_granularity": "word"},
        files={"file": (audio.name, handle, "audio/mpeg")}, timeout=300,
    )
if not response.ok:
    raise RuntimeError(f"Scribe HTTP {response.status_code}: {response.text[:500]}")
data = response.json()
args.output.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
print(data.get("text", ""))
