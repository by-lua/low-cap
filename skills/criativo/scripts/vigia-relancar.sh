#!/usr/bin/env bash
# Vigia de loop: se o processo do loop cair, relança pelo rodar-baixa-memoria.sh (o loop pula o que já tem final).
# Para quando o arquivo de resumo tiver uma linha que começa com FIM.
# Uso: vigia-relancar.sh <resumo.txt> <padrao-do-processo> <log-do-loop> <loop.sh> [args...]
#   Rodar solto da sessão:  setsid nohup vigia-relancar.sh ... > /dev/null 2>&1 < /dev/null &
RES="$1"; PAD="$2"; LOG="$3"; shift 3
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; VLOG="$(dirname "$RES")/vigia.log"
while ! grep -q '^FIM' "$RES" 2>/dev/null; do
  # o [x] no padrão evita que o pgrep case com a própria linha de comando
  if ! pgrep -f "[${PAD:0:1}]${PAD:1}" >/dev/null; then
    echo "$(date +%H:%M:%S) loop caiu, relancando" >> "$VLOG"
    "$HERE/rodar-baixa-memoria.sh" "$LOG" "$@" >> "$VLOG" 2>&1
  fi
  sleep 60
done
echo "$(date +%H:%M:%S) FIM" >> "$VLOG"
