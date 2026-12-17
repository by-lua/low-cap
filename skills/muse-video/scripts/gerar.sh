#!/bin/bash
# FLUXO SIMPLES DO MUSE (Lua, 13/12/2026): cola a imagem + cola o prompt JUNTOS, envia, espera o clipe, baixa, próximo.
# uso: gerar.sh <jpg> <prompt.txt> <saida.mp4>      (LARG=656 = largura mínima do clipe vertical)
# Sessão agent-browser "muse" (subir antes: ~/.claude/bin/browsers.sh muse).
# Travas (cada uma para o script SEM gastar clipe, ou recusa o arquivo):
#   [0] chat tem de estar livre (sem «Animando») e SEM anexo/texto no rascunho: limpa antes
#   [2] antes do Enter: EXATAMENTE 1 anexo no campo (senão exit 6, nada enviado)
#   [5] depois de baixar: md5 único, resolução, e o 1º QUADRO tem de parecer a imagem enviada (senão exit 7, arquivo apagado)
# Saídas: 0 ok · 3 sem vídeo novo · 4 clipe repetido · 5 download falhou · 6 anexo errado (nada enviado) · 7 1º quadro não bate com a imagem
S=muse; JPG=$(realpath "$1"); P=$(realpath "$2"); OUT=$(realpath -m "$3"); DIR=$(dirname "$OUT")
JS="$(dirname "$(realpath "$0")")/colar-imagem.js"
ev(){ echo "$1" | agent-browser --session $S eval --stdin 2>/dev/null; }
snap(){ agent-browser --session $S snapshot -i -c 2>&1; }

# [0] fecha o visualizador de clipe (Esc; senão a colagem cai na caixa «Descreva as alterações»), chat livre e rascunho limpo
for i in 1 2 3 4 5; do
  X=$(snap)
  D=$(echo "$X" | grep -oP 'button "Descartar" \[ref=\K[^\]]+' | head -1)
  if [ -n "$D" ]; then agent-browser --session $S click "@$D" >/dev/null 2>&1; sleep 1; continue; fi
  echo "$X" | grep -q '^- dialog ' || break
  agent-browser --session $S key Escape >/dev/null 2>&1; sleep 1
done
for i in $(seq 1 90); do [ "$(ev '(()=>document.body.innerText.includes("Animando")?1:0)()' | tr -dc 0-9)" = "0" ] && break; sleep 3; done
for i in $(seq 1 8); do R=$(snap | grep -oP 'button "Remover anexo" \[ref=\K[^\]]+' | head -1); [ -z "$R" ] && break; agent-browser --session $S click "@$R" >/dev/null 2>&1; sleep 1; done
TB=$(snap | grep -oiP 'textbox "Mensagem"[^\]]*\[ref=\K[^\]]+' | head -1)
agent-browser --session $S focus "@$TB" >/dev/null 2>&1; agent-browser --session $S key Control+a >/dev/null 2>&1; agent-browser --session $S key Delete >/dev/null 2>&1

# [1] cola imagem + prompt juntos
python3 -I -c "import sys,base64;print(open(sys.argv[1]).read().replace('__B64__',base64.b64encode(open(sys.argv[2],'rb').read()).decode()))" "$JS" "$JPG" | agent-browser --session $S eval --stdin >/dev/null; sleep 4
TB=$(snap | grep -oiP 'textbox "Mensagem"[^\]]*\[ref=\K[^\]]+' | head -1)
agent-browser --session $S focus "@$TB" >/dev/null 2>&1; agent-browser --session $S keyboard inserttext "$(cat "$P")" >/dev/null; sleep 1

# [2] confere: exatamente 1 anexo
NA=$(snap | grep -c 'button "Remover anexo"')
if [ "$NA" != "1" ]; then agent-browser --session $S screenshot "$DIR/_erro-anexo.png" >/dev/null 2>&1; echo "ERRO: $NA anexos no campo (precisa ser 1). Nada enviado. Ver $DIR/_erro-anexo.png" >&2; exit 6; fi
agent-browser --session $S screenshot "$DIR/_antes-de-enviar-$(basename "$OUT" .mp4).png" >/dev/null 2>&1

# [3] guarda o que já existe na conversa e envia
PREV=$(ev '(()=>JSON.stringify([...document.querySelectorAll("video")].map(v=>v.currentSrc||v.src)))()' | python3 -I -c "import sys,json;s=sys.stdin.read().strip();print(json.loads(s) if s.startswith('\"') else s)")
IMGS='const l=[...document.querySelectorAll("img")].filter(i=>i.src.startsWith("blob:")&&i.naturalHeight>i.naturalWidth*1.3);'
PREVIMG=$(ev "(()=>{$IMGS return JSON.stringify(l.map(i=>i.src))})()" | python3 -I -c "import sys,json;s=sys.stdin.read().strip();print(json.loads(s) if s.startswith('\"') else s)")
agent-browser --session $S key Enter >/dev/null 2>&1
T0=$(date +%s)

