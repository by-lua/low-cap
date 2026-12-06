#!/usr/bin/env python3
"""Portão de OCR: confere as palavras de uma página-imagem gerada contra o prompt/texto dela.

Uso:
  conferir-pagina.py <imagem.png> <prompt.txt> [--idioma por] [--proibidas "Preguntas,Año,..."]
  conferir-pagina.py <pasta com .png> <pasta com prompts> ...   (lote: casa norte-X.png com norte-X.txt)

Saída: SEM ALARME / REPROVA por página («sem alarme» NÃO é aprovação: título e rótulos ornamentados o OCR não lê), com a lista de palavras. Código de saída 1 se alguma reprovar.
Reprova quando: (1) aparece palavra PROIBIDA (idioma errado/grafia da origem); (2) falta palavra CRÍTICA
(título, rótulos das caixas e as «grafias exatas» do prompt) mesmo com busca aproximada.
O OCR erra texto pequeno e decorado: AVISO não reprova, mas vai para revisão visual por recorte.
O OCR NÃO substitui o OK da pessoa; ele só barra o erro óbvio antes de mostrar a página.
Requer: tesseract (+ tesseract-data-por) e ImageMagick (`magick`).
"""
import argparse, difflib, re, subprocess, sys, tempfile, unicodedata
from pathlib import Path

# palavras da língua de ORIGEM (ES/FR/EN) que nunca podem aparecer numa página PT-PT. Acrescentar por oferta com --proibidas.
PROIBIDAS_PADRAO = [
    "preguntas", "prácticas", "practicas", "correspondencias", "intenciones", "energías", "energias del", "rituales",
    "calendario", "año", "mágico del", "lunas", "luna llena", "luna nueva", "deseo", "notas de mi ciclo",
    "questions", "pratiques", "intentions", "mois", "voeu",
    # meses e rótulos da ES que não existem em PT-PT (acrescentar os da origem de cada oferta)
    "enero", "febrero", "mayo", "junio", "septiembre", "octubre", "noviembre", "diciembre", "marzo",
    "agenda mágica del", "energía del mes", "mi deseo", "mis intenciones", "preguntas para",
]

def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9ç ]", " ", s)

def ocr(img, idioma):
    """Divide a página em faixas com sobreposição, melhora o contraste e passa cada uma pelo tesseract."""
    with tempfile.TemporaryDirectory() as td:
        h = int(subprocess.run(["magick", "identify", "-format", "%h", str(img)], capture_output=True, text=True).stdout)
        w = int(subprocess.run(["magick", "identify", "-format", "%w", str(img)], capture_output=True, text=True).stdout)
        texto = []
        passo, faixa = h // 6, h // 6 + h // 12
        for i in range(6):
            y = max(0, i * passo - h // 24)
            out = Path(td) / f"f{i}.png"
            subprocess.run(["magick", str(img), "-crop", f"{w}x{faixa}+0+{y}", "+repage", "-colorspace", "Gray",
                            "-resize", "200%", "-normalize", "-sharpen", "0x1", str(out)], check=True)
            for psm in ("6", "11"):
                r = subprocess.run(["tesseract", str(out), "-", "-l", idioma, "--psm", psm], capture_output=True, text=True)
                texto.append(r.stdout)
        return "\n".join(texto)

def palavras(s):
    return [p for p in norm(s).split() if len(p) > 2]

def achou(palavra, vocab):
    if palavra in vocab:
        return True
    return bool(difflib.get_close_matches(palavra, vocab, n=1, cutoff=0.82))

def criticas(prompt):
    """Título, rótulos entre «», 'Exact ... spellings' e palavras soletradas do prompt."""
    out = []
    for m in re.finditer(r"«([^»]{2,60})»", prompt):
        out += palavras(m.group(1))
    m = re.search(r"spellings[^:]*:(.*?)(?:\n\n|$)", prompt, re.S)
    if m:
        out += palavras(m.group(1))
    return sorted(set(out))

def conferir(img, prompt_txt, idioma, proibidas):
    prompt = Path(prompt_txt).read_text(encoding="utf8")
    lido = ocr(img, idioma)
    vocab = sorted(set(palavras(lido)))
    texto_lido = " " + " ".join(palavras(lido)) + " "
    achadas_proibidas = [p for p in proibidas if f" {norm(p).strip()} " in texto_lido]
    # palavra proibida que também é correta no prompt (ex.: «lunas» não existe em PT) não conta; proibida citada no prompt é ignorada
    achadas_proibidas = [p for p in achadas_proibidas if norm(p).strip() not in norm(prompt)]
    crit = criticas(prompt)
    faltam = [c for c in crit if not achou(c, vocab)]
    pct = 100 - int(100 * len(faltam) / max(1, len(crit)))
    ok = not achadas_proibidas and pct >= 70
    return ok, achadas_proibidas, faltam, pct, len(crit)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("alvo"); ap.add_argument("prompt")
    ap.add_argument("--idioma", default="por"); ap.add_argument("--proibidas", default="")
    a = ap.parse_args()
    proib = PROIBIDAS_PADRAO + [x.strip() for x in a.proibidas.split(",") if x.strip()]
    alvo, pr = Path(a.alvo), Path(a.prompt)
    pares = [(alvo, pr)] if alvo.is_file() else [(p, pr / (p.stem + ".txt")) for p in sorted(alvo.glob("*.png"))]
    ruim = 0
    for img, txt in pares:
        if not txt.exists():
            print(f"? {img.name}: sem prompt {txt.name}"); continue
        ok, pro, falt, pct, n = conferir(img, txt, a.idioma, proib)
        print(f"{'SEM ALARME' if ok else 'REPROVA   '} {img.name}  críticas lidas {pct}% de {n}"
              + (f"  PROIBIDAS: {', '.join(pro)}" if pro else "")
              + (f"  não lidas: {', '.join(falt[:12])}" if falt else ""))
        if ok:
            print("   ↳ OCR NÃO lê título e rótulos em letra ornamentada: conferir esses por RECORTE em tamanho real e passar à pessoa.")
        ruim += 0 if ok else 1
    sys.exit(1 if ruim else 0)

if __name__ == "__main__":
    main()
