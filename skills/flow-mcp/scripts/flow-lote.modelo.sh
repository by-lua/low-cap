#!/bin/bash
B="$(cd "$(dirname "$0")" && pwd)"
# preencher da oferta (_memoria/contas-e-codigos.md): conta N, porta do perfil, id do projeto
export FLOW_MCP_AUTHUSER=<N> FLOW_MCP_CDP_PORT=<PORTA> FLOW_PROJECT_URL=https://flow.google.com/u/<N>/project/<ID>
cd ~/.local/share/google-flow-mcp
for id in <ID1> <ID2> <ID3>; do
 [ -f "$B/$id-flow-v1.mp4" ] && continue
 IMG="$B/up/$id.jpg"
 [ -f "$IMG" ] || IMG="$B/up/${id}.jpg"
 D=8; [ -f "$B/dur-$id.txt" ] && D=$(cat "$B/dur-$id.txt")
 echo "== $id $(date +%H:%M:%S)"
 OUT=$(DURATION=$D timeout 590 node "$B/flow-gen.mjs" "$B/prompt-$id.txt" "$IMG" "$B" send 2>&1)
 echo "$OUT" | tail -3 | cut -c1-200
 if echo "$OUT" | grep -qi "UNUSUAL\|incomum\|REFERENCE_NOT_ATTACHED\|credit"; then echo "ALERTA em $id (atividade incomum, falha de anexo ou SEM CREDITO: conferir o botao Iniciar geracao laranja com i): parando" | tee "$B/ALERTA.txt"; exit 1; fi
 F=$(ls -t "$B"/flow_*.mp4 2>/dev/null | head -1)
 if [ -n "$F" ]; then mv "$F" "$B/$id-flow-v1.mp4"; echo "OK $id"; else echo "SEM ARQUIVO $id"; fi
 sleep 100
done
echo FIM
