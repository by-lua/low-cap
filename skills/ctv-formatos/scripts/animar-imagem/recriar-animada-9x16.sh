#!/usr/bin/env bash
# uso: TRILHA=<mp3> recriar-animada-9x16.sh <base-4x5-sem-botao.png> <props.json> <saida-final.mp4> <lane-gpt>
# Receita § 9 de criativo/references/IMAGEM-ANIMADA-RECEITA.md, de ponta a ponta: o GPT estende a base 4:5 (ORIGINAL anexado)
# para 9:16, a arte original é recolada no centro, o CTA anima por código e a trilha (meditação -41 dB) entra.
# Trabalho fica em <pasta-da-saida>/nossa/9x16/. Gera 1 imagem no GPT (~10 min).
set -uo pipefail
BASE=$(realpath "$1"); PROPS=$(realpath "$2"); OUT=$(realpath -m "$3"); LANE="$4"
AQUI="$(cd "$(dirname "$0")" && pwd)"; G="$HOME/.claude/skills/gpt-imagem-playwright/scripts/gerar-1-imagem.sh"
W="$(dirname "$OUT")/nossa/9x16"; mkdir -p "$W"
cat > "$W/prompt-estender.txt" <<'P'
Extend this image to a vertical 9:16 aspect ratio (1080x1920). Keep the existing image EXACTLY as it is in the central area: do not redraw, move, resize, crop or rewrite anything in it (every object, every word of text and every page stays identical). Continue the scene naturally above and below: the same surfaces, the same light, the same background and props continuing at the edges. Add nothing new in the extension: no text, no new objects of importance, no logo. NO bars, NO blur bands, NO mirrored strips, NO solid color strips, NO borders: it must look like one single photograph taken with a taller frame.
P
"$HOME/.claude/bin/lane.sh" take gpt-minhaconta "$LANE" >/dev/null 2>&1
if [ ! -s "$W/gpt-estendida.png" ]; then
  GPT_S="gpt-minhaconta-$LANE" GPT_TAB="$LANE" bash "$G" "$W/prompt-estender.txt" "$W/gpt-estendida.png" "$BASE" > "$W/gpt.log" 2>&1
  if [ ! -s "$W/gpt-estendida.png" ]; then
    # download do script pode falhar: baixar a imagem gerada direto do chat
    cat > "$W/dl.js" <<'J'
(async()=>{const g=[...document.querySelectorAll('img')].find(x=>x.alt==='Imagem 1 gerada');if(!g)return 'none';const b=await (await fetch(g.src)).blob();return await new Promise(ok=>{const f=new FileReader();f.onload=()=>ok(f.result);f.readAsDataURL(b)})})()
J
    agent-browser --session "gpt-minhaconta-$LANE" eval --stdin < "$W/dl.js" > "$W/x.b64" 2>/dev/null
    python3 -c "
import json,base64,sys
s=json.loads(open(sys.argv[1]).read()); assert s.startswith('data:')
open(sys.argv[2],'wb').write(base64.b64decode(s.split(',',1)[1]))" "$W/x.b64" "$W/gpt-estendida.png" 2>/dev/null
    rm -f "$W/x.b64"
  fi
fi
[ -s "$W/gpt-estendida.png" ] || { echo "FAIL GPT sem imagem ($W/gpt.log)"; exit 1; }
python3 "$AQUI/recolar-9x16.py" "$BASE" "$W/gpt-estendida.png" "$W/base-9x16.png" || exit 1
bash "$AQUI/animar-imagem.sh" "$W/base-9x16.png" "$OUT" "$PROPS"
