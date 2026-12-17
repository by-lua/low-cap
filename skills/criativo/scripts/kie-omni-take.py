#!/usr/bin/env python3
"""Clipe imagem->video no KIE Gemini Omni Flash 1.2 (padrao de video, GERADOR-KIE.md). Uso:
  kie-omni-take.py <prompt.txt> <imagem-inicial> <saida.mp4> [duracao-s 3-15, padrao 6]
Chave: KIE_API_KEY no ambiente. Caminhos por argumento (pasta com espaco ok).
TRAVAS (incidente 12/12/2026: dois uploads com o mesmo nome, o clipe do take 1 saiu da imagem do take 4):
 1) nome do upload = hash do CONTEUDO da imagem (nunca fixo, nunca colide);
 2) depois de gerar, extrai o 1o frame do mp4 e o salva ao lado (<saida>.frame0.jpg) ao lado de uma copia da imagem de origem
    (<saida>.origem.jpg): confira os dois a olho ANTES de entregar; o script tambem recusa se a diferenca media for grande.
 3) trava da pessoa: so roda com APROVADO-PESSOA.txt numa pasta acima da imagem (imagens aprovadas antes do video)."""
import sys, os, json, base64, hashlib, subprocess, urllib.request
pf, img, out = sys.argv[1:4]; dur = int(sys.argv[4]) if len(sys.argv) > 4 else 6
def aprovado(p):
    d = os.path.dirname(os.path.realpath(p))
    for _ in range(5):
        if os.path.exists(os.path.join(d, "APROVADO-PESSOA.txt")): return True
        d = os.path.dirname(d)
    return False
if not aprovado(img): sys.exit("RECUSADO: mostre as imagens a pessoa e crie APROVADO-PESSOA.txt na pasta TAKES-ENTREGAVEL so depois do OK escrito dela.")
raw = open(img, "rb").read(); h = hashlib.sha256(raw).hexdigest()[:16]
mime = "image/png" if img.lower().endswith(".png") else "image/jpeg"
b64 = "data:%s;base64,%s" % (mime, base64.b64encode(raw).decode())
key = os.environ["KIE_API_KEY"]
req = urllib.request.Request("https://kieai.redpandaai.co/api/file-base64-upload", data=json.dumps({"base64Data": b64, "uploadPath": "images/user-uploads", "fileName": "omni-%s.%s" % (h, "png" if mime.endswith("png") else "jpg")}).encode(), headers={"Authorization": "Bearer " + key, "Content-Type": "application/json"})
url = json.load(urllib.request.urlopen(req, timeout=120))["data"]["downloadUrl"]
inp = json.dumps({"prompt": open(pf, encoding="utf8").read().strip().replace("\n", " "), "first_frame_url": url, "aspect_ratio": "9:16", "resolution": "720p", "duration": dur})
cli = os.path.expanduser("~/.agents/skills/kie-models/scripts/kie-cli.mjs")
p = subprocess.run(["node", cli, "run", "google/gemini-omni-flash-1-2", "--input", inp, "--max-credits", str(dur * 9 + 16), "--out", out], capture_output=True, text=True)
print(p.stdout[-300:], p.stderr[-300:])
if not os.path.exists(out): sys.exit(1)
f0 = out + ".frame0.jpg"; fo = out + ".origem.jpg"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", out, "-frames:v", "1", "-vf", "scale=96:160", f0])
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", img, "-vf", "scale=96:160", fo])
r = subprocess.run(["ffmpeg", "-v", "error", "-i", f0, "-i", fo, "-lavfi", "[0][1]blend=all_mode=difference,scale=1:1:flags=area,format=gray", "-frames:v", "1", "-f", "rawvideo", "-"], capture_output=True)
d = r.stdout[0] if r.stdout else -1
print("diferenca media 1o frame x imagem de origem: %.1f (0=igual; >25 = imagem errada)" % d)
if d > 25: sys.exit("ALERTA: o 1o frame NAO bate com a imagem de origem. Nao entregue; confira %s e %s" % (f0, fo))
