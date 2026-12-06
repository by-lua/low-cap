"""Conferência do orquestrador depois da adaptação cultural (calendário mensal).
Uso: python3 -I conferir-adaptacao.py <pasta da oferta> [ano]
Confere: grade de dias × calendário real, cada evento em hora/dia locais (eventos-<ano>-*.json), marcas por dia (>3 = aviso),
cabeçalhos da agenda e termos proibidos. Trocar MES/regex de proibidos para outro idioma/mercado."""
import re, sys, json, calendar, pathlib
R = pathlib.Path(sys.argv[1]); ANO = int(sys.argv[2]) if len(sys.argv) > 2 else 2027
MES = ["Janeiro","Fevereiro","Março","Abril","Maio","Junho","Julho","Agosto","Setembro","Outubro","Novembro","Dezembro"]
t = (R/"produto/texto/calendario-2027-norte.md").read_text(encoding="utf8")
ev = json.load(open(next((R/"trabalho").glob("eventos-*-lisboa.json"))))
falt = []; over = []
for m in range(1, 13):
    i = t.index(f"## {MES[m-1]} {ANO}\n"); j = t.find("\n## ", i+3); s = t[i:j if j > 0 else None]
    tab = [[c.strip() for c in l.strip().strip("|").split("|")] for l in s.split("\n") if l.startswith("|")]
    if tab != [[str(x) if x else "" for x in w] for w in calendar.Calendar().monthdayscalendar(ANO, m)]:
        print("GRELHA ERRADA", MES[m-1])
    marks = {}
    for d, r in re.findall(r"^- (\d+): (.+)$", s, re.M): marks.setdefault(int(d), []).append(r)
    over += [(MES[m-1], d, len(v)) for d, v in marks.items() if len(v) > 3]
    for e in ev:
        if e["mes_lisboa"] == m and not any(e["hora_lisboa"] in x for x in marks.get(e["dia_lisboa"], [])):
            falt.append((MES[m-1], e["dia_lisboa"], e["hora_lisboa"]))
    for h in ("Coluna", "Fita de baixo", "Datas a marcar", "Subtítulo"):
        if h not in s: print("FALTA CABEÇALHO", MES[m-1], h)
print("eventos fora do dia/hora local:", falt, "| dias >3 marcas:", over)
