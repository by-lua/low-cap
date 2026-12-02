#!/usr/bin/env python3
"""trocar-voz-clipe.py — regra (16/11/2026): em TODO clipe do Flow em que a pessoa fala (exceto o clipe-amostra de onde saiu o clone),
o áudio original sai e a fala é regravada com a voz CLONADA (KikiVoice), encaixada no tempo da boca. O Flow muda a voz de um clipe pro outro;
a voz clonada é a única fixa.

Uso: KIKI_ASR_LANG=<es|it|fr...> [KIKI_CONVERTIDO=1] trocar-voz-clipe.py <clipe.mp4> "<texto exato da fala>" <fala-clonada.(mp3|wav)> <saida.wav>
 - KIKI_CONVERTIDO=1 (MÉTODO PADRÃO, pessoa 16/11/2026): a fala veio do «Modificador de Voz» do KikiVoice (kiki-trocar-voz.cjs), que mantém o ritmo/pausas da fala original;
   então NÃO estica: só recoloca o atraso (o conversor corta o silêncio do começo). Sem a variável = fala gerada por texto (TTS), que precisa de atempo.
 - mede (ASR Groq, timestamp de palavra) onde a pessoa fala no clipe e onde fala o clone;
 - ajusta a duração do clone à da boca com atempo (limite ±20%; fora disso avisa: regerar o clone mais rápido/lento);
 - saída: wav mono 48 kHz, loudnorm -16 LUFS, do tamanho do clipe, com a fala começando onde a boca começa. No Remotion/edição: clipe MUDO + este wav.
"""
import json, os, subprocess, sys, tempfile
clip, texto, clone, saida = sys.argv[1:5]
LANG = os.environ.get('KIKI_ASR_LANG')
if not LANG: sys.exit('defina KIKI_ASR_LANG (idioma da fala: it, es, fr...)')
KEY = [l.strip().split('=', 1)[1] for l in open(os.path.expanduser('~/.config/watch/.env')) if l.startswith('GROQ_API_KEY=')][0]
n = len(texto.split())

def run(*a): subprocess.run(a, check=True, capture_output=True)
def dur(f): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout)
def palavras(audio):
    with tempfile.TemporaryDirectory() as t:
        w = f'{t}/a.wav'; run('ffmpeg', '-y', '-v', 'quiet', '-i', audio, '-vn', '-ac', '1', '-ar', '16000', w)
        r = subprocess.run(['curl', '-s', 'https://api.groq.com/openai/v1/audio/transcriptions', '-H', 'Authorization: Bearer ' + KEY, '-F', 'file=@' + w, '-F', 'model=whisper-large-v3', '-F', 'language=' + LANG, '-F', 'response_format=verbose_json', '-F', 'timestamp_granularities[]=word'], capture_output=True, text=True)
    ws = json.loads(r.stdout).get('words', [])
    if len(ws) < max(2, n - 2): sys.exit(f'ASR achou {len(ws)} palavras, esperava ~{n}: o áudio não é a fala esperada')
    return ws[0]['start'], ws[min(n, len(ws)) - 1]['end']

s0, e0 = palavras(clip)
c0, c1 = palavras(clone)
CONV = os.environ.get('KIKI_CONVERTIDO') == '1'
f = (c1 - c0) / (e0 - s0)
fc = 1.0 if CONV else min(1.20, max(0.80, f))
if CONV and abs(f - 1) > 0.08: print(f'AVISO: conversão alterou o ritmo (fator {f:.2f}); conferir a sincronia')
if (not CONV) and fc != f: print(f'AVISO: clone {c1 - c0:.2f}s × boca {e0 - s0:.2f}s (fator {f:.2f}) fora de ±20%: usando {fc:.2f}; regerar o clone mais rápido/lento')
d = dur(clip)
if CONV:
    off = s0 - c0
    pre = max(0.0, -off); atraso = max(0, round(off * 1000))
else:
    pre = max(0.0, c0 - 0.05)
    atraso = max(0, round((s0 - 0.05) * 1000))
af = f'{"" if CONV else f"atempo={fc:.4f},"}loudnorm=I=-16:TP=-2:LRA=11,adelay={atraso}|{atraso},apad=whole_dur={d:.3f},atrim=0:{d:.3f}'
run('ffmpeg', '-y', '-v', 'quiet', '-ss', f'{pre:.3f}', '-t', f'{(d if CONV else c1 - pre + 0.12):.3f}', '-i', clone, '-af', af, '-ac', '1', '-ar', '48000', saida)
print(f'OK {saida} | boca {s0:.2f}-{e0:.2f}s | clone {c0:.2f}-{c1:.2f}s | atempo {fc:.3f} | clipe {d:.2f}s')
