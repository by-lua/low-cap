#!/bin/bash
# Uso: gerar-lote-bonus.sh <pasta da oferta PT> <paralelo> [--teste <nome> | --regenerar <nome,nome> | (sem opção = lote do que falta)]
# Bónus e abertura. Mesmo portão: confirmação explícita com contagem e custo, guia aprovada, saldo, nada de regerar sozinho.
R="$(realpath "$1")"; PAR="${2:-4}"; shift 2
source "$(dirname "$(realpath "$0")")/lote-comum.sh"
P="$R/produto/lote-imagens/paginas-2027"; G="$P/refs-guia-pt"
MODO=lote; ALVO=""
case "$1" in --teste) MODO=teste; ALVO="$2";; --regenerar) MODO=regenerar; ALVO="${2//,/ }";; esac
if [ -n "$ALVO" ]; then NOMES=($ALVO)
else NOMES=(); for f in $(ls "$P/prompts" | grep -E '^(b[0-9]|ab-).*\.ref$' | sed 's/\.ref$//'); do [ -s "$P/bruto/$f.png" ] || NOMES+=("$f"); done; fi
if [ "$MODO" = regenerar ]; then portao_lote lote "$G" "${NOMES[@]}"; else portao_lote "$MODO" "$G" "${NOMES[@]}"; fi
set -a; source <COFRE-DE-CREDENCIAIS>; set +a
export R P G MODO
gera() {
  n="$1"; ref="$(cat "$P/prompts/$n.ref")"; asp="$(cat "$P/prompts/$n.asp")"; out="$P/bruto/$n.png"; [ "$MODO" = teste ] && out="$G/guia-$(tipo_de "$n")-CONFERIR.png"
  # o .ref já aponta para a guia só se o tipo está aprovado; em lote/regenerar a ref TEM de estar em refs-guia-pt
  if [ "$MODO" != teste ]; then case "$ref" in "$G"/*) ;; *) echo "PARADO $n: ref fora de refs-guia-pt (tipo sem guia aprovada). Rode gerar_prompts_bonus.py de novo depois de aprovar."; return;; esac; fi
  if [ "$MODO" = regenerar ] && [ -s "$out" ]; then mkdir -p "$P/bruto/_rev1"; mv "$out" "$P/bruto/_rev1/$n-$(date +%H%M%S).png"; fi
  [ -s "$out" ] && { echo "pula $n"; return; }
  for t in 1 2; do
    python3 "$R/../../_skills/criativo/scripts/kie-gerar.py" "$P/prompts/$n.txt" "$ref" "$out" "$asp" 2K 12 entregavel > "$P/logs/$n.log" 2>&1 && { echo "ok $n"; return; }
    grep -q "402" "$P/logs/$n.log" && { echo "SEM CREDITO $n"; return; }
  done
  echo "FALHOU $n"
}
export -f gera
printf '%s\n' "${NOMES[@]}" | xargs -P "$PAR" -I{} bash -c 'gera {}'
echo "Gerado. NÃO copiar para ENTREGA: rodar conferir-pagina.py (OCR), revisar por recorte e mostrar à pessoa."
