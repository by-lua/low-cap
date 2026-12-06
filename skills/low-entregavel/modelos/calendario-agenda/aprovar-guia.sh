#!/bin/bash
# Uso: aprovar-guia.sh <pasta da oferta PT> <tipo> <png revisado>   — SÓ depois do OK explícito da pessoa nesta página.
# tipo: calendario|agenda|b1|b2|b3|b4|b5|b6|b7|abertura. Copia a página para refs-guia-pt/guia-<tipo>.png e a marca como aprovada.
R="$(realpath "$1")"; T="$2"; IMG="$(realpath "$3")"
G="$R/produto/lote-imagens/paginas-2027/refs-guia-pt"; mkdir -p "$G"
[ -s "$IMG" ] || { echo "imagem não existe"; exit 1; }
cp "$IMG" "$G/guia-$T.png"; rm -f "$G/guia-$T-CONFERIR.png"
grep -qx "$T" "$G/APROVADAS.txt" 2>/dev/null || echo "$T" >> "$G/APROVADAS.txt"
echo "guia $T aprovada. Rode gerar_prompts.py e gerar_prompts_bonus.py de novo para os .ref apontarem para ela."
