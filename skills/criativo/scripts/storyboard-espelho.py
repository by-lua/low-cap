#!/usr/bin/env python3
"""Storyboard lado a lado: quadro da peça-mãe (esquerda) × imagem inicial nova (direita).

Uso:
  python3 -I storyboard-espelho.py --imagens <pasta-das-imagens> --maes <pasta-das-maes> \
      --saida <pasta-de-saida> --por-folha 4 CT23 CT24 CT26 ...

- <pasta-das-imagens>/<ID>.png|jpg = imagem inicial gerada para a peça <ID>.
- <pasta-das-maes>/<ID>-*/ = pasta da peça-mãe; o 1º .mp4 dela (ordem alfabética) dá o quadro de referência.
  Se a mãe tiver várias versões, passe --mae-arquivo "<trecho do nome>" para escolher (ex.: v1).
- --instante = segundo do vídeo-mãe usado como quadro (padrão 0.5, a abertura).
- Saída: <pasta-de-saida>/storyboard-0.jpg, storyboard-1.jpg... (cada folha = N pares, mãe | nova, com rótulo).
Caminhos podem ter espaço: tudo entra por argumento, nunca colado em string de código.
Sem dados de oferta aqui: o que muda por oferta são só os argumentos.
"""
import argparse
import glob
import os
import subprocess
import sys


def run(*a):
    subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True)


def achar_imagem(pasta, id_):
    for ext in ("png", "jpg", "jpeg", "webp"):
        p = os.path.join(pasta, f"{id_}.{ext}")
        if os.path.isfile(p):
            return p
    return None


def achar_mae(pasta, id_, trecho):
    cands = sorted(glob.glob(os.path.join(pasta, f"{id_}-*", "*.mp4")))
    if trecho:
        cands = [c for c in cands if trecho in os.path.basename(c)] or cands
    return cands[0] if cands else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--imagens", required=True)
    ap.add_argument("--maes", required=True)
    ap.add_argument("--saida", required=True)
    ap.add_argument("--por-folha", type=int, default=4)
    ap.add_argument("--instante", default="0.5")
    ap.add_argument("--mae-arquivo", default="")
    ap.add_argument("--largura", type=int, default=270)
    ap.add_argument("--altura", type=int, default=480)
    ap.add_argument("ids", nargs="+")
    a = ap.parse_args()
    os.makedirs(a.saida, exist_ok=True)
    w, h = a.largura, a.altura
    pares, faltam = [], []
    for id_ in a.ids:
        img, mae = achar_imagem(a.imagens, id_), achar_mae(a.maes, id_, a.mae_arquivo)
        if not img or not mae:
            faltam.append((id_, "sem imagem" if not img else "sem mãe"))
            continue
        m, n = os.path.join(a.saida, f"_mae-{id_}.jpg"), os.path.join(a.saida, f"_nova-{id_}.jpg")
        run("-ss", a.instante, "-i", mae, "-frames:v", "1", "-vf",
            f"scale={w}:{h},drawtext=text='MAE {id_}':x=6:y=6:fontsize=22:fontcolor=yellow:box=1:boxcolor=black@0.6", m)
        run("-i", img, "-frames:v", "1", "-vf",
            f"scale={w}:{h},drawtext=text='NOVA {id_}':x=6:y=6:fontsize=22:fontcolor=cyan:box=1:boxcolor=black@0.6", n)
        pares.append((m, n))
    for k in range(0, len(pares), a.por_folha):
        grupo = pares[k:k + a.por_folha]
        ins = [x for par in grupo for x in ("-i", par[0], "-i", par[1])]
        n = len(grupo) * 2
        fc = "".join(f"[{j}:v]" for j in range(n)) + f"hstack=inputs={n}"
        run(*ins, "-filter_complex", fc, os.path.join(a.saida, f"storyboard-{k // a.por_folha}.jpg"))
    for p in glob.glob(os.path.join(a.saida, "_*.jpg")):
        os.remove(p)
    print(f"{len(pares)} pares em {-(-len(pares) // a.por_folha)} folha(s) -> {a.saida}")
    for id_, motivo in faltam:
        print(f"PULADO {id_}: {motivo}", file=sys.stderr)
    sys.exit(1 if faltam else 0)


if __name__ == "__main__":
    main()
