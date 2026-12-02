#!/usr/bin/env python3
"""Corta o áudio único de um criativo (gerado numa só chamada do KikiVoice) em uma wav por frase.
Uso: KIKI_ASR_LANG=<es|it|fr...> kiki-cortar.py <completo.mp3> <linhas.json> <pasta-saida>   (idioma da transcricao: sempre explicito, padrao es so por compatibilidade)
  linhas.json = [["<nome-da-frase>", "<texto da frase>"], ...] na MESMA ordem do texto enviado (uma frase por linha).
Alinha as palavras do roteiro às da transcrição (Groq whisper, chave em ~/.config/watch/.env) com difflib, tolerante a números
(«73» vs «setenta y tres»); corta no meio da pausa entre a última palavra de uma frase e a primeira da próxima. Escreve <pasta-saida>/<nome>.wav (mono 24 kHz)."""
import difflib, json, os, re, subprocess, sys, unicodedata
mp3, linhas, saida = sys.argv[1:4]
L = json.load(open(linhas))
key = [l.strip().split('=', 1)[1] for l in open(os.path.expanduser('~/.config/watch/.env')) if l.startswith('GROQ_API_KEY=')][0]
r = subprocess.run(['curl', '-s', 'https://api.groq.com/openai/v1/audio/transcriptions', '-H', 'Authorization: Bearer ' + key, '-F', 'file=@' + mp3, '-F', 'model=whisper-large-v3', '-F', 'language=' + os.environ.get('KIKI_ASR_LANG', 'es'), '-F', 'response_format=verbose_json', '-F', 'timestamp_granularities[]=word'], capture_output=True, text=True)
ws = json.loads(r.stdout)['words']
norm = lambda s: re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode())
script = [w for n, tx in L for w in tx.split()]
S = [norm(w) for w in script]; A = [norm(w['word']) for w in ws]
mapa = {}
for bl in difflib.SequenceMatcher(None, S, A, autojunk=False).get_matching_blocks():
    for k in range(bl.size): mapa[bl.a + k] = bl.b + k
print('palavras roteiro', len(script), 'ASR', len(ws), 'casadas', len(mapa))
if len(mapa) < 0.9 * len(script): sys.exit('ERRO: alinhamento fraco (o áudio não é o texto esperado? clone baixado errado?); conferir à mão')
def idx(si):
    if si in mapa: return mapa[si]
    ant = max((k for k in mapa if k < si), default=None); pos = min((k for k in mapa if k > si), default=None)
    if ant is None: return 0
    if pos is None: return len(ws) - 1
    return mapa[ant] + round((si - ant) * (mapa[pos] - mapa[ant]) / (pos - ant))
dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', mp3], capture_output=True, text=True).stdout)
os.makedirs(saida, exist_ok=True); i = 0; ini = 0.0
for nome, texto in L:
    i += len(texto.split()); last = idx(i - 1); nxt = idx(i) if i < len(script) else None
    fim = (ws[last]['end'] + ws[nxt]['start']) / 2 if nxt is not None and nxt > last else (dur if nxt is None else ws[last]['end'] + 0.15)
    subprocess.run(['ffmpeg', '-v', 'quiet', '-y', '-i', mp3, '-ss', f'{max(ini, 0):.3f}', '-to', f'{fim:.3f}', '-ac', '1', '-ar', '24000', f'{saida}/{nome}.wav'])
    print(f'  {nome}: {ini:.2f}-{fim:.2f} s ({fim - ini:.1f}s) fim «{ws[last]["word"]}» (roteiro «{texto.split()[-1]}»)')
    ini = fim
