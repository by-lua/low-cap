#!/usr/bin/env python3
"""ElevenLabs por API (setup KIE: voz principal). Chave: ELEVENLABS_API_KEY (de <COFRE-DE-CREDENCIAIS>). Caminhos por argumento.
  voz-elevenlabs.py clonar <amostra.wav> "<nome da voz>"        -> imprime o voice_id (clone instantaneo, sem custo por clone)
  voz-elevenlabs.py falar <voice_id> <linhas.txt> <pasta-saida> [primeira-numeracao=1]
        -> 1 mp3 por linha do txt (l<N>.mp3), modelo PADRAO eleven_v4_turbo (regra de 04/12/2026; troca por ELEVEN_MODELO=...), language es; imprime duracao e caracteres
Licoes (04/12/2026): o clone herda o som do audio-base; se o clipe do Grok sai abafado o clone tambem (medido: agudos acima de 4 kHz ~18 dB abaixo do total);
a correcao e EQ de presenca nos DOIS trechos (ver references/PROCESSO-KIE-VIDEO-FALADO.md). Amostra: 7 s limpas de fala bastaram para o clone instantaneo."""
import sys, os, json, subprocess, urllib.request, uuid
key = os.environ["ELEVENLABS_API_KEY"]
def multipart(campos, arq):
    b = uuid.uuid4().hex; corpo = b""
    for k, v in campos.items(): corpo += ("--%s\r\nContent-Disposition: form-data; name=\"%s\"\r\n\r\n%s\r\n" % (b, k, v)).encode()
    corpo += ("--%s\r\nContent-Disposition: form-data; name=\"files\"; filename=\"%s\"\r\nContent-Type: audio/wav\r\n\r\n" % (b, os.path.basename(arq))).encode() + open(arq, "rb").read() + ("\r\n--%s--\r\n" % b).encode()
    return corpo, "multipart/form-data; boundary=" + b
if sys.argv[1] == "clonar":
    corpo, ct = multipart({"name": sys.argv[3], "remove_background_noise": "false"}, sys.argv[2])
    r = urllib.request.Request("https://api.elevenlabs.io/v1/voices/add", data=corpo, headers={"xi-api-key": key, "Content-Type": ct})
    print(json.load(urllib.request.urlopen(r, timeout=180))["voice_id"])
elif sys.argv[1] == "falar":
    vid, linhas, out = sys.argv[2:5]; n0 = int(sys.argv[5]) if len(sys.argv) > 5 else 1; os.makedirs(out, exist_ok=True); tot = 0
    for i, t in enumerate([l.strip() for l in open(linhas, encoding="utf8") if l.strip()], n0):
        body = json.dumps({"text": t, "model_id": os.environ.get("ELEVEN_MODELO", "eleven_v4_turbo"), "language_code": os.environ.get("ELEVEN_LANG", "es"), "voice_settings": {"stability": 0.5, "similarity_boost": 0.85, "style": 0.2, "use_speaker_boost": True}}).encode()
        r = urllib.request.Request("https://api.elevenlabs.io/v1/text-to-speech/%s?output_format=mp3_44100_128" % vid, data=body, headers={"xi-api-key": key, "Content-Type": "application/json"})
        f = os.path.join(out, "l%d.mp3" % i); open(f, "wb").write(urllib.request.urlopen(r, timeout=180).read()); tot += len(t)
        d = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.strip()
        print(f, d, "s", len(t), "car")
    print("caracteres:", tot)
