#!/usr/bin/env python3
"""Motion PRETO por especificação (linha branca fina, título pequeno no topo, legenda serifada palavra a palavra embaixo).
Cada criativo escolhe as cenas que acompanham a copy dele; NÃO reutilizar o mesmo motion em vários criativos.
Uso: motion-preto.py <spec.json> <saida.mp4>
spec.json = {"cenas":[{"tipo":"desordem|pagina|grade|lombadas|linha|checklist","titulo":"...","frase":"...","dur":4.5,"numero":"73","legenda_numero":"libros"}, ...]}
Tipos da dor (calendário): desordem_apps, semana_perdida, converge. Tipos com calendário/agenda: calendario_mes, calendario_12, agenda_conectada, agenda_campos. Tipos dos 4 Evangelhos: evang_marcadores, evang_rey, evang_siervo, evang_salvador, evang_dios, evang_convergen. Tipos com a nicho (preferir; ilustração tem de ter a ver com a copy): nicho_perdida, nicho_mapa, nicho_73, nicho_cerrada_sin_guia, nicho_linha, nicho_plan. Outros: desordem (páginas soltas), pagina (uma página do material desenhada em linha), grade (contador + grade de quadradinhos),
lombadas (prateleira de livros + «?»), linha (linha do tempo que se conecta), checklist (lista com marcas que aparecem). Caminhos por argumento."""
import sys, os, math, json, subprocess, tempfile, glob
from PIL import Image, ImageDraw, ImageFont
spec = json.load(open(sys.argv[1], encoding="utf8")); saida = sys.argv[2]
W, H, FPS = 1080, 1920, 24
def f(pad, n):
    c = [x for p in pad for x in glob.glob(p, recursive=True)]; return ImageFont.truetype(c[0], n)
SER = ["/usr/share/fonts/**/LiberationSerif-Regular.ttf", "/usr/share/fonts/**/DejaVuSerif.ttf"]
SANS = ["/usr/share/fonts/**/LiberationSans-Bold.ttf", "/usr/share/fonts/**/DejaVuSans-Bold.ttf"]
fs, ft, fb, fsm = f(SER, 64), f(SANS, 40), f(SANS, 200), f(SER, 34)
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
BR = lambda a=255: (255, 255, 255, int(a))
def card(d, x, y, w, h, a=255, play=True):
    d.rounded_rectangle([x, y, x + w, y + h], 8, outline=BR(a), width=2)
    if play:
        cx, cy = x + w / 2, y + h / 2; d.polygon([(cx - 9, cy - 12), (cx - 9, cy + 12), (cx + 13, cy)], outline=BR(a))
def desordem(t, d, c):
    for k in range(7):
        p = ease((t - 0.15 * k) / 0.6); x = 140 + k * 110; y = 700 + (k % 3 - 1) * 120 + (1 - p) * -300
        card(d, x, y, 100, 140, 255 * p, False)
        for l in range(5): d.line([x + 14, y + 30 + l * 18, x + 86, y + 30 + l * 18], fill=BR(200 * p), width=2)
    d.text((W / 2, 1180), c.get("legenda_numero", "sin orden"), font=fsm, fill=BR(255 * ease(t - 1)), anchor="mm")
def pagina(t, d, c):  # uma página do material desenhada em linha, entrando
    p = ease(t / 0.9); x0, y0, w, h = 140, 560 + (1 - p) * 120, 800, 560; a = 255 * p
    d.rounded_rectangle([x0, y0, x0 + w, y0 + h], 14, outline=BR(a), width=3)
    for i in range(7):  # linha do tempo (7 cartões)
        q = ease((t - 0.4 - i * 0.12) / 0.4); cx = x0 + 30 + i * 108
        d.rounded_rectangle([cx, y0 + 30, cx + 92, y0 + 130], 8, outline=BR(255 * q), width=2)
    for r in range(4):  # blocos de texto
        q = ease((t - 1.2 - r * 0.15) / 0.4); yy = y0 + 170 + r * 90
        d.rounded_rectangle([x0 + 30, yy, x0 + 360, yy + 70], 8, outline=BR(255 * q), width=2)
        for l in range(2): d.line([x0 + 48, yy + 24 + l * 22, x0 + 340, yy + 24 + l * 22], fill=BR(180 * q), width=2)
    q = ease((t - 1.6) / 0.5); d.ellipse([x0 + 520, y0 + 190, x0 + 740, y0 + 410], outline=BR(255 * q), width=3)
    d.text((x0 + 630, y0 + 300), c.get("legenda_numero", ""), font=fsm, fill=BR(255 * q), anchor="mm")
