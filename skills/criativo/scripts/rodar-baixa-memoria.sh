#!/usr/bin/env bash
# Roda um comando longo (loop de montagem de criativos, render) com RAM limitada e prioridade baixa,
# desacoplado da sessão (sobrevive se o Claude Code fechar). Regra, 07/12/2026.
# Uso: rodar-baixa-memoria.sh <log> <comando> [args...]      Teto: MAXMEM (padrão 10G; MAXHIGH 8G só freia).  Ex.: MAXMEM=4G rodar-baixa-memoria.sh log.txt ./loop.sh
LOG="$1"; shift
[ -n "$LOG" ] && [ "$#" -ge 1 ] || { echo "uso: $0 <log> <comando> [args...]"; exit 2; }
setsid nohup systemd-run --user --scope -p MemoryHigh="${MAXHIGH:-8G}" -p MemoryMax="${MAXMEM:-10G}" -p MemorySwapMax=0 nice -n 15 ionice -c3 "$@" > "$LOG" 2>&1 < /dev/null &
echo "lancado: $* (teto ${MAXMEM:-10G}); log: $LOG"