# [4] espera o clipe novo (pôster de endereço novo → clica → vira <video>); teto 8 min enquanto o Muse estiver «Animando»
OK=0
for i in $(seq 1 240); do sleep 2
  # rola o chat até o fim (a lista é virtualizada e o clipe novo fica embaixo) e só clica quando há 2+ pôsteres novos: a imagem colada + o clipe
  ev "(()=>{[...document.querySelectorAll(\"*\")].filter(e=>e.scrollHeight>e.clientHeight+50&&getComputedStyle(e).overflowY.match(/auto|scroll/)).forEach(e=>e.scrollTop=e.scrollHeight);$IMGS const p=$PREVIMG; const n=l.filter(i=>!p.includes(i.src)); if(n.length>=2)n[n.length-1].click(); return n.length})()" >/dev/null
  n=$(ev "(()=>{const p=$PREV;return [...document.querySelectorAll(\"video\")].filter(v=>!p.includes(v.currentSrc||v.src)&&v.videoWidth>=${LARG:-0}&&v.videoWidth>0).length})()" | tr -dc 0-9)
  if [ "${n:-0}" -gt 0 ]; then OK=1; echo "vídeo apareceu em $(( $(date +%s) - T0 )) s"; break; fi
  if [ $i -ge 120 ] && [ "$(ev '(()=>document.body.innerText.includes("Animando")?1:0)()' | tr -dc 0-9)" = "0" ]; then break; fi
done
[ $OK = 1 ] || { echo "ERRO: sem vídeo novo (ver a resposta do Muse no chat antes de repetir; não reenviar às cegas)." >&2; exit 3; }
sleep 2

# [5] baixa e confere
ev "(async()=>{const p=$PREV;const v=[...document.querySelectorAll(\"video\")].filter(x=>!p.includes(x.currentSrc||x.src)&&x.videoWidth>=${LARG:-0}&&x.videoWidth>0).pop();if(!v)return \"\";const b=await (await fetch(v.currentSrc||v.src)).blob();return await new Promise(r=>{const f=new FileReader();f.onload=()=>r(f.result);f.readAsDataURL(b)})})()" | tr -d '"' | python3 -I -c "
import sys,base64;s=sys.stdin.read().strip();assert s.startswith('data:'),'sem video';open(sys.argv[1],'wb').write(base64.b64decode(s.split(',',1)[1]))" "$OUT" || exit 5
M=$(md5sum "$OUT" | cut -d' ' -f1)
for f in "$DIR"/*.mp4; do [ "$(realpath "$f")" = "$OUT" ] && continue; [ "$(md5sum "$f" | cut -d' ' -f1)" = "$M" ] && { echo "ERRO: $OUT é idêntico a $f. Apagado." >&2; rm -f "$OUT"; exit 4; }; done
ffprobe -v error -show_entries stream=codec_name,width,height,duration -of csv=p=0 "$OUT"
agent-browser --session $S key Escape >/dev/null 2>&1
# 1º quadro × imagem enviada (RMSE normalizado 0..1; clipe certo fica baixo, clipe de outra pessoa/cena fica alto)
D=$(dirname "$OUT"); F="$D/_q1-$(basename "$OUT" .mp4).png"
ffmpeg -v error -y -i "$OUT" -frames:v 1 "$F"
magick "$JPG" -resize 72x128! "$D/_a.png"; magick "$F" -resize 72x128! "$D/_b.png"
R=$(magick compare -metric RMSE "$D/_a.png" "$D/_b.png" null: 2>&1 | grep -oP '\(\K[0-9.]+(?=\))'); rm -f "$D/_a.png" "$D/_b.png"
echo "1º quadro × imagem: RMSE=$R (alvo < ${RMSE_MAX:-0.20})"
python3 -I -c "import sys;sys.exit(0 if float(sys.argv[1])<float(sys.argv[2]) else 1)" "${R:-1}" "${RMSE_MAX:-0.20}" || { echo "ERRO: o 1º quadro não parece a imagem enviada (provável imagem/pessoa errada). Arquivo apagado; ver $F" >&2; rm -f "$OUT"; exit 7; }
ev '(()=>{const m=document.body.innerText.match(/limite agora est[^\n]*/g);return m?m[m.length-1]:""})()' | tr -d '"' | sed 's/^/limite do Muse: /'
