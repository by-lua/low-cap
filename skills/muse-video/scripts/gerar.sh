#!/bin/bash
# uso: gerar.sh <jpg> <prompt.txt> <saida.mp4>
# Sessão agent-browser "muse" (subir antes: ~/.claude/bin/browsers.sh muse). Cola a imagem, envia o prompt, espera o vídeo NOVO, baixa.
# LARG=<largura mínima do clipe esperado> (vertical: LARG=656) ignora placeholders menores (480×480 saiu como «novo» em 09/12/2026 e foi baixado no lugar do clipe de verdade).
# Falha (sem baixar) se o vídeo novo não aparecer em 10 min; recusa arquivo igual a outro .mp4 da mesma pasta (download do clipe anterior).
S=muse; JPG=$(realpath "$1"); P=$(realpath "$2"); OUT=$(realpath -m "$3"); DIR=$(dirname "$OUT")
JS="$(dirname "$(realpath "$0")")/colar-imagem.js"
python3 -I -c "import sys,base64;print(open(sys.argv[1]).read().replace('__B64__',base64.b64encode(open(sys.argv[2],'rb').read()).decode()))" "$JS" "$JPG" | agent-browser --session $S eval --stdin; sleep 4
TB=$(agent-browser --session $S snapshot -i -c 2>&1 | grep -oiP 'textbox[^\]]*\[ref=\K[^\]]+' | head -1)
agent-browser --session $S focus "@$TB" >/dev/null; agent-browser --session $S keyboard inserttext "$(cat "$P")" >/dev/null; sleep 1
N0=$(echo '(()=>document.querySelectorAll("video").length)()' | agent-browser --session $S eval --stdin | tr -dc 0-9)
PREV=$(echo '(()=>JSON.stringify([...document.querySelectorAll("video")].map(v=>v.currentSrc||v.src)))()' | agent-browser --session $S eval --stdin | python3 -c "import sys,json;s=sys.stdin.read().strip();print(json.loads(s) if s.startswith('\"') else s)")  # lista de src ANTES do envio: o vídeo novo é o que não está nela (09/12/2026: antes pegava o último <video> largo e baixou clipe antigo)
agent-browser --session $S key Enter >/dev/null 2>&1
OK=0
for i in $(seq 1 100); do sleep 6; n=$(echo "(()=>{const p=$PREV;return [...document.querySelectorAll(\"video\")].filter(v=>!p.includes(v.currentSrc||v.src)&&v.videoWidth>=${LARG:-0}&&v.videoWidth>0).length})()" | agent-browser --session $S eval --stdin | tr -dc 0-9); if [ "${n:-0}" -gt 0 ]; then OK=1; break; fi; done
[ $OK = 1 ] || { echo "ERRO: o Muse não entregou vídeo novo em 10 min (vídeos: $N0 -> $n). Nada baixado." >&2; exit 3; }
sleep 8
echo "(async()=>{const p=$PREV;const v=[...document.querySelectorAll(\"video\")].filter(x=>!p.includes(x.currentSrc||x.src)&&x.videoWidth>=${LARG:-0}&&x.videoWidth>0).pop();if(!v)return \"\";const b=await (await fetch(v.currentSrc||v.src)).blob();return await new Promise(r=>{const f=new FileReader();f.onload=()=>r(f.result);f.readAsDataURL(b)})})()" | agent-browser --session $S eval --stdin | tr -d '"' | python3 -c "
import sys,base64;s=sys.stdin.read().strip();assert s.startswith('data:'),'sem video';open(sys.argv[1],'wb').write(base64.b64decode(s.split(',',1)[1]))" "$OUT" || exit 5
M=$(md5sum "$OUT" | cut -d' ' -f1)
for f in "$DIR"/*.mp4; do [ "$(realpath "$f")" = "$OUT" ] && continue; [ "$(md5sum "$f" | cut -d' ' -f1)" = "$M" ] && { echo "ERRO: $OUT é idêntico a $f (download do clipe anterior). Apagado." >&2; rm -f "$OUT"; exit 4; }; done
ffprobe -v error -show_entries stream=codec_name,width,height,duration -of csv=p=0 "$OUT"
echo '(()=>{const m=document.body.innerText.match(/limite agora est[^\n]*/g);return m?m[m.length-1]:""})()' | agent-browser --session $S eval --stdin | tr -d '"' | sed 's/^/limite do Muse: /'
