#!/usr/bin/env python3
"""Tela dividida (formato F): corta a cauda do clipe da expert, monta expert + material em 2 metades (expert EM CIMA com --expert-top, ou embaixo), emenda DESFOCADA e legenda karaoke.
Uso: tela-dividida-abertura.py <clipe-expert.mp4> <saida.mp4> --duration <s> --top <take-material.mp4> [--expert-top] [--crop-y 300]
(clipe 720x1280 em plano ABERTO; recorte 720x640 = 9:8 sem distorcer; crop-y ~300 mantem a cabeca com folga)"""
import argparse
import os
from pathlib import Path
import subprocess

parser = argparse.ArgumentParser()
parser.add_argument("source", type=Path)
parser.add_argument("output", type=Path)
parser.add_argument("--duration", type=float, required=True)
parser.add_argument("--top", type=Path, help="video de takes/material da metade que NAO e a expert")
parser.add_argument("--expert-top", action="store_true", help="expert EM CIMA e material embaixo (padrao: expert embaixo)")
parser.add_argument("--crop-y", type=int, default=300, help="y do recorte 720x640 do clipe da expert (plano aberto: ~300)")
args = parser.parse_args()
args.output.parent.mkdir(parents=True, exist_ok=True)
here = Path(__file__).resolve().parent
work = args.output.parent
cut = work / "abertura-corte.mp4"
subprocess.run(["ffmpeg", "-y", "-i", str(args.source), "-t", str(args.duration),
                "-c:v", "copy", "-c:a", "aac", str(cut), "-loglevel", "error"], check=True)
scribe = work / "abertura-scribe.json"
subprocess.run(["python3", str(here / "transcrever-scribe.py"), str(cut), str(scribe)], check=True)
ass = work / "abertura.ass"
y = 960 if args.top else 1344
subprocess.run(["python3", str(here / "legenda-karaoke-ass.py"),
                str(scribe), str(ass), "0", str(args.duration), str(y)], check=True)
if args.top:
    raw = work / "abertura-split-sem-legenda.mp4"
    filt = (
        "[0:v]scale=1080:1920,crop=1080:960:0:480,setsar=1[top];"
        f"[1:v]crop=720:640:0:{args.crop_y},scale=1080:960,setsar=1[bottom];"
        + ("[bottom][top]vstack=inputs=2,split[base][s];" if args.expert_top else "[top][bottom]vstack=inputs=2,split[base][s];") +
        "[s]crop=1080:200:0:860,gblur=sigma=22[bl];"
        "color=c=white:s=1080x200,format=gray,geq=lum='255*(1-abs(Y-100)/100)'[m];"
        "[bl][m]alphamerge[blm];[base][blm]overlay=0:860[v]"
    )
    subprocess.run(["ffmpeg", "-y", "-stream_loop", "-1", "-i", str(args.top),
                    "-i", str(cut), "-filter_complex", filt, "-map", "[v]", "-map", "1:a:0",
                    "-t", str(args.duration), "-r", "30", "-c:v", "libx264", "-crf", "17",
                    "-pix_fmt", "yuv420p", "-c:a", "aac", str(raw), "-loglevel", "error"], check=True)
else:
    raw = cut
subprocess.run(["ffmpeg", "-y", "-i", str(raw),
                "-vf", f"scale=1080:1920,ass='{ass}'", "-c:v", "libx264",
                "-crf", "17", "-pix_fmt", "yuv420p", "-c:a", "aac",
                str(args.output), "-loglevel", "error"], check=True)
print("abertura pronta", args.output)