def grade(t, d, c):
    d.text((W / 2, 700), str(int(int(c.get("numero", "73")) * ease(t / 1.2))), font=fb, fill=BR(), anchor="mm")
    d.text((W / 2, 860), c.get("legenda_numero", ""), font=fsm, fill=BR(200), anchor="mm")
    for n in range(73):
        r, cc = divmod(n, 13); p = ease((t - 0.8 - n * 0.02) / 0.3); x, y = 165 + cc * 60, 960 + r * 60
        d.rectangle([x, y, x + 44, y + 44], outline=BR(), width=2)
        if p > 0 and n % 9 == 0: d.rectangle([x + 4, y + 4, x + 40, y + 40], fill=BR(255 * p))
def lombadas(t, d, c):  # prateleira de livros sem guia + «?»
    for r in range(3):
        y = 640 + r * 250; d.line([120, y + 190, 960, y + 190], fill=BR(), width=2)
        for k in range(14):
            n = r * 14 + k; p = ease((t - 0.05 * n) / 0.4); hh = 110 + (n * 37) % 70; x = 130 + k * 59
            d.rectangle([x, y + 190 - hh * p, x + 44, y + 190], outline=BR(255 * p), width=2)
            d.line([x + 10, y + 190 - hh * p + 14, x + 34, y + 190 - hh * p + 14], fill=BR(160 * p), width=2)
    q = ease((t - 1.6) / 0.5) * (0.6 + 0.4 * math.sin(t * 6)); d.text((W / 2, 520), "?", font=fb, fill=BR(255 * q), anchor="mm")
def linha(t, d, c):  # linha do tempo que se conecta
    pts = [(120 + i * 168, 960 + (80 if i % 2 else -80)) for i in range(6)]
    prog = ease(t / 3.0) * (len(pts) - 1)
    for i in range(len(pts) - 1):
        seg = max(0, min(1, prog - i)); a, b = pts[i], pts[i + 1]
        d.line([a, (a[0] + (b[0] - a[0]) * seg, a[1] + (b[1] - a[1]) * seg)], fill=BR(), width=3)
    for i, (x, y) in enumerate(pts):
        q = ease(prog - i + 1); d.ellipse([x - 26, y - 26, x + 26, y + 26], outline=BR(255 * q), width=3)
        card(d, x - 38, y - 170 if i % 2 == 0 else y + 60, 76, 100, 255 * q, False)
        for l in range(3): d.line([x - 26, (y - 150 if i % 2 == 0 else y + 80) + l * 20, x + 26, (y - 150 if i % 2 == 0 else y + 80) + l * 20], fill=BR(170 * q), width=2)
def checklist(t, d, c):
    for r in range(9):
        q = ease((t - 0.12 * r) / 0.4); y = 600 + r * 105; d.rounded_rectangle([200, y, 280, y + 70], 10, outline=BR(255 * q), width=3)
        d.line([310, y + 35, 840, y + 35], fill=BR(150 * q), width=3)
        k = ease((t - 0.9 - r * 0.28) / 0.3)
        if k > 0: d.line([212, y + 36, 236, y + 58, 270, y + 14], fill=BR(255 * k), width=6)
        if k > 0: d.line([310, y + 35, 310 + 530 * k, y + 35], fill=BR(255), width=4)

# ---- cenas com a nicho desenhada em linha (Lua, 08/12/2026: ilustração tem de ter a ver com a copy) ----
def nicho_aberta(d, t, cx=540, cy=900, w=860, h=600, a=255, jit=0.0, linhas=1.0):
    """nicho aberta: duas páginas, lombada, fita; linhas de texto aparecem. jit>0 embaralha as linhas (perdido)."""
    import random
    L, Rr = cx - w / 2, cx + w / 2; top, bot = cy - h / 2, cy + h / 2
    d.polygon([(L, top + 20), (cx, top), (cx, bot), (L, bot + 20)], outline=BR(a)); d.polygon([(cx, top), (Rr, top + 20), (Rr, bot + 20), (cx, bot)], outline=BR(a))
    d.line([(cx, top), (cx, bot)], fill=BR(a), width=4); d.line([(cx + 40, bot), (cx + 40, bot + 70)], fill=BR(a * 0.8), width=6)  # fita
    rnd = random.Random(7)
    for lado, (x0, <projeto-isolado>) in enumerate(((L + 50, cx - 40), (cx + 40, Rr - 50))):
        for i in range(11):
            q = ease((t - 0.1 * i - lado * 0.3) / 0.5) * linhas
            if q <= 0: continue
            dx = rnd.uniform(-1, 1) * 70 * jit * math.sin(t * 3 + i); dy = rnd.uniform(-1, 1) * 22 * jit * math.cos(t * 3 + i * 2)
            y = top + 70 + i * 40 + dy; xe = <projeto-isolado> - (i % 4) * 30
            d.line([x0 + dx, y, xe + dx, y], fill=BR(200 * q), width=3)
