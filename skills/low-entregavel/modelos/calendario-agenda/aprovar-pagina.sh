#!/bin/bash
# Uso: aprovar-pagina.sh <pasta da oferta PT> <nome da página> <destino relativo em ENTREGA, ex.: paginas/norte/01-calendario.png>
# Portão final: passa no OCR (conferir-pagina.py) E o agente declara OK_DA_PESSOA=sim (só depois de ela ter visto e aprovado a página).
R="$(realpath "$1")"; N="$2"; DEST="$R/produto/ENTREGA/$3"; P="$R/produto/lote-imagens/paginas-2027"
[ "$OK_DA_PESSOA" = sim ] || { echo "PARADO: sem OK da pessoa nesta página (OK_DA_PESSOA=sim só depois de ela aprovar)."; exit 3; }
python3 "$(dirname "$(realpath "$0")")/conferir-pagina.py" "$P/bruto/$N.png" "$P/prompts/$N.txt" || { echo "PARADO: OCR reprovou."; exit 4; }
mkdir -p "$(dirname "$DEST")"; cp "$P/bruto/$N.png" "$DEST"
echo "$(date +%F\ %H:%M) $N -> $3" >> "$R/produto/ENTREGA/APROVADAS-PAGINAS.md"; echo "copiada: $DEST"
