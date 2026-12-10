#!/usr/bin/env bash
# Folha de quadros de um clipe para conferir MOVIMENTO (caneta que vira, mão que troca de lado, objeto que muda).
# Uso: qa-take-quadros.sh <clipe.mp4> <saida.jpg> [fps=2] [inicio=0] [colunas=6]
# fps=2 = um quadro a cada 0,5 s; para investigar um salto, use fps=10 e inicio perto do salto. Caminhos por argumento (aceita espaço).
set -euo pipefail
clipe="${1:?clipe}"; saida="${2:?saida.jpg}"; fps="${3:-2}"; ini="${4:-0}"; cols="${5:-6}"
ffmpeg -v error -y -ss "$ini" -i "$clipe" -vf "fps=${fps},scale=300:-1,tile=${cols}x2" -frames:v 1 "$saida"
echo "folha: $saida (fps=$fps, início=${ini}s, 12 quadros)"