def nicho_perdida(t, d, c):
    nicho_aberta(d, t, jit=ease((t - 0.8) / 1.0))
    for k, (x, y, s) in enumerate(((300, 480, 120), (760, 440, 150), (540, 380, 100), (180, 700, 90), (900, 720, 100))):
        q = ease((t - 0.6 - k * 0.25) / 0.4) * (0.65 + 0.35 * math.sin(t * 4 + k)); d.text((x, y + 8 * math.sin(t * 3 + k)), "?", font=f(SANS, s), fill=BR(255 * q), anchor="mm")
def nicho_mapa(t, d, c):
    """nicho aberta e, sobre as páginas, um trajeto com pins que se conecta (o mapa nasce da nicho)."""
    nicho_aberta(d, t, linhas=1 - 0.6 * ease((t - 1.0) / 0.8))
    pts = [(250, 800), (380, 940), (500, 840), (640, 980), (760, 860), (860, 960)]; prog = ease((t - 1.0) / 2.2) * (len(pts) - 1)
    for i in range(len(pts) - 1):
        s = max(0, min(1, prog - i)); a, b = pts[i], pts[i + 1]
        for k in range(10):  # tracejado
            u0, u1 = k / 10, (k + 0.55) / 10
            if u0 <= s: d.line([a[0] + (b[0] - a[0]) * u0, a[1] + (b[1] - a[1]) * u0, a[0] + (b[0] - a[0]) * min(u1, s), a[1] + (b[1] - a[1]) * min(u1, s)], fill=BR(), width=4)
    for i, (x, y) in enumerate(pts):
        q = ease(prog - i + 1)
        if q > 0: d.ellipse([x - 16, y - 16, x + 16, y + 16], outline=BR(255 * q), width=4); d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=BR(255 * q))
def nicho_73(t, d, c):
    """Antiguo (46) + Nuevo Testamento (27) = 73 livros; lombadas sobem sobre a nicho aberta."""
    nicho_aberta(d, t, cy=1230, w=760, h=420, linhas=0.6)
    n1 = int(46 * ease(t / 1.6)); n2 = int(27 * ease((t - 1.3) / 1.2))
    for i in range(46):
        r, k = divmod(i, 12); x = 90 + k * 40; y = 500 + r * 75
        d.rectangle([x, y, x + 28, y + 60], outline=BR(255 if i < n1 else 0), width=2)
    for i in range(27):
        r, k = divmod(i, 7); x = 660 + k * 40; y = 500 + r * 75
        d.rectangle([x, y, x + 28, y + 60], outline=BR(255 if i < n2 else 0), width=2)
    d.text((300, 450), "Antiguo Testamento  %d" % n1, font=fsm, fill=BR(), anchor="mm"); d.text((800, 450), "Nuevo Testamento  %d" % n2, font=fsm, fill=BR(255 * ease((t - 1.3) / 0.4)), anchor="mm")
    d.text((W / 2, 340), str(n1 + n2), font=f(SANS, 130), fill=BR(), anchor="mm")
def nicho_cerrada_sin_guia(t, d, c):
    """nicho fechada grossa no centro e setas tracejadas apontando para todo lado (sin guía)."""
    p = ease(t / 0.8); x0, y0, w, h = 340, 760 + (1 - p) * 80, 400, 540
    d.rounded_rectangle([x0, y0, x0 + w, y0 + h], 14, outline=BR(255 * p), width=4); d.line([x0 + 40, y0, x0 + 40, y0 + h], fill=BR(255 * p), width=3)
    d.line([x0 + 220, y0 + 130, x0 + 220, y0 + 260], fill=BR(255 * p), width=6); d.line([x0 + 170, y0 + 175, x0 + 270, y0 + 175], fill=BR(255 * p), width=6)
    for k, (dx, dy) in enumerate(((-330, -120), (330, -160), (-300, 260), (330, 300), (0, -330))):
        q = ease((t - 0.8 - k * 0.3) / 0.5); cx, cy = x0 + w / 2, y0 + h / 2
        ex, ey = cx + dx * q, cy + dy * q
        for s in range(8):
            u0, u1 = s / 8, (s + 0.5) / 8; d.line([cx + (ex - cx) * u0, cy + (ey - cy) * u0, cx + (ex - cx) * u1, cy + (ey - cy) * u1], fill=BR(180 * q), width=3)
        d.text((ex, ey), "?", font=f(SANS, 80), fill=BR(255 * q), anchor="mm")
