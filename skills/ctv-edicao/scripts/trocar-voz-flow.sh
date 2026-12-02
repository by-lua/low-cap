#!/bin/bash
# uso: KIKI_CDP_PORT=9314 trocar-voz-flow.sh <clipe-original.mp4> <nome-da-voz-clonada (trecho)> <clipe-saida.mp4>
# Fluxo (regra de 17/11/2026): 1) tira o áudio do clipe INTEIRO do Flow; 2) KikiVoice «Modificador de Voz» troca pela voz clonada
# (mesma duração, mesmo ritmo, boca casa); 3) devolve o áudio novo ao clipe inteiro; 4) SÓ DEPOIS a montagem recorta o clipe (campo "ate" do spec).
# Nada de encaixar/esticar: o convertido sai no mesmo tempo. Captcha (se aparecer) é da pessoa. Voz clonada vale 24 h (subir a amostra de novo na Clonagem).
set -e
CLIP="$(realpath "$1")"; VOZ="$2"; OUT="$(realpath -m "$3")"; S="$(cd "$(dirname "$0")" && pwd)"
W="$(dirname "$OUT")/.troca-$(basename "$OUT" .mp4)"; mkdir -p "$W"
ffmpeg -y -loglevel error -i "$CLIP" -vn -ac 1 -ar 44100 "$W/origem.wav"
KIKI_CDP_PORT="${KIKI_CDP_PORT:-9314}" node "$S/kiki-trocar-voz.cjs" "$W/origem.wav" "$VOZ" "$W/convertido.mp3"
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$CLIP")
# 22/11/2026: o conversor corta o silêncio do começo; devolve o mesmo silêncio inicial do clipe original (sem API). Desligar: SEM_SYNC=1.
DELAY=0; [ "${SEM_SYNC:-0}" = "1" ] || DELAY=$(~/Developer/legenda-karaoke/.venv/bin/python "$S/sync-onset-voz.py" "$CLIP" "$W/convertido.mp3" 2>/dev/null || echo 0)
MS=$(python3 -c "print(int(round(float('$DELAY')*1000)))")
if [ "$MS" -gt 40 ]; then PRE="adelay=${MS}|${MS},"; elif [ "$MS" -lt -40 ]; then PRE="atrim=start=$(python3 -c "print(-float('$DELAY'))"),asetpts=PTS-STARTPTS,"; else PRE=""; fi
echo "alinhamento do começo da voz: ${DELAY}s"
ffmpeg -y -loglevel error -i "$CLIP" -i "$W/convertido.mp3" -map 0:v -map 1:a -c:v copy -af "${PRE}loudnorm=I=-16:TP=-1.5:LRA=11,apad" -t "$D" -c:a aac -b:a 192k "$OUT"
echo "ok $OUT"
