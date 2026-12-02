#!/usr/bin/env bash
# uso: TRILHA=<trilha.mp3> animar-imagem.sh <base.png|jpg> <saida.mp4> [props.json]
# TRILHA é OBRIGATÓRIA (animada sem música não se entrega): entra com fade-in/out e média -41 dB (regra de 22/11/2026: a -28 ficou alta; «50% mais baixo» sobre -35). LEVEL_DB sobrescreve; trilha padrão = meditação (constante, sem picos). Vídeo sai yuv420p/bt709 (receita § 4/§ render).
# Formato "imagem animada" 4:5 (1080x1350, 7,2 s): BASE = peça pronta do GPT sem botão/seta/valor; só o CTA anima
# (regra de 14/11/2026): botão CTA pulsando + seta vermelha pulando acima dele (+ valor, se houver). Fundo parado, sem zoom.
# Headline/nota/checks/selo/páginas ficam na arte base e NÃO animam.
# props.json (todos opcionais): {"price":"Desde $7.900","cta":"RECIBIR AHORA",
#   "arrow":true,"arrowX":720,"arrowY":1000,"sec":7.2,"zoomEnd":1,"badgePos":"bl|tr","badgeTop":16,"badgeRight":16,"layout":"pill|ring","ring":{"left":178,"top":1204,"width":660,"height":127}}
set -euo pipefail
BASE=$(realpath "$1"); OUT=$(realpath -m "$2"); PROPS=${3:-}
[ -n "${TRILHA:-}" ] && [ -f "$TRILHA" ] || { echo "FAIL defina TRILHA=<arquivo da trilha do projeto> (animada sem música não é entregue)"; exit 1; }
TRILHA=$(realpath "$TRILHA")
AQUI="$(cd "$(dirname "$0")" && pwd)"; RB="$HOME/Developer/remotion-base/node_modules"
[ -d "$RB" ] || { echo "FAIL falta $RB (base do Remotion)"; exit 1; }
W=$(ffprobe -v error -select_streams v:0 -show_entries stream=width,height -of csv=p=0 "$BASE" | head -1 | cut -d, -f1,2); CANVAS=4x5
case "$W" in 1080,1350) [ "${ALLOW_4X5:-0}" = 1 ] || { echo "FAIL imagem animada é SEMPRE 9:16 (regra de 22/11/2026): recrie a base em 1080x1920 com recriar-animada-9x16.sh (conteúdo na zona segura 4:5, y 285-1635). ALLOW_4X5=1 só para teste interno."; exit 1; }; CANVAS=4x5;; 1080,1920) CANVAS=9x16;; *) echo "FAIL base deve ser 1080x1350 (4:5) ou 1080x1920 (9:16 recriada, essencial no centro 4:5), veio $W"; exit 1;; esac
T=$(mktemp -d); mkdir -p "$T/src" "$T/public"; cp "$AQUI/src/index.jsx" "$T/src/"; ln -s "$RB" "$T/node_modules"
cp "$BASE" "$T/public/base.png"; echo '{"name":"anim","private":true}' > "$T/package.json"
PJ="$T/props.json"; python3 -I - "${PROPS:-}" "$CANVAS" "$PJ" <<'PY'
import json,sys
p=json.load(open(sys.argv[1])) if sys.argv[1] else {}
p["canvas"]=sys.argv[2]
json.dump(p,open(sys.argv[3],"w"))
PY
ARGS=(--props="$PJ")
( cd "$T" && node_modules/.bin/remotion render src/index.jsx Anim "$OUT" --codec=h264 --image-format=png --pixel-format=yuv420p --color-space=bt709 --crf=14 --x264-preset=slow --concurrency=6 "${ARGS[@]}" >/dev/null 2>&1 ) || { echo "FAIL render"; exit 1; }
rm -rf "$T"
# trilha: média -41 dB (±1,5), fade-in 0,6 s e fade-out 1,25 s, vídeo sem recodificar
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT")
SS="${TRILHA_SS:-20}"
M=$(ffmpeg -hide_banner -ss "$SS" -t "$D" -i "$TRILHA" -af volumedetect -vn -f null - 2>&1 | sed -n 's/.*mean_volume: \(-\?[0-9.]*\) dB.*/\1/p' | head -1)
G=$(python3 -c "import sys;print(round(float(sys.argv[2])-float(sys.argv[1]),2))" "$M" "${LEVEL_DB:--41}")
FO=$(python3 -c "import sys;print(round(float(sys.argv[1])-1.25,2))" "$D")
ffmpeg -y -v error -i "$OUT" -ss "$SS" -i "$TRILHA" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -af "volume=${G}dB,afade=t=in:st=0:d=0.6,afade=t=out:st=${FO}:d=1.25" -t "$D" "$OUT.tmp.mp4" && mv "$OUT.tmp.mp4" "$OUT"
echo "OK $OUT $(ffprobe -v error -show_entries stream=width,height -show_entries format=duration -of default=nw=1:nk=1 "$OUT" | tr "\n" " ")"
