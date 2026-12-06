#!/bin/bash
# Uso: gerar-lote-paginas.sh <pasta da oferta PT> <paralelo>. Gera as páginas que faltam em bruto/, 1 ref da ES por página.
R="$(realpath "$1")"; PAR="${2:-4}"
set -a; source <COFRE-DE-CREDENCIAIS>; set +a
export R
gera() {
  n="$1"; P="$R/produto/lote-imagens/paginas-2027"; ES="$R/../oferta-exemplo-e/produto/ENTREGA/paginas/norte"
  tipo="${n#norte-}"; k="${tipo%-*}"; mm="${tipo##*-}"
  G="$P/refs-guia-pt"   # imagem-guia JÁ no idioma certo (aprovada pela pessoa); a ES só como último recurso
  if [ "$k" = cal ]; then ref="$G/guia-calendario.png"; else ref="$G/guia-agenda.png"; fi
  [ -s "$ref" ] || { if [ "$k" = cal ]; then ref="$ES/$mm-calendario.png"; else ref="$ES/$mm-agenda.png"; fi; }
  out="$P/bruto/$n.png"; [ -s "$out" ] && { echo "pula $n"; return; }
  for t in 1 2; do
    python3 "$R/../../_skills/criativo/scripts/kie-gerar.py" "$P/prompts/$n.txt" "$ref" "$out" 3:4 2K 12 entregavel > "$P/logs/$n.log" 2>&1 && { echo "ok $n"; return; }
  done
  echo "FALHOU $n"
}
export -f gera
ls "$R/produto/lote-imagens/paginas-2027/prompts" | sed 's/\.txt$//' | grep -E '^norte-(cal|agenda)-[0-9]+$' | xargs -P "$PAR" -I{} bash -c 'gera {}'