def nicho_linha(t, d, c):
    """nicho aberta com a linha do tempo atravessando as duas páginas, nó a nó."""
    nicho_aberta(d, t, linhas=0.5)
    pts = [(210 + i * 130, 900 + (-70 if i % 2 else 70)) for i in range(6)]; prog = ease((t - 0.6) / 2.6) * (len(pts) - 1)
    for i in range(len(pts) - 1):
        s = max(0, min(1, prog - i)); a, b = pts[i], pts[i + 1]; d.line([a, (a[0] + (b[0] - a[0]) * s, a[1] + (b[1] - a[1]) * s)], fill=BR(), width=5)
    for i, (x, y) in enumerate(pts):
        q = ease(prog - i + 1)
        if q > 0: d.ellipse([x - 24, y - 24, x + 24, y + 24], outline=BR(255 * q), width=4); d.text((x, y + (-62 if i % 2 else 62)), str(i + 1), font=fsm, fill=BR(255 * q), anchor="mm")
def nicho_plan(t, d, c):
    """nicho aberta: página esquerda com texto, página direita com 12 meses e marcas de leitura aparecendo."""
    nicho_aberta(d, t, linhas=0.5)
    for m in range(12):
        r, k = divmod(m, 4); x = 600 + k * 62; y = 790 + r * 110; q = ease((t - 0.4 - m * 0.12) / 0.3)
        d.rectangle([x, y, x + 46, y + 46], outline=BR(255 * q), width=3)
        k2 = ease((t - 1.2 - m * 0.22) / 0.25)
        if k2 > 0: d.line([x + 8, y + 24, x + 20, y + 38, x + 40, y + 8], fill=BR(255 * k2), width=5)
    d.text((570, 740), "12 meses", font=fsm, fill=BR(255 * ease(t / 0.5)), anchor="mm")
# ---- cenas dos 4 EVANGELHOS em linha (Lua, 09/12/2026: uma cena por ideia da fala; objeto-símbolo = nicho; sem texto de oferta aqui) ----
def _cruz(d, x, y, s, a=255, wd=3):
    d.line([x, y - s, x, y + s], fill=BR(a), width=wd); d.line([x - s * 0.6, y - s * 0.35, x + s * 0.6, y - s * 0.35], fill=BR(a), width=wd)
def _coroa(d, cx, cy, w, a=255):
    h = w * 0.55; L, Rr = cx - w / 2, cx + w / 2
    d.polygon([(L, cy + h / 2), (L, cy - h / 2), (cx - w / 4, cy), (cx, cy - h / 2 - h * 0.25), (cx + w / 4, cy), (Rr, cy - h / 2), (Rr, cy + h / 2)], outline=BR(a))
    d.line([L, cy + h / 2, Rr, cy + h / 2], fill=BR(a), width=4)
    for (x, y) in ((L, cy - h / 2), (cx, cy - h / 2 - h * 0.25), (Rr, cy - h / 2)): d.ellipse([x - 9, y - 9, x + 9, y + 9], outline=BR(a), width=3)
def evang_marcadores(t, d, c):
    """nicho FECHADA e 4 fitas (marcadores) que descem uma a uma: quatro evangelhos dentro de um só livro."""
    cx, cy, w, h = 540, 880, 520, 720; q = ease(t / 0.7)
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], 10, outline=BR(255 * q), width=4)
    d.line([cx - w / 2 + 60, cy - h / 2, cx - w / 2 + 60, cy + h / 2], fill=BR(255 * q), width=3); _cruz(d, cx + 30, cy - 120, 110, 255 * q, 5)
    for k in range(4):
        p = ease((t - 0.9 - k * 0.45) / 0.5)
        if p <= 0: continue
        x = cx - 150 + k * 100; y0 = cy + h / 2; y1 = y0 + 40 + 190 * p
        d.polygon([(x - 28, y0), (x + 28, y0), (x + 28, y1), (x, y1 - 24), (x - 28, y1)], outline=BR(255 * p)); d.text((x, y0 + 70), str(k + 1), font=ft, fill=BR(255 * p), anchor="mm")
