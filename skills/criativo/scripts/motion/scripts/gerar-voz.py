#!/usr/bin/env python3
"""Gera a narração cena a cena (m1..m8) com uma voz do ElevenLabs.

Uso: python3 -I gerar-voz.py <pasta-do-projeto> <apelido> <voice_id> [public_owner_id]
Saída: <projeto>/audio/<apelido>/m1.mp3 … m8.mp3 + dur.json (duração real de cada cena).
ELEVEN_SO=3,8 regera só essas cenas (economiza caracteres).
Modelo padrão eleven_v4_turbo (regra da casa); troque com ELEVEN_MODELO.
Voz da biblioteca pública precisa estar na conta: se a API recusar, adiciona com public_owner_id.
"""
import json, os, re, subprocess, sys, urllib.error, urllib.request

proj, nick, vid = sys.argv[1], sys.argv[2], sys.argv[3]
owner = sys.argv[4] if len(sys.argv) > 4 else None

key = None
for line in open(os.path.expanduser("<COFRE-DE-CREDENCIAIS>")):
    if line.startswith("ELEVENLABS_API_KEY="):
        key = line.split("=", 1)[1].strip().strip("\"'")

# textos de cada cena, lidos do timeline.ts (fonte única)
src = open(os.path.join(proj, "src", "timeline.ts"), encoding="utf-8").read()
textos = re.findall(r'^const L(\d) = w\("(.+)"\);$', src, re.M)
modelo = os.environ.get("ELEVEN_MODELO", "eleven_v4_turbo")
out = os.path.join(proj, "audio", nick)
os.makedirs(out, exist_ok=True)


def post(url, body, headers):
    r = urllib.request.Request(url, data=body, headers=headers)
    return urllib.request.urlopen(r, timeout=120).read()


def tts(texto):
    body = json.dumps({
        "text": texto, "model_id": modelo, "language_code": "pt",
        "voice_settings": {"stability": 0.5, "similarity_boost": 0.75, "style": 0.0, "use_speaker_boost": True},
    }).encode()
    h = {"xi-api-key": key, "Content-Type": "application/json", "User-Agent": "Mozilla/5.0"}
    r = post(f"https://api.elevenlabs.io/v1/text-to-speech/{vid}/with-timestamps?output_format=mp3_44100_128", body, h)
    return json.loads(r)


def adicionar():
    body = json.dumps({"new_name": f"motion-{nick}"}).encode()
    h = {"xi-api-key": key, "Content-Type": "application/json", "User-Agent": "Mozilla/5.0"}
    post(f"https://api.elevenlabs.io/v1/voices/add/{owner}/{vid}", body, h)


so = [x for x in os.environ.get("ELEVEN_SO", "").split(",") if x]  # ex.: ELEVEN_SO=8 regera só a cena 8
durs = json.load(open(os.path.join(out, "dur.json"))) if so and os.path.exists(os.path.join(out, "dur.json")) else {}
for n, texto in textos:
    if so and n not in so:
        continue
    for tentativa in (1, 2):
        try:
            resp = tts(texto)
            break
        except urllib.error.HTTPError as e:
            msg = e.read().decode()[:300]
            if tentativa == 1 and owner and e.code in (400, 401, 404, 422):
                print("voz fora da conta, adicionando…", msg[:120])
                adicionar()
                continue
            print("ERRO", e.code, msg)
            sys.exit(1)
    import base64
    arq = os.path.join(out, f"m{n}.mp3")
    open(arq, "wb").write(base64.b64decode(resp["audio_base64"]))
    al = resp.get("normalized_alignment") or resp["alignment"]
    ch, ts, te = al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]
    palavras, atual, ini = [], "", None
    for c, a, b in zip(ch, ts, te):
        if c.isspace():
            if atual:
                palavras.append({"w": atual, "from": ini, "to": fim}); atual = ""
        else:
            if not atual: ini = a
            atual += c; fim = b
    if atual: palavras.append({"w": atual, "from": ini, "to": fim})
    json.dump(palavras, open(os.path.join(out, f"m{n}.json"), "w"), ensure_ascii=False)
    d = float(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", arq]).decode().strip())
    durs[f"m{n}"] = round(d, 3)
    print(f"m{n}: {len(texto)} caracteres, {d:.2f}s")
json.dump(durs, open(os.path.join(out, "dur.json"), "w"))
print("total", round(sum(durs.values()), 2), "s")
