#!/usr/bin/env python3
"""animar-paginas.py — ESTILO «paginas deslizando» (imagem animada sem pessoa): paginas REAIS do produto deslizando uma sobre a outra (4:5, 1080x1350, 30 fps).
Skill ctv-formatos, formato imagem-animada. Textos NUNCA ficam no script: vêm de flags (idioma/produto/preço da oferta).

Uso: python3 animar-paginas.py --faixa "<TEXTO DA FAIXA>" --preco "<selo de preço>" --cta "<TEXTO DO BOTAO>" <mesa-4x5.png> <saida.mp4> <quadro-estatico.png> <pag1.jpg> ... <pagN.jpg>
(requer Pillow: no PC sem PIL, `python3 -m venv /tmp/x && /tmp/x/bin/pip install pillow`)
 - mesa: foto da mesa SEM paginas (1080x1350). Paginas entram pela direita (ease-out), cada uma
   fica HOLD s; a seguinte cobre a anterior com sombra. Faixa, selo, botao fixos; seta vermelha pulando.
 - quadro estatico = primeiro quadro (pagina 1 em repouso, com overlays e seta).
Tudo em PIL; os quadros vao por pipe raw para o ffmpeg (libx264, yuv420p, bt709).
"""
import sys, os, subprocess, math, importlib.util
from PIL import Image, ImageFilter, ImageChops, ImageDraw

here = os.path.dirname(os.path.abspath(__file__))
_sp = importlib.util.spec_from_file_location("mi", os.path.join(here, "desenho.py"))
mi = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(mi)

W, H, FPS = 1080, 1350, 30
HOLD, SLIDE = 2.2, 0.55
PW = 960                      # largura da pagina na tela (A4 deitado)
CY = 625                      # centro vertical das paginas
ROT = [-1.2, 1.4, -0.8, 1.0, -1.5, 0.7, -0.6, 1.1]
DX = [0, 9, -8, 7, -10, 6, -6, 8]
DY = [0, -6, 8, -4, 5, -7, 6, -3]


def ease(t):
    t = max(0.0, min(1.0, t))
    return 1 - (1 - t) ** 3


def prepara_pagina(path, i):
    pg = Image.open(path).convert("RGB")
    ph = round(PW * pg.height / pg.width)
    pg = pg.resize((PW, ph), Image.LANCZOS)
    rgba = pg.convert("RGBA")
    # leve borda de papel
    ImageDraw.Draw(rgba).rectangle([0, 0, PW - 1, ph - 1], outline=(70, 50, 30, 120), width=1)
    pad = 60
    canvas = Image.new("RGBA", (PW + 2 * pad, ph + 2 * pad), (0, 0, 0, 0))
    # sombra
    sh = Image.new("L", canvas.size, 0)
    ImageDraw.Draw(sh).rectangle([pad + 6, pad + 12, pad + PW + 6, pad + ph + 12], fill=170)
    sh = sh.filter(ImageFilter.GaussianBlur(14))
    canvas.paste((0, 0, 0, 255), (0, 0), sh)
    canvas.alpha_composite(rgba, (pad, pad))
    canvas = canvas.rotate(ROT[i % len(ROT)], resample=Image.BICUBIC, expand=True)
    return canvas


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--faixa", required=True); ap.add_argument("--preco", required=True); ap.add_argument("--cta", required=True)
    ap.add_argument("mesa"); ap.add_argument("saida"); ap.add_argument("quadro"); ap.add_argument("paginas", nargs="+")
    a = ap.parse_args()
    mesa_p, saida, quadro, pages = a.mesa, os.path.abspath(a.saida), a.quadro, a.paginas
    mesa = Image.open(mesa_p).convert("RGB")
    if mesa.size != (W, H):
        raise SystemExit(f"ERRO: mesa {mesa.size}, precisa 1080x1350")
    sprites = [prepara_pagina(p, i) for i, p in enumerate(pages)]
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    mi.faixa(ov, a.faixa, y=34)
    mi.selo(ov, a.preco, y=140)
    mi.botao(ov, a.cta, y=1196)
    seta = Image.open(os.path.join(here, "seta-card.png")).convert("RGBA")

    n = len(sprites)
    total = HOLD * n
    nfr = int(round(total * FPS))
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
           "-r", str(FPS), "-i", "-", "-an", "-c:v", "libx264", "-preset", "slow", "-crf", "16",
           "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
           "-movflags", "+faststart", saida]
    ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(nfr):
        t = f / FPS
        fr = mesa.copy()
        for i, sp in enumerate(sprites):
            t0 = i * HOLD
            if t < t0 - 1e-9 and i > 0:
                break
            k = 1.0 if i == 0 else ease((t - t0) / SLIDE)
            if k <= 0:
                break
            x_rest = (W - sp.width) // 2 + DX[i % len(DX)]
            y = CY - sp.height // 2 + DY[i % len(DY)]
            x = int(x_rest + (1 - k) * (W - x_rest + 40))
            fr.paste(sp.convert("RGB"), (x, y), sp.getchannel("A"))
        fr.paste(ov.convert("RGB"), (0, 0), ov.getchannel("A"))
        fr.paste(seta.convert("RGB"), (440, int(1012 + 14 * math.sin(9 * t))), seta.getchannel("A"))
        rgb = fr
        if f == 0:
            rgb.save(quadro, quality=95)
        ff.stdin.write(rgb.tobytes())
    ff.stdin.close(); ff.wait()
    print("ok", saida, nfr, "quadros")


if __name__ == "__main__":
    main()
