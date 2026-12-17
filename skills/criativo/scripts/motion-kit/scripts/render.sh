#!/usr/bin/env bash
# Renderiza o motion do projeto: render.sh <pasta-do-projeto> <saida.mp4> [escala=1]  (final = 1; prévia = 0.5). Pouca RAM, uma thread.
set -euo pipefail
P="$(realpath "$1")"; OUT="$(realpath -m "$2")"; ESC="${3:-1}"
cd "$P"
oc-mem-check 2>/dev/null | grep -q STOP && { echo "STOP de memória; aguarde"; exit 3; } || true
npx remotion render src/index.ts Spec "$OUT" --scale="$ESC" --concurrency=1 --offthreadvideo-cache-size-in-bytes=536870912
