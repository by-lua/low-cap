#!/usr/bin/env python3
"""Auditoria de espelho (mãe × país novo): tipo de abertura da mãe + contagem de palavras da narração.

Uso:
  python3 -I auditar-espelho.py --maes <pasta-das-maes> --pecas <pasta-das-pecas-do-pais> \
      --saida <pasta-para-folhas-de-contato>

- <pasta-das-pecas-do-pais>/<peça>/montagem-spec.json deve ter `mae` (nome da pasta da mãe; aceita também `mae_ar`),
  `abertura_flow` (bool) e, opcionalmente, `palavras_gancho`.
  Texto PT: <peça>/gancho-falado-pt.txt (opcional) e <peça>/roteiro-narracao-pt.txt.
- Texto da mãe: 1º arquivo roteiro*.txt achado dentro da pasta da mãe.
- Gera folhas de contato (quadros de 0,5 s e 3 s de cada mãe) em --saida: olhe e classifique cada abertura
  (A expert falando · B take de material · C b-roll/stock · D outro) e compare com `abertura_flow`.
- Imprime tabela: palavras da mãe × palavras PT (gancho entra se a abertura PT NÃO é falada por expert).
  Diferença > 15% = conferir (tradução pode alongar até ~10%). Atenção: o arquivo de roteiro da mãe às vezes
  inclui o gancho (`roteiro-es.txt`) e às vezes só o corpo (`roteiro-corpo/kiki/resto`); em peça com expert falando
  o PT não soma o gancho, então a diferença negativa de até o tamanho do gancho (~12-21 palavras) é esperada
  quando o arquivo da mãe inclui o gancho.
Caminhos aceitam espaço (entram por argumento). Sem dado de oferta no código.
"""
import argparse
import glob
import json
import os
import re
import subprocess


def palavras(t):
    return len(re.findall(r"\w+", t))


def ler(p):
    try:
        return open(p, encoding="utf-8").read()
    except OSError:
        return ""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--maes", required=True)
    ap.add_argument("--pecas", required=True)
    ap.add_argument("--saida", required=True)
    a = ap.parse_args()
    os.makedirs(a.saida, exist_ok=True)
    linhas, quadros = [], []
    for d in sorted(os.listdir(a.pecas)):
        sp = os.path.join(a.pecas, d, "montagem-spec.json")
        if d.startswith("_") or not os.path.isfile(sp):
            continue
        s = json.load(open(sp, encoding="utf-8"))
        mae = s.get("mae") or s.get("mae_ar")
        md = os.path.join(a.maes, mae) if mae else ""
        rot = sorted(glob.glob(os.path.join(md, "**", "roteiro*.txt"), recursive=True))
        vid = sorted(glob.glob(os.path.join(md, "*.mp4")))
        gancho = ler(os.path.join(a.pecas, d, "gancho-falado-pt.txt")).strip()
        corpo = ler(os.path.join(a.pecas, d, "roteiro-narracao-pt.txt"))
        falada = bool(s.get("abertura_flow"))
        pal_pt = palavras(corpo) + (0 if falada or s.get("gancho_na_narracao") else palavras(gancho))
        pal_mae = palavras(ler(rot[0])) if rot else 0
        dif = f"{(pal_pt - pal_mae) / pal_mae * 100:+.0f}%" if pal_mae else "?"
        linhas.append((s.get("peca", d), "expert-fala" if falada else "sem-expert", pal_mae, pal_pt, dif,
                       os.path.basename(rot[0]) if rot else "SEM-ROTEIRO-MAE", "ok" if vid else "SEM-VIDEO-MAE"))
        if vid:
            for t in ("0.5", "3.0"):
                q = os.path.join(a.saida, f"_{len(quadros):03d}.jpg")
                subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", t, "-i", vid[0], "-frames:v", "1", "-vf",
                                f"scale=200:-1,drawtext=text='{s.get('peca', d)}':x=6:y=6:fontsize=22:fontcolor=yellow:box=1:boxcolor=black@0.6", q])
                quadros.append(q)
    for k in range(0, len(quadros), 18):
        grupo = quadros[k:k + 18]
        ins = [x for q in grupo for x in ("-i", q)]
        fc = "".join(f"[{j}:v]" for j in range(len(grupo))) + f"xstack=inputs={len(grupo)}:layout=" + \
             "|".join(f"{(j % 6) * 200}_{(j // 6) * 356}" for j in range(len(grupo)))
        subprocess.run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", fc, os.path.join(a.saida, f"aberturas-maes-{k // 18}.jpg")])
    for q in quadros:
        os.remove(q)
    print("peça | abertura PT | palavras mãe | palavras PT | dif | roteiro mãe | vídeo mãe")
    for l in linhas:
        print(*l, sep=" | ")


if __name__ == "__main__":
    main()
