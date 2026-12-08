#!/usr/bin/env bash
# Renderiza a prévia (540x960) de cada voz, uma por vez, com pouca RAM.
cd "$(dirname "$0")/.." || exit 1
for v in "$@"; do
  oc-mem-check | grep -q STOP && { echo "STOP de memória, aguardando"; sleep 60; }
  npx remotion render src/index.ts MadrugadaVoz "out/previa-$v.mp4" --props="{\"voice\":\"$v\"}" --scale=0.5 --concurrency=1 --offthreadvideo-cache-size-in-bytes=536870912 >"out/log-$v.txt" 2>&1 \
    && echo "OK $v" || echo "FALHA $v"
done
echo FIM
