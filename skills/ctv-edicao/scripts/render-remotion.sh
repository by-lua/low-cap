#!/bin/bash
# Render de criativo no Remotion SEM perder qualidade (medido 13/11/2026: padrão 37,3 dB × estes ajustes 40,0 dB contra o clipe original).
# uso: render-remotion.sh <pasta-do-projeto-remotion> <props.json> <saida.mp4> [escala=1] [composição=Criativo]
#   escala 1 = FINAL 1080x1920 · 0,667 = prévia 720x1280 (nunca 0,4: parece "baixa qualidade" por si só)
# O áudio passa por limitador de pico (-3 dBFS, true peak ≤ -2) sem recodificar o vídeo.
set -e
P="$1"; PROPS="$2"; OUT="$3"; SC="${4:-1}"; COMP="${5:-Criativo}"
cd "$P"
RAW="${OUT%.mp4}-raw.mp4"
nice -n 15 npx remotion render src/index.ts "$COMP" "$RAW" --props="$PROPS" --scale="$SC" --concurrency=1 --offthreadvideo-cache-size-in-bytes=536870912 --offthreadvideo-threads=1 \
  --image-format=png --pixel-format=yuv420p --color-space=bt709 --crf=14 --x264-preset=slow 2>&1 | tail -1
ffmpeg -v quiet -y -i "$RAW" -c:v copy -af "alimiter=limit=0.708:attack=3:release=50:level=disabled" -c:a aac -b:a 192k "$OUT" && rm "$RAW"
ffprobe -v error -show_entries stream=width,height,pix_fmt,color_space,color_range -of csv=p=0 "$OUT" | head -1
