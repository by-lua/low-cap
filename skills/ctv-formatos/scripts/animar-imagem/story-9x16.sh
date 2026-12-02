#!/usr/bin/env bash
# ⛔ DESCONTINUADO (regra de 22/11/2026): este script embrulhava a animada 4:5 em 9:16 com FAIXAS desfocadas em cima e embaixo. A pessoa reprovou («exatamente o que eu disse para não fazer»).
# Receita certa: RECRIAR a imagem em 9:16 (a base nasce 1080x1920 com o essencial na zona segura 4:5 central; cena continua em cima e embaixo, sem barra/blur/cor chapada)
# e animar o CTA sobre essa base: `animar-imagem.sh <base-1080x1920.png> <saida.mp4>` detecta o 9:16 sozinho. Passo a passo: criativo/references/IMAGEM-ANIMADA-RECEITA.md § 9.
echo "FAIL: story-9x16.sh com barras está PROIBIDO. Recrie a base em 9:16 (IMAGEM-ANIMADA-RECEITA.md § 9) e use animar-imagem.sh." >&2
exit 1