def evang_rey(t, d, c):
    """Genealogia nasce em linha sobre a nicho aberta e uma coroa acende no topo (o Rei, a linhagem profetizada)."""
    nicho_aberta(d, t, cy=1150, w=760, h=520, linhas=0.5)
    nodes = [(540, 560), (330, 700), (540, 700), (750, 700), (210, 840), (450, 840), (630, 840), (870, 840)]
    for i, (a, b) in enumerate([(0, 1), (0, 2), (0, 3), (1, 4), (1, 5), (3, 6), (3, 7)]):
        s = ease((t - 0.5 - i * 0.22) / 0.4)
        if s > 0: x0, y0 = nodes[a]; <projeto-isolado>, y1 = nodes[b]; d.line([x0, y0, x0 + (<projeto-isolado> - x0) * s, y0 + (y1 - y0) * s], fill=BR(), width=3)
    for i, (x, y) in enumerate(nodes):
        q = ease((t - 0.3 - i * 0.2) / 0.3)
        if q > 0: d.ellipse([x - 14, y - 14, x + 14, y + 14], outline=BR(255 * q), width=3)
    _coroa(d, 540, 430, 200, 255 * ease((t - 2.2) / 0.6))
def evang_siervo(t, d, c):
    """Número grande de capítulos (o mais curto) e setas rápidas correndo: urgência, ação."""
    nicho_aberta(d, t, cy=1230, w=760, h=460, linhas=0.6)
    d.text((540, 620), str(int(int(c.get("numero", "16")) * ease(t / 1.0))), font=fb, fill=BR(), anchor="mm")
    d.text((540, 790), c.get("legenda_numero", ""), font=fsm, fill=BR(200 * ease((t - 0.8) / 0.4)), anchor="mm")
    for k in range(3):
        off = (t * 380 + k * 120) % 360; x = 330 + off; a = 255 * (1 - abs(off - 180) / 180)
        d.line([x, 900, x + 50, 940, x, 980], fill=BR(a), width=6)
def evang_salvador(t, d, c):
    """Coração em linha acolhido por uma concha de mãos (misericórdia, o Salvador de todos) + número de capítulos."""
    nicho_aberta(d, t, cy=1250, w=760, h=460, linhas=0.6)
    hx, hy = 380, 640; pts = []
    for k in range(101):
        u = k / 100 * 2 * math.pi; x = 16 * math.sin(u) ** 3; y = 13 * math.cos(u) - 5 * math.cos(2 * u) - 2 * math.cos(3 * u) - math.cos(4 * u); pts.append((hx + x * 11, hy - y * 11))
    n = int(len(pts) * ease((t - 0.4) / 0.8))
    if n > 1: d.line(pts[:n], fill=BR(), width=4)
    s = ease((t - 1.2) / 0.8); d.arc([hx - 190, 700, hx + 190, 960], 15, 165, fill=BR(255 * s), width=4)
    d.arc([hx - 190, 740, hx - 90, 900], 90, 200, fill=BR(255 * s), width=3); d.arc([hx + 90, 740, hx + 190, 900], 340, 90, fill=BR(255 * s), width=3)
    d.text((810, 660), str(int(int(c.get("numero", "24")) * ease(t / 1.0))), font=fb, fill=BR(), anchor="mm")
    d.text((810, 800), c.get("legenda_numero", ""), font=fsm, fill=BR(200 * ease((t - 0.8) / 0.4)), anchor="mm")
def evang_dios(t, d, c):
    """Raios saem de um círculo no alto (revelação) e 7 pontos acendem em fila (os sete sinais)."""
    nicho_aberta(d, t, cy=1250, w=760, h=460, linhas=0.6)
    cx, cy = 540, 760
    for k in range(24):
        ang = math.pi + math.pi * k / 23; q = ease((t - 0.3 - k * 0.04) / 0.4)
        if q > 0: d.line([cx + 100 * math.cos(ang), cy + 100 * math.sin(ang), cx + (100 + 230 * q) * math.cos(ang), cy + (100 + 230 * q) * math.sin(ang)], fill=BR(255 * q), width=3)
    d.ellipse([cx - 70, cy - 70, cx + 70, cy + 70], outline=BR(), width=4)
    for k in range(7):
        x = 300 + k * 80; q = ease((t - 2.0 - k * 0.3) / 0.3)
        d.ellipse([x - 12, 980 - 12, x + 12, 980 + 12], outline=BR(150), width=2)
        if q > 0: d.ellipse([x - 12, 980 - 12, x + 12, 980 + 12], fill=BR(255 * q))
