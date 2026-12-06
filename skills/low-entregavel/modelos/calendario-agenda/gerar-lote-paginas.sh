#!/bin/bash
# Uso: gerar-lote-paginas.sh <pasta da oferta PT> <paralelo> [--teste <nome> | --regenerar <nome,nome> | (sem opção = lote do que falta)]
# Calendário e agenda. Sempre passa pelo portão de lote-comum.sh (confirmação + custo + guia aprovada + saldo).
R="$(realpath "$1")"; PAR="${2:-4}"; shift 2
source "$(dirname "$(realpath "$0")")/lote-comum.sh"
P="$R/produto/lote-imagens/paginas-2027"; G="$P/refs-guia-pt"; ES="$R/../oferta-exemplo-e/produto/ENTREGA/paginas/norte"
MODO=lote; ALVO=""
case "$1" in --teste) MODO=teste; ALVO="$2";; --regenerar) MODO=regenerar; ALVO="${2//,/ }";; esac
if [ -n "$ALVO" ]; then NOMES=($ALVO)
else NOMES=(); for f in $(ls "$P/prompts" | sed 's/\.txt$//' | grep -E '^norte-(cal|agenda)-[0-9]+$'); do [ -s "$P/bruto/$f.png" ] || NOMES+=("$f"); done; fi
# regenerar/lote exigem guia aprovada; teste usa a origem como ref
if [ "$MODO" = regenerar ]; then portao_lote lote "$G" "${NOMES[@]}"; else portao_lote "$MODO" "$G" "${NOMES[@]}"; fi
set -a; source <COFRE-DE-CREDENCIAIS>; set +a
export R P G ES MODO
gera() {
  n="$1"; tipo="${n#norte-}"; k="${tipo%-*}"; mm="${tipo##*-}"
  t=$([ "$k" = cal ] && echo calendario || echo agenda)
  if [ "$MODO" = teste ]; then ref="$ES/$mm-$([ "$k" = cal ] && echo calendario || echo agenda).png"; else ref="$G/guia-$t.png"; fi
  out="$P/bruto/$n.png"; [ "$MODO" = teste ] && out="$G/guia-$t-CONFERIR.png"   # teste = candidata a guia (não entra em bruto/)
  if [ "$MODO" = regenerar ] && [ -s "$out" ]; then mkdir -p "$P/bruto/_rev1"; mv "$out" "$P/bruto/_rev1/$n-$(date +%H%M%S).png"; fi
  [ -s "$out" ] && { echo "pula $n"; return; }
  for t2 in 1 2; do
    python3 "$R/../../_skills/criativo/scripts/kie-gerar.py" "$P/prompts/$n.txt" "$ref" "$out" 3:4 2K 12 entregavel > "$P/logs/$n.log" 2>&1 && { echo "ok $n"; return; }
    grep -q "402" "$P/logs/$n.log" && { echo "SEM CREDITO $n"; return; }
  done
  echo "FALHOU $n"
}
export -f gera
printf '%s\n' "${NOMES[@]}" | xargs -P "$PAR" -I{} bash -c 'gera {}'
echo "Gerado. NÃO copiar para ENTREGA: rodar conferir-pagina.py (OCR), revisar por recorte e mostrar à pessoa."
