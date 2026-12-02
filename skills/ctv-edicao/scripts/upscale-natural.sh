#!/usr/bin/env bash
# Upscale natural de clipe 360p: Real-ESRGAN (local, GPU) dosado com Lanczos, nitidez leve e grão fino.
# Uso: upscale-natural.sh <entrada-360.mp4> <saida.mp4> [dose 0-100, padrão 50]
set -euo pipefail

IN=$(realpath "$1")
OUT=$(realpath -m "$2")
DOSE=${3:-50}
ESR="$HOME/Applications/realesrgan"

[ -e "$OUT" ] && { echo "Já existe, não sobrescrevo: $OUT" >&2; exit 1; }

TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT
mkdir "$TMP/in" "$TMP/ai"

FPS=$(ffprobe -v error -select_streams v:0 -show_entries stream=r_frame_rate -of csv=p=0 "$IN")
ffmpeg -v error -i "$IN" -fps_mode passthrough "$TMP/in/%05d.png"
"$ESR/realesrgan-ncnn-vulkan" -i "$TMP/in" -o "$TMP/ai" -n realesrgan-x4plus -s 4 -m "$ESR/models" -f png >"$TMP/esr.log" 2>&1 \
  || { tail -20 "$TMP/esr.log" >&2; exit 1; }
[ "$(ls "$TMP/in" | wc -l)" = "$(ls "$TMP/ai" | wc -l)" ] || { echo "Faltam quadros no upscale" >&2; exit 1; }

A=$(awk -v d="$DOSE" 'BEGIN{printf "%.2f", d/100}')
ffmpeg -v error -framerate "$FPS" -i "$TMP/ai/%05d.png" -framerate "$FPS" -i "$TMP/in/%05d.png" -i "$IN" \
  -filter_complex "[0]scale=1080:1920:flags=lanczos,format=gbrp[a];[1]scale=1080:1920:flags=lanczos,format=gbrp[b];[a][b]blend=all_expr='A*$A+B*(1-$A)',scale=out_color_matrix=bt601:out_range=tv,format=yuv420p,cas=0.25,noise=c0s=4:c0f=t+u[v]" \
  -map "[v]" -map 2:a? -c:v libx264 -preset slow -crf 15 -colorspace smpte170m -color_range tv -c:a copy "$OUT"
echo "OK: $OUT"
