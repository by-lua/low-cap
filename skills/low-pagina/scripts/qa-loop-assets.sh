#!/usr/bin/env bash
# qa-loop-assets.sh — portão de assets dos loops + checagem estática do carregamento progressivo.
# Uso: bash qa-loop-assets.sh <pasta-dos-loops> [<site>/index.html]
# Regras: MP4 H.264 sem áudio; mid <=6 s e <=3 MB (hero: <=8 s e <=2,5 MB); poster WebP ao lado.
# Resolucao MINIMA (nao baixar para caber no peso): hero >=720x1280, mid-pitch >=1080x1350.
# Com o index.html: não pode existir trava de scroll e tem que existir o script de carga progressiva.
set -u

DIR="${1:-}"
HTML="${2:-}"
if [ -z "$DIR" ] || [ ! -d "$DIR" ]; then
  echo "uso: bash $0 <pasta-dos-loops> [<site>/index.html]" >&2
  exit 2
fi
command -v ffprobe >/dev/null 2>&1 || { echo "ffprobe não encontrado (instale ffmpeg)" >&2; exit 2; }

fail=0
n=0
for mp4 in "$DIR"/*.mp4; do
  [ -e "$mp4" ] || continue
  n=$((n+1))
  base=$(basename "$mp4")
  hero=0
  case "$base" in *hero*) hero=1 ;; esac
  if [ "$hero" = 1 ]; then maxdur=8.2; maxkb=2560; minw=720; minh=1280; else maxdur=6.2; maxkb=3072; minw=1080; minh=1350; fi

  codec=$(ffprobe -v error -select_streams v:0 -show_entries stream=codec_name -of default=nw=1:nk=1 "$mp4")
  dur=$(ffprobe -v error -show_entries format=duration -of default=nw=1:nk=1 "$mp4")
  kb=$(( ( $(stat -c%s "$mp4") + 1023 ) / 1024 ))
  audio=$(ffprobe -v error -select_streams a -show_entries stream=index -of csv=p=0 "$mp4")
  w=$(ffprobe -v error -select_streams v:0 -show_entries stream=width -of default=nw=1:nk=1 "$mp4")
  h=$(ffprobe -v error -select_streams v:0 -show_entries stream=height -of default=nw=1:nk=1 "$mp4")

  poster=""
  for cand in "${mp4%.mp4}-poster.webp" "${mp4%.mp4}.webp"; do
    [ -f "$cand" ] && poster="$cand" && break
  done

  ok=1
  [ "$codec" = "h264" ] || { echo "FAIL $base: codec '$codec' (esperado h264)"; ok=0; }
  if [ -n "$audio" ]; then echo "FAIL $base: tem trilha de áudio"; ok=0; fi
  awk -v d="$dur" -v m="$maxdur" 'BEGIN{exit !(d<=m)}' || { echo "FAIL $base: ${dur}s > ${maxdur}s"; ok=0; }
  [ "$kb" -le "$maxkb" ] || { echo "FAIL $base: ${kb} KB > ${maxkb} KB"; ok=0; }
  if [ -z "$w" ] || [ -z "$h" ]; then
    echo "FAIL $base: resolução não detectada"; ok=0
  elif [ "$w" -lt "$minw" ] || [ "$h" -lt "$minh" ]; then
    echo "FAIL $base: ${w}x${h} < mínimo ${minw}x${minh} (NÃO baixar resolução para caber no peso)"; ok=0
  fi
  if [ -z "$poster" ]; then echo "FAIL $base: poster WebP não encontrado"; ok=0; fi

  if [ "$ok" = 1 ]; then
    echo "PASS $base: h264, sem áudio, ${w}x${h}, ${dur}s, ${kb} KB, poster $(basename "$poster")"
  else
    fail=1
  fi
done

if [ "$n" = 0 ]; then echo "FAIL nenhum .mp4 em $DIR" >&2; exit 1; fi

if [ -n "$HTML" ]; then
  if [ ! -f "$HTML" ]; then
    echo "FAIL html não encontrado: $HTML" >&2
    exit 1
  fi
  if grep -qiE 'fold-locked|cm-locked|page_fold_lock|cm_fold_lock' "$HTML"; then
    echo "FAIL $HTML: ainda tem trava de rolagem (fold-locked/cm-locked/page_fold_lock)"
    fail=1
  else
    echo "PASS $HTML: sem trava de rolagem"
  fi
  if grep -qE 'id="progressive-js"|__prog[[:space:]]*=' "$HTML"; then
    echo "PASS $HTML: carregamento progressivo presente"
  else
    echo "FAIL $HTML: script de carregamento progressivo ausente"
    fail=1
  fi
  if grep -qE 'prog:rest' "$HTML"; then
    echo "PASS $HTML: gatilho prog:rest presente"
  else
    echo "FAIL $HTML: gatilho prog:rest ausente"
    fail=1
  fi
fi

[ "$fail" = 0 ] && echo "OK — $n loop(s) dentro do padrão" || echo "REPROVADO — corrigir acima"
exit "$fail"