def evang_convergen(t, d, c):
    """Quatro linhas vindas dos cantos convergem num só ponto (uma só pessoa) sobre a nicho."""
    nicho_aberta(d, t, cy=1300, w=760, h=440, linhas=0.5)
    px, py = 540, 800
    for i, (x, y) in enumerate([(150, 480), (930, 480), (150, 1060), (930, 1060)]):
        s = ease((t - 0.4 - i * 0.4) / 0.9); d.line([x, y, x + (px - x) * s, y + (py - y) * s], fill=BR(), width=4)
        d.ellipse([x - 12, y - 12, x + 12, y + 12], outline=BR(255 * ease((t - 0.2 - i * 0.4) / 0.3)), width=3)
    q = ease((t - 2.4) / 0.6); d.ellipse([px - 46, py - 46, px + 46, py + 46], outline=BR(255 * q), width=4); _cruz(d, px, py + 8, 26, 255 * q, 4)

# ---- cenas de CALENDÁRIO/AGENDA em linha (Lua, 08/12/2026: objeto-símbolo do calendário; sem texto de oferta) ----
def _grade_mes(d, t, x0, y0, cw, ch, cols=7, rows=5, t0=0.0, luas=(), a=255):
    for n in range(cols * rows):
        r, c_ = divmod(n, cols); q = ease((t - t0 - n * 0.025) / 0.3)
        if q <= 0: continue
        x, y = x0 + c_ * cw, y0 + r * ch
        d.rectangle([x, y, x + cw - 6, y + ch - 6], outline=BR(a * q), width=2)
        if n in luas:
            cx, cy = x + (cw - 6) / 2, y + (ch - 6) / 2; rr = min(cw, ch) * 0.28
            d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], outline=BR(a * q), width=2)
            if luas.index(n) % 2 == 0: d.pieslice([cx - rr, cy - rr, cx + rr, cy + rr], 90, 270, fill=BR(a * q))
def calendario_mes(t, d, c):
    q = ease(t / 0.7); d.rounded_rectangle([160, 560, 920, 1400], 14, outline=BR(255 * q), width=3)
    d.text((540, 640), c.get("legenda_numero", ""), font=ft, fill=BR(255 * q), anchor="mm")
    _grade_mes(d, t, 200, 720, 100, 118, t0=0.5, luas=(3, 9, 16, 22, 29))
    r = ease((t - 2.0) / 0.5); d.ellipse([650, 1130, 770, 1250], outline=BR(255 * r), width=4)
def calendario_12(t, d, c):
    for m in range(12):
        r, k = divmod(m, 3); q = ease((t - 0.25 * m) / 0.5); x0, y0 = 120 + k * 300, 470 + r * 250
        d.rounded_rectangle([x0, y0, x0 + 270, y0 + 232], 10, outline=BR(255 * q), width=2)
        _grade_mes(d, t, x0 + 14, y0 + 62, 34, 30, t0=0.25 * m + 0.2, luas=((m * 5) % 28, (m * 7 + 9) % 28), a=190)
        cx, cy = x0 + 135, y0 + 34
        if m % 4 == 0: d.ellipse([cx - 16, cy - 16, cx + 16, cy + 16], outline=BR(255 * q), width=3)
        elif m % 4 == 1: d.polygon([(cx, cy - 18), (cx - 16, cy + 12), (cx + 16, cy + 12)], outline=BR(255 * q))
        elif m % 4 == 2: d.line([cx - 18, cy, cx + 18, cy], fill=BR(255 * q), width=3); d.line([cx, cy - 18, cx, cy + 18], fill=BR(255 * q), width=3)
        else: d.arc([cx - 18, cy - 18, cx + 18, cy + 18], 40, 320, fill=BR(255 * q), width=3)
    d.text((W / 2, 1530), c.get("legenda_numero", ""), font=fsm, fill=BR(255 * ease((t - 3.2) / 0.5)), anchor="mm")
