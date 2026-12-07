#!/usr/bin/env bash
# MODELO de loop de montagem (copiar para a pasta da leva e ajustar as listas). Um criativo por vez, sem paralelo, sem perguntar.
# Cada item: (1) pula se já tem final · (2) espera memória (oc-mem-check STOP) · (3) grava APROVADO-PESSOA.txt (a pessoa disse «cenas prontas, só montar»)
# · (4) roda o montador da oferta · (5) escreve OK/FALHA no resumo e segue (falha não derruba o loop) · no fim escreve FIM.
# Lançar:  rodar-baixa-memoria.sh log.txt ./loop.sh   +   (opcional) vigia-relancar.sh resumo.txt loop.sh log.txt ./loop.sh
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
set -a; source <COFRE-DE-CREDENCIAIS>; set +a     # chaves (ElevenLabs etc.) só por variável, nunca no arquivo
RES="$HERE/resumo-montagem-loop.txt"; touch "$RES"
espera_mem() { while [ "$(oc-mem-check | awk '{print $1}')" = "STOP" ]; do sleep 30; done; }
montar() {   # montar <pasta-do-criativo> <comando do montador...>
  pasta="$1"; shift
  ls "$pasta"/CTV*-v*.mp4 >/dev/null 2>&1 && { echo "JA FEITO $pasta" >> "$RES"; return; }
  espera_mem
  printf 'Aprovado pela Lua em %s (cenas prontas, so montar).\n' "$(date +%d/%m/%Y)" > "$pasta/APROVADO-PESSOA.txt"
  if "$@" >> "$HERE/log-montagem-loop.txt" 2>&1; then echo "OK $pasta" >> "$RES"; else echo "FALHA $pasta (ver log)" >> "$RES"; fi
}
# --- AJUSTAR: uma linha por criativo ---
# montar "$HERE/../CTV-01-xxx-pt" python3 "$HERE/montar-material-pt.py" "$HERE/specs-material.json" 1 b
echo FIM >> "$RES"
