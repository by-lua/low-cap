#!/bin/bash
# Uso: gerar-lote-bonus.sh <pasta da oferta PT> <paralelo>. Gera bónus/abertura (prompts com .ref e .asp ao lado) que faltam em bruto/.
R="$(realpath "$1")"; PAR="${2:-4}"
set -a; source <COFRE-DE-CREDENCIAIS>; set +a
export R
gera() {
  n="$1"; P="$R/produto/lote-imagens/paginas-2027"
  ref="$(cat "$P/prompts/$n.ref")"; asp="$(cat "$P/prompts/$n.asp")"
  out="$P/bruto/$n.png"; [ -s "$out" ] && { echo "pula $n"; return; }
  for t in 1 2; do
    python3 "$R/../../_skills/criativo/scripts/kie-gerar.py" "$P/prompts/$n.txt" "$ref" "$out" "$asp" 2K 12 entregavel > "$P/logs/$n.log" 2>&1 && { echo "ok $n"; return; }
  done
  echo "FALHOU $n"
}
export -f gera
ls "$R/produto/lote-imagens/paginas-2027/prompts" | grep -E '^(b[0-9]|ab-).*\.ref$' | sed 's/\.ref$//' | xargs -P "$PAR" -I{} bash -c 'gera {}'