def _agenda_pagina(d, t, x0, y0, w, h, t0=0.0, campos=3, a=255):
    d.rounded_rectangle([x0, y0, x0 + w, y0 + h], 12, outline=BR(a * ease((t - t0) / 0.5)), width=3)
    for i in range(campos):
        q = ease((t - t0 - 0.4 - i * 0.3) / 0.4); yy = y0 + 40 + i * (h - 80) / campos
        d.rounded_rectangle([x0 + 24, yy, x0 + w - 24, yy + (h - 110) / campos], 8, outline=BR(a * q), width=2)
        for l in range(3): d.line([x0 + 44, yy + 30 + l * 28, x0 + w - 60 - (l % 2) * 70, yy + 30 + l * 28], fill=BR(150 * q), width=2)
        d.rectangle([x0 + w - 70, yy + 14, x0 + w - 44, yy + 40], outline=BR(a * q), width=2)
def agenda_conectada(t, d, c):
    d.rounded_rectangle([90, 600, 500, 1240], 12, outline=BR(255 * ease(t / 0.5)), width=3)
    _grade_mes(d, t, 112, 700, 56, 66, t0=0.3, luas=(4, 11, 18, 24))
    _agenda_pagina(d, t, 580, 600, 410, 640, t0=0.8)
    for k in range(12): d.ellipse([524, 640 + k * 48, 548, 664 + k * 48], outline=BR(255 * ease((t - 0.2 - k * 0.05) / 0.3)), width=2)  # espiral
    p = ease((t - 2.0) / 1.2)
    if p > 0:
        <projeto-isolado>, y1, x2, y2 = 440, 1090, 640, 770; xm = <projeto-isolado> + (x2 - <projeto-isolado>) * p; ym = y1 + (y2 - y1) * p
        d.line([<projeto-isolado>, y1, xm, ym], fill=BR(255), width=5); d.ellipse([xm - 10, ym - 10, xm + 10, ym + 10], fill=BR(255))
    d.text((W / 2, 1400), c.get("legenda_numero", ""), font=fsm, fill=BR(255 * ease((t - 2.8) / 0.5)), anchor="mm")
def agenda_campos(t, d, c):
    _agenda_pagina(d, t, 200, 560, 680, 860, t0=0.0, campos=3)
    for i in range(3):
        q = ease((t - 1.6 - i * 0.5) / 0.4)
        if q > 0:
            yy = 560 + 40 + i * (860 - 80) / 3 + 40; d.line([228, yy + 40, 250, yy + 66, 290, yy + 20], fill=BR(255 * q), width=6)
    d.text((W / 2, 1500), c.get("legenda_numero", ""), font=fsm, fill=BR(255 * ease((t - 2.6) / 0.5)), anchor="mm")

