#!/usr/bin/env bash
# Copia o kit para a pasta do projeto (dentro da pasta do criativo) e liga o node_modules.
# Uso: preparar.sh <pasta-destino>   — depois escreva <destino>/public/spec.json
set -euo pipefail
KIT="$(dirname "$(realpath "$0")")/.."; D="$(realpath -m "$1")"
mkdir -p "$D/public"
cp -r "$KIT/src" "$KIT/package.json" "$KIT/remotion.config.ts" "$KIT/tsconfig.json" "$D/"
cp -r "$KIT/public/fonts" "$D/public/"
if [ ! -e "$D/node_modules" ]; then
  REF="$(ls -d "$HOME"/Documentos/TRAMPO/PROJETOS/WORKING/*/TRACKEADOR-SOCIAL/referencias-Mentor/motion-*/node_modules 2>/dev/null | head -1)"
  if [ -n "$REF" ]; then ln -s "$(realpath "$REF")" "$D/node_modules"; echo "node_modules ligado a $REF"; else (cd "$D" && npm install --no-audit --no-fund); fi
fi
echo "pronto: $D"
