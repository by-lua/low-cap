#!/usr/bin/env python3
"""Confere um clipe falado do Flow: transcrição × fala esperada, fim da fala e silêncio final.
Uso: python3 -I conferir-clipe.py <clipe.mp4> "<fala esperada>"
Gate (criativo § Duração): fala completa, sem palavra extra, silêncio depois da última palavra >= 1,0 s.
Transcrição: Groq whisper-large-v3 (chave em ~/.config/watch/.env), idioma pt, só envia o áudio do clipe."""
import json
import os
import re
import subprocess
import sys
import tempfile
import urllib.request
import uuid


def norm(t):
    return re.sub(r'[^\w]', '', t.lower())


def main(clipe, esperado):
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', clipe],
                               capture_output=True, text=True, check=True).stdout)
    with tempfile.TemporaryDirectory() as d:
        wav = os.path.join(d, 'a.wav')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', clipe, '-vn', '-ac', '1', '-ar', '16000', wav], check=True)
        env = open(os.path.expanduser('~/.config/watch/.env')).read()
        key = re.search(r'GROQ_API_KEY\s*=\s*["\']?([^"\'\s]+)', env).group(1)
        b = uuid.uuid4().hex
        body = b''
        for k, v in [('model', 'whisper-large-v3'), ('language', 'pt'), ('response_format', 'verbose_json'),
                     ('timestamp_granularities[]', 'word')]:
            body += f'--{b}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode()
        body += (f'--{b}\r\nContent-Disposition: form-data; name="file"; filename="a.wav"\r\n'
                 'Content-Type: audio/wav\r\n\r\n').encode() + open(wav, 'rb').read() + f'\r\n--{b}--\r\n'.encode()
        req = urllib.request.Request('https://api.groq.com/openai/v1/audio/transcriptions', data=body, headers={
            'Authorization': 'Bearer ' + key, 'Content-Type': 'multipart/form-data; boundary=' + b,
            'User-Agent': 'qa-client/1.0'})
        j = json.load(urllib.request.urlopen(req, timeout=120))
    pal = [w for w in j['words'] if w['start'] < dur]
    texto = ' '.join(w['word'] for w in pal)
    fim = pal[-1]['end'] if pal else 0
    folga = dur - fim
    igual = norm(texto) == norm(esperado)
    print('transcrição:', texto)
    print('esperada   :', esperado)
    print(f'fala {"IGUAL" if igual else "DIFERENTE"} · 1ª palavra {pal[0]["start"]:.2f}s · última termina {fim:.2f}s · clipe {dur:.2f}s · silêncio final {folga:.2f}s',
          '· OK' if igual and folga >= 1.0 else '· CONFERIR')
    sys.exit(0 if igual and folga >= 1.0 else 2)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