# ---- cenas da DOR da compradora de calendário/agenda (Lua, 08/12/2026: o motion mostra a dor, depois o material é a solução) ----
def desordem_apps(t, d, c):  # celular com apps + caderno + arquivos soltos = tudo espalhado
    q = ease(t / 0.6); d.rounded_rectangle([110, 600, 400, 1120], 30, outline=BR(255 * q), width=3)
    for i in range(3):
        a = ease((t - 0.5 - i * 0.35) / 0.4); x, y = 150 + (i % 2) * 120, 660 + (i // 2) * 130 + (i % 2) * 40
        d.rounded_rectangle([x, y, x + 90, y + 90], 20, outline=BR(255 * a), width=3); d.line([x + 22, y + 45, x + 68, y + 45], fill=BR(200 * a), width=3)
    a = ease((t - 1.6) / 0.5); L, R = 470, 960
    d.polygon([(L, 640), (715, 620), (715, 960), (L, 980)], outline=BR(255 * a)); d.polygon([(715, 620), (R, 640), (R, 980), (715, 960)], outline=BR(255 * a))
    for i in range(5): d.line([L + 30, 690 + i * 48, 690, 680 + i * 48], fill=BR(150 * a), width=2); d.line([740, 680 + i * 48, R - 30, 690 + i * 48], fill=BR(150 * a), width=2)
    for k in range(9):
        a = ease((t - 2.2 - k * 0.15) / 0.4); x = 130 + (k % 5) * 190 + (k * 37) % 40; y = 1160 + (k // 5) * 150 + (k * 53) % 40
        d.polygon([(x, y), (x + 70, y), (x + 90, y + 20), (x + 90, y + 110), (x, y + 110)], outline=BR(220 * a)); d.line([x + 14, y + 50, x + 76, y + 50], fill=BR(150 * a), width=2)
    d.text((W / 2, 1540), c.get("legenda_numero", ""), font=fsm, fill=BR(255 * ease((t - 3.5) / 0.5)), anchor="mm")
def semana_perdida(t, d, c):  # semanas cheias, a lua passa sem marca, «?»
    for r in range(4):
        for k in range(7):
            n = r * 7 + k; q = ease((t - 0.04 * n) / 0.3)
            d.rectangle([150 + k * 110, 640 + r * 130, 150 + k * 110 + 96, 640 + r * 130 + 116], outline=BR(255 * q), width=2)
            if (n * 5) % 3 != 1:
                for l in range(3): d.line([160 + k * 110, 664 + r * 130 + l * 26, 150 + k * 110 + 84 - (l % 2) * 30, 664 + r * 130 + l * 26], fill=BR(140 * q), width=3)
    mx = 150 + ease((t - 1.4) / 2.4) * 780; a = ease((t - 1.2) / 0.4); d.ellipse([mx - 40, 540 - 40, mx + 40, 540 + 40], outline=BR(255 * a), width=4)
    q = ease((t - 2.8) / 0.5) * (0.6 + 0.4 * math.sin(t * 6)); d.text((W / 2, 1300), "?", font=fb, fill=BR(255 * q), anchor="mm")
    d.text((W / 2, 1500), c.get("legenda_numero", ""), font=fsm, fill=BR(255 * ease((t - 3.2) / 0.5)), anchor="mm")
def converge(t, d, c):  # tudo converge para um calendário + agenda
    p = ease(t / 1.4)
    for k in range(8):
        ang = k * math.pi / 4; x = 540 + math.cos(ang) * 420 * (1 - p); y = 960 + math.sin(ang) * 520 * (1 - p)
        if p < 1: d.rounded_rectangle([x - 40, y - 50, x + 40, y + 50], 10, outline=BR(255 * (1 - p)), width=2)
    d.rounded_rectangle([90, 640, 500, 1280], 12, outline=BR(255 * ease((t - 0.8) / 0.5)), width=3)
    _grade_mes(d, t, 112, 740, 56, 66, t0=1.2, luas=(4, 11, 18, 24))
    _agenda_pagina(d, t, 580, 640, 410, 640, t0=1.6)
    for k in range(12): d.ellipse([524, 680 + k * 48, 548, 704 + k * 48], outline=BR(255 * ease((t - 1.0 - k * 0.05) / 0.3)), width=2)
    d.text((W / 2, 1440), c.get("legenda_numero", ""), font=fsm, fill=BR(255 * ease((t - 3.0) / 0.5)), anchor="mm")

CEN = dict(desordem_apps=desordem_apps, semana_perdida=semana_perdida, converge=converge, calendario_mes=calendario_mes, calendario_12=calendario_12, agenda_conectada=agenda_conectada, agenda_campos=agenda_campos, nicho_perdida=nicho_perdida, nicho_mapa=nicho_mapa, nicho_73=nicho_73, nicho_cerrada_sin_guia=nicho_cerrada_sin_guia, nicho_linha=nicho_linha, nicho_plan=nicho_plan, desordem=desordem, pagina=pagina, grade=grade, lombadas=lombadas, linha=linha, checklist=checklist)
CEN.update(evang_marcadores=evang_marcadores, evang_rey=evang_rey, evang_siervo=evang_siervo, evang_salvador=evang_salvador, evang_dios=evang_dios, evang_convergen=evang_convergen)
tmp = tempfile.mkdtemp(dir=os.path.dirname(os.path.realpath(saida))); n = 0
for c in spec["cenas"]:
    pal = c["frase"].split(); dur = c["dur"]
    for fr in range(int(dur * FPS)):
        t = fr / FPS; im = Image.new("RGB", (W, H), (0, 0, 0)); ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        d.text((W / 2, 200), c["titulo"], font=ft, fill=BR(), anchor="mm")
        CEN[c["tipo"]](t, d, c)
        k = min(len(pal), int(t / max(0.1, dur - 0.5) * len(pal)) + 1)
        d.text((W / 2, 1640), pal[k - 1], font=fs, fill=BR(), anchor="mm")
        im.paste(ov, (0, 0), ov); im.save("%s/f%05d.png" % (tmp, n)); n += 1
subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", str(FPS), "-i", tmp + "/f%05d.png", "-vf", "fps=30", "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", saida], check=True)
for x in glob.glob(tmp + "/*.png"): os.remove(x)
os.rmdir(tmp); print(n, "frames ->", saida)
