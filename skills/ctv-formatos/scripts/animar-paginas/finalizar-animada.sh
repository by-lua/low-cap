#!/usr/bin/env bash
# uso: finalizar-animada.sh <video-sem-audio.mp4> <trilha.wav|mp3> <saida.mp4> [duracao=13.2]
# Fecha uma imagem animada 4:5: junta a trilha (obrigatória, regra 16/11/2026), fade-in 0,4 s e fade-out 1 s,
# normaliza para yuv420p/bt709/tv (o Remotion cru sai yuvj420p/bt470bg) e confere 1080x1350 + áudio + nível.
set -euo pipefail
V=$(realpath "$1"); T=$(realpath "$2"); OUT=$(realpath -m "$3"); D=${4:-13.2}
FO=$(python3 -c "print(max(0,$D-1.0))")
ffmpeg -y -v error -i "$V" -i "$T" -map 0:v -map 1:a \
  -vf "scale=in_range=auto:out_color_matrix=bt709:out_range=tv,format=yuv420p" \
  -c:v libx264 -crf 14 -preset slow -colorspace bt709 -color_primaries bt709 -color_trc bt709 \
  -c:a aac -b:a 192k -af "afade=t=in:d=0.4,afade=t=out:st=$FO:d=1.0" -t "$D" "$OUT"
S=$(ffprobe -v error -select_streams v:0 -show_entries stream=width,height,pix_fmt,color_space -of csv=p=0 "$OUT")
A=$(ffprobe -v error -select_streams a:0 -show_entries stream=codec_name -of csv=p=0 "$OUT")
M=$(ffmpeg -hide_banner -i "$OUT" -af volumedetect -f null - 2>&1 | grep mean_volume | sed 's/.*mean_volume: //')
echo "OK $OUT | $S | audio=$A | media=$M"
case "$S" in 1080,1350,yuv420p,bt709) ;; *) echo "FAIL formato inesperado: $S"; exit 1;; esac
[ -n "$A" ] || { echo "FAIL sem áudio"; exit 1; }
