#!/bin/bash
# Portão comum dos lotes de imagem (regra de 06/12/2026). Use com: source lote-comum.sh
# 1) NUNCA gera sem confirmação explícita da pessoa para ESTA contagem e ESTE custo (variável CONFIRMADO).
# 2) NUNCA regenera página que já existe sozinho: só com --regenerar <nomes> (e a mesma confirmação).
# 3) Lote (3+ páginas ou qualquer página que não seja --teste) só roda com a imagem-guia do tipo APROVADA.
# 4) Para se o saldo da KIE não cobre o custo; carrega as credenciais sozinho.
CRED_POR_PAGINA=10
tipo_de() { case "$1" in norte-cal-*) echo calendario;; norte-agenda-*) echo agenda;; b1-*) echo b1;; b2-*) echo b2;;
  b3-*) echo b3;; b4n-*) echo b4;; b5-*) echo b5;; b6-*) echo b6;; b7-*) echo b7;; ab-*) echo abertura;; *) echo "?";; esac; }
saldo_kie() { set -a; source <COFRE-DE-CREDENCIAIS>; set +a
  node ~/.agents/skills/kie-models/scripts/kie-cli.mjs balance 2>/dev/null | grep -oE '[0-9]+(\.[0-9]+)?' | head -1; }
guia_aprovada() { grep -qx "$1" "$2/APROVADAS.txt" 2>/dev/null && [ -s "$2/guia-$1.png" ]; }
# portao_lote <modo: lote|teste> <pasta refs-guia> <nomes...>   (imprime o plano e sai com 3 se faltar confirmação)
portao_lote() {
  local modo="$1" G="$2"; shift 2; local n=$#; local custo; custo=$(awk -v n="$n" -v c="$CRED_POR_PAGINA" 'BEGIN{print n*c}')
  [ "$n" -gt 0 ] || { echo "nada a gerar"; exit 0; }
  if [ "$modo" = teste ] && [ "$n" -gt 1 ]; then echo "ERRO: --teste gera 1 página, não $n."; exit 2; fi
  if [ "$modo" = lote ]; then
    for nome in "$@"; do t=$(tipo_de "$nome"); guia_aprovada "$t" "$G" || { echo "PARADO: a imagem-guia do tipo «$t» (página $nome) não está APROVADA em $G/APROVADAS.txt. Gere 1 página-teste (--teste), mostre à pessoa e só aprove com aprovar-guia.sh."; exit 4; }; done
  fi
  local s; s=$(saldo_kie)
  echo "PLANO: $n página(s) × $CRED_POR_PAGINA cr = $custo créditos. Saldo KIE: ${s:-?}. Modo: $modo."; printf '  %s\n' "$@" | head -80
  [ -n "$s" ] && awk -v s="$s" -v c="$custo" 'BEGIN{exit !(s+0>=c+0)}' || { echo "PARADO: saldo insuficiente (precisa de $custo)."; exit 5; }
  if [ "$CONFIRMADO" != "$n paginas $custo creditos" ]; then
    echo "PARADO: sem confirmação explícita. Diga à pessoa «$n páginas, $custo créditos, tipos: $(for x in "$@"; do tipo_de "$x"; done | sort -u | tr '\n' ' ')» e só rode depois do OK dela com:"
    echo "  CONFIRMADO=\"$n paginas $custo creditos\" $0 ..."; exit 3
  fi
}
