#!/usr/bin/env bash
# uso: TRILHA=<trilha.mp3> [LEVEL_DB=-41] [TRILHA_SS=20] BACKUP_DIR=<pasta> trocar-trilha.sh <animada.mp4> [...]
# Troca o áudio de imagens animadas pela trilha padrão (meditação, média -41 dB, fade-in 0,6 s / fade-out 1,25 s). Vídeo NÃO é recodificado.
# O arquivo original vai para BACKUP_DIR (nome = pasta-pai + arquivo) antes de ser trocado. Pessoa, 22/11/2026.
set -uo pipefail
[ -f "${TRILHA:-}" ] || { echo "FAIL defina TRILHA"; exit 1; }
[ -n "${BACKUP_DIR:-}" ] || { echo "FAIL defina BACKUP_DIR"; exit 1; }
mkdir -p "$BACKUP_DIR"; SS="${TRILHA_SS:-20}"; LV="${LEVEL_DB:--41}"
M=$(ffmpeg -hide_banner -ss "$SS" -t 60 -i "$TRILHA" -af volumedetect -vn -f null - 2>&1 | sed -n 's/.*mean_volume: \(-\?[0-9.]*\) dB.*/\1/p' | head -1)
for F in "$@"; do
  F=$(realpath "$F"); D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$F")
  # ganho medido no trecho exato que vai entrar (duração do vídeo)
  M=$(ffmpeg -hide_banner -ss "$SS" -t "$D" -i "$TRILHA" -af volumedetect -vn -f null - 2>&1 | sed -n 's/.*mean_volume: \(-\?[0-9.]*\) dB.*/\1/p' | head -1)
  G=$(python3 -c "import sys;print(round(float(sys.argv[2])-float(sys.argv[1]),2))" "$M" "$LV")
  FO=$(python3 -c "import sys;print(round(float(sys.argv[1])-1.25,2))" "$D")
  B="$BACKUP_DIR/$(basename "$(dirname "$F")")__$(basename "$F")"
  [ -e "$B" ] || cp -n "$F" "$B"
  if ffmpeg -y -v error -i "$B" -ss "$SS" -i "$TRILHA" -map 0:v:0 -map 1:a -c:v copy -c:a aac -b:a 192k -af "volume=${G}dB,afade=t=in:st=0:d=0.6,afade=t=out:st=${FO}:d=1.25" -t "$D" "$F.tmp.mp4"; then
    mv "$F.tmp.mp4" "$F"
    R=$(ffmpeg -hide_banner -i "$F" -af volumedetect -vn -f null - 2>&1 | sed -n 's/.*mean_volume: \(.*\) dB/\1/p')
    echo "OK $(basename "$F") média ${R} dB"
  else rm -f "$F.tmp.mp4"; echo "FAIL $F"; fi
done
