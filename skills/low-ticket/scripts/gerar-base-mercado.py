"""Gera as duas bases de dados que os trabalhadores usam para adaptar o calendário/agenda a Portugal.
Uso: python3 -I gerar-base-portugal.py <pasta oferta-exemplo-e-pt>
Saída em <pasta>/trabalho/: eventos-2027-lisboa.json (UTC → hora de Lisboa) e datas-portugal-2027.json (feriados e tradições, calculados)."""
import sys, re, json, pathlib, datetime as dt
from zoneinfo import ZoneInfo

R = pathlib.Path(sys.argv[1])
TX = R / "produto/texto"
LIS = ZoneInfo("Europe/Lisbon")
UTC = ZoneInfo("UTC")
MESES = ["Janeiro", "Fevereiro", "Março", "Abril", "Maio", "Junho", "Julho", "Agosto", "Setembro", "Outubro", "Novembro", "Dezembro"]
MES_ABR = ["jan", "fev", "mar", "abr", "mai", "jun", "jul", "ago", "set", "out", "nov", "dez"]
DIAS_SEM = ["segunda-feira", "terça-feira", "quarta-feira", "quinta-feira", "sexta-feira", "sábado", "domingo"]

cal = (TX / "calendario-2027-norte.md").read_text(encoding="utf8")
eventos = []
for m in range(1, 13):
    i = cal.index(f"## {MESES[m-1]} 2027\n")
    j = cal.find("\n## ", i + 3)
    s = cal[i: j if j > 0 else None]
    for d, resto in re.findall(r"^- (\d+): (.+)$", s, re.M):
        h = re.search(r"(\d\d):(\d\d) UTC", resto)
        if not h:
            continue
        u = dt.datetime(2027, m, int(d), int(h.group(1)), int(h.group(2)), tzinfo=UTC)
        l = u.astimezone(LIS)
        eventos.append({
            "texto_origem": resto,
            "utc": u.strftime("%Y-%m-%d %H:%M"),
            "lisboa": l.strftime("%Y-%m-%d %H:%M"),
            "offset_lisboa_h": int(l.utcoffset().total_seconds() // 3600),
            "dia_muda": l.date() != u.date(),
            "mes_lisboa": l.month, "dia_lisboa": l.day, "hora_lisboa": l.strftime("%H:%M"),
        })
(R / "trabalho/eventos-2027-lisboa.json").write_text(json.dumps(eventos, ensure_ascii=False, indent=1), encoding="utf8")


def pascoa(ano):
    a = ano % 19; b, c = divmod(ano, 100); d, e = divmod(b, 4); f = (b + 8) // 25; g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30; i, k = divmod(c, 4); l = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l) // 451; mes = (h + l - 7 * m + 114) // 31; dia = (h + l - 7 * m + 114) % 31 + 1
    return dt.date(ano, mes, dia)


P = pascoa(2027)
D = dt.timedelta
datas = [
    ("Ano Novo (feriado nacional)", dt.date(2027, 1, 1)),
    ("Dia de Reis (Bolo-Rei, cantar os Reis)", dt.date(2027, 1, 6)),
    ("Dia das Candeias / Nossa Senhora das Candeias (tradição de 2 de fevereiro)", dt.date(2027, 2, 2)),
    ("Carnaval (terça-feira; tolerância de ponto, não é feriado nacional)", P - D(days=47)),
    ("Quarta-feira de Cinzas", P - D(days=46)),
    ("Sexta-feira Santa (feriado nacional)", P - D(days=2)),
    ("Domingo de Páscoa (feriado nacional)", P),
    ("Dia da Liberdade, 25 de Abril (feriado nacional)", dt.date(2027, 4, 25)),
    ("Dia do Trabalhador, 1 de Maio (feriado nacional; tradição dos Maios)", dt.date(2027, 5, 1)),
    ("Corpo de Deus (feriado nacional)", P + D(days=60)),
    ("Dia de Portugal, de Camões e das Comunidades, 10 de Junho (feriado nacional)", dt.date(2027, 6, 10)),
    ("Santo António, 13 de Junho (feriado municipal de Lisboa; Santos Populares)", dt.date(2027, 6, 13)),
    ("São João, 24 de Junho (feriado municipal do Porto e de Braga; Santos Populares)", dt.date(2027, 6, 24)),
    ("São Pedro, 29 de Junho (Santos Populares)", dt.date(2027, 6, 29)),
    ("Assunção de Nossa Senhora, 15 de Agosto (feriado nacional)", dt.date(2027, 8, 15)),
    ("Implantação da República, 5 de Outubro (feriado nacional)", dt.date(2027, 10, 5)),
    ("Dia de Todos os Santos, 1 de Novembro (feriado nacional; tradição do Pão-por-Deus)", dt.date(2027, 11, 1)),
    ("Dia de Finados, 2 de Novembro (tradição de visitar os cemitérios)", dt.date(2027, 11, 2)),
    ("São Martinho, 11 de Novembro (magusto, castanhas e vinho novo)", dt.date(2027, 11, 11)),
    ("Restauração da Independência, 1 de Dezembro (feriado nacional)", dt.date(2027, 12, 1)),
    ("Imaculada Conceição, 8 de Dezembro (feriado nacional)", dt.date(2027, 12, 8)),
    ("Consoada (noite de 24 de dezembro)", dt.date(2027, 12, 24)),
    ("Natal, 25 de Dezembro (feriado nacional)", dt.date(2027, 12, 25)),
    ("Passagem de ano (noite de 31 de dezembro)", dt.date(2027, 12, 31)),
]
saida = [{"nome": n, "data": d.isoformat(), "dia_semana": DIAS_SEM[d.weekday()], "dia": d.day, "mes": d.month} for n, d in datas]
(R / "trabalho/datas-portugal-2027.json").write_text(json.dumps(saida, ensure_ascii=False, indent=1), encoding="utf8")
print("eventos", len(eventos), "mudam de dia:", sum(e["dia_muda"] for e in eventos), "· Páscoa 2027:", P)
for x in saida:
    print(x["data"], x["dia_semana"], "|", x["nome"])
