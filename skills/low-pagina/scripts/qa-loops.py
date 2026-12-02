#!/usr/bin/env python3
"""qa-loops.py — portão de QA de vídeo/loop + carregamento progressivo (LOW-TICKET).

Uso:
    uv run --with playwright python qa-loops.py <url> [--json]

Checa, na página servida (local ou pública):
  · rolagem livre desde o 1º segundo (não existe mais trava de 5 s);
  · script de carregamento progressivo presente (window.__prog);
  · antes do gatilho (restTs), nenhuma mídia abaixo da dobra começou a baixar;
  · gatilho do resto dispara: herói pronto OU rolagem/gesto antes dele;
  · saveData/2G: o resto não começa sozinho (só no gesto);
  · prefers-reduced-motion: fica no pôster;
  · hero toca (quando há vídeo; pôster estático também conta);
  · loops abaixo da dobra só baixam/tocam ao entrar na tela e pausam ao sair;
  · muted/loop/playsinline/poster WebP/width/height/duração-peso (peso via Range).
Sai com código 1 se qualquer item reprovar. Nenhum dado de marca/domínio no script: a URL é argumento.
"""
import json
import os
import re
import sys

from playwright.sync_api import sync_playwright

PH = "data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7"


def launch(p):
    tries = []
    if os.environ.get("QA_CHROME"):
        tries.append({"executable_path": os.environ["QA_CHROME"]})
    tries += [{}, {"channel": "chromium"}, {"channel": "chrome"}]
    last = None
    for kw in tries:
        try:
            return p.chromium.launch(**kw, args=["--autoplay-policy=no-user-gesture-required"])
        except Exception as e:
            last = e
    raise last


URL = sys.argv[1] if len(sys.argv) > 1 else ""
AS_JSON = "--json" in sys.argv
if not URL:
    print("uso: uv run --with playwright python qa-loops.py <url> [--json]", file=sys.stderr)
    sys.exit(2)

RESULTS = []


def rec(name, ok, detail=""):
    RESULTS.append({"test": name, "ok": bool(ok), "detail": detail})
    if not AS_JSON:
        print(("PASS " if ok else "FAIL ") + name + ((" :: " + str(detail)) if detail else ""))


def wheel_scroll(pg, dy=1400):
    before = pg.evaluate("window.scrollY")
    pg.mouse.move(720, 500)
    pg.mouse.wheel(0, dy)
    pg.wait_for_timeout(450)
    return pg.evaluate("window.scrollY"), before


MEDIA_JS = """() => {
  const abs = u => { try { return new URL(u, location.href).href; } catch (e) { return null; } };
  const below = el => el.getBoundingClientRect().top > innerHeight * 0.95;
  const urls = [];
  const add = u => { const a = u && abs(u); if (a && !/^data:/.test(a)) urls.push(a); };
  document.querySelectorAll('img').forEach(img => {
    if (below(img)) { add(img.currentSrc); add(img.getAttribute('src')); add(img.__progSrc); }
  });
  document.querySelectorAll('video').forEach(v => {
    if (below(v)) { add(v.getAttribute('src')); add(v.getAttribute('data-src')); add(v.getAttribute('poster')); add(v.getAttribute('data-poster')); }
  });
  document.querySelectorAll('source').forEach(s => add(s.getAttribute('src')));
  const lazyImgs = [...document.images].filter(i => below(i) && i.loading === 'lazy');
  return {
    gatedNow: [...document.images].filter(i => (i.getAttribute('src') || '') === %s).length,
    urls: [...new Set(urls)],
    lazyBelow: lazyImgs.length,
    lazyLoaded: lazyImgs.filter(i => i.naturalWidth > 1).length,
    lazyAll: [...document.images].filter(i => i.loading === 'lazy' && i.naturalWidth > 1).length,
    tall: document.documentElement.scrollHeight > innerHeight * 1.6,
  };
}""" % json.dumps(PH)

PROG_JS = """() => ({
  prog: window.__prog || null,
  locked: document.documentElement.className,
  scrollY: Math.round(window.scrollY),
  resources: performance.getEntriesByType('resource').map(e => ({n: e.name, s: Math.round(e.startTime), e: Math.round(e.responseEnd)}))
})"""

VIDEOS_JS = """() => [...document.querySelectorAll('video')].map((v, i) => ({
  i, id: v.id || null, src: v.getAttribute('src'), dataSrc: v.getAttribute('data-src'),
  poster: v.getAttribute('poster'), dataPoster: v.getAttribute('data-poster'),
  muted: v.muted, loop: v.loop, playsinline: v.hasAttribute('playsinline'),
  dataLoop: v.hasAttribute('data-loop'),
  preload: v.getAttribute('preload'), w: v.getAttribute('width'), h: v.getAttribute('height'),
  aria: v.getAttribute('aria-label'), currentSrc: v.currentSrc, paused: v.paused,
  t: v.currentTime, rs: v.readyState, inView: v.getBoundingClientRect().top < innerHeight && v.getBoundingClientRect().bottom > 0
}))"""


def path_of(u):
    try:
        from urllib.parse import urlsplit
        return urlsplit(u).path
    except Exception:
        return u


def started_before(resources, candidates, rest_ts):
    paths = [path_of(c) for c in candidates if c]
    hits = []
    for r in resources:
        if rest_ts is not None and r["s"] > rest_ts:
            continue
        p = path_of(r["n"])
        if p and any(p == q or p.endswith(q) for q in paths if q):
            hits.append(r["n"])
    return hits


def poster_is_webp(s):
    return bool(s) and s.split("?")[0].lower().endswith(".webp")


def media_size(ctx, url):
    try:
        r = ctx.request.get(url, headers={"Range": "bytes=0-0"})
        cr = r.headers.get("content-range", "")
        m = re.search(r"bytes\s+\d+-\d+/(\d+)", cr)
        if m:
            return int(m.group(1))
        cl = r.headers.get("content-length")
        return int(cl) if cl else None
    except Exception:
        return None


def new_page(browser, mobile=False, net=None, save_data=False, reduced=False):
    kw = ({"viewport": {"width": 390, "height": 844}, "device_scale_factor": 2,
           "is_mobile": True, "has_touch": True} if mobile else {"viewport": {"width": 1440, "height": 900}})
    ctx = browser.new_context(reduced_motion="reduce" if reduced else "no-preference", **kw)
    pg = ctx.new_page()
    if save_data:
        pg.add_init_script("""
          try { Object.defineProperty(navigator, 'connection', {configurable: true, value: {
            saveData: true, effectiveType: '3g', rtt: 400, downlink: 0.4, type: 'cellular'
          }}); } catch (e) {}
        """)
    if net:
        cdp = ctx.new_cdp_session(pg)
        cdp.send("Network.enable")
        cdp.send("Network.emulateNetworkConditions", {
            "offline": False, "latency": net["latency"],
            "downloadThroughput": net["down"], "uploadThroughput": net["up"]})
    return ctx, pg


def boot(pg, suffix="", wait="domcontentloaded"):
    if not suffix:
        pg.goto(URL, wait_until=wait, timeout=60000)
        return
    sep = "&" if "?" in URL else "?"
    pg.goto(URL + sep + "qa=" + suffix, wait_until=wait, timeout=60000)


with sync_playwright() as p:
    browser = launch(p)

    # ---------- 1. sem trava: rolagem livre desde o 1º segundo ----------
    ctx, pg = new_page(browser)
    boot(pg, "lock")
    pg.wait_for_timeout(500)
    st = pg.evaluate(PROG_JS)
    y, _ = wheel_scroll(pg)
    rec("rolagem livre (sem trava de 5 s)", y > 0, {"scrollY": y})
    rec("sem classe de trava no <html>", "fold-locked" not in st["locked"] and "cm-locked" not in st["locked"], st["locked"])
    rec("script de carregamento progressivo presente", isinstance(st["prog"], dict), st["prog"])
    ctx.close()

    # ---------- 2. antes do gatilho, 0 mídia abaixo da dobra ----------
    ctx, pg = new_page(browser, net={"latency": 400, "down": 50_000, "up": 50_000})
    boot(pg, "pre")
    pg.wait_for_timeout(2200)
    info = pg.evaluate(MEDIA_JS)
    st = pg.evaluate(PROG_JS)
    rest_ts = (st["prog"] or {}).get("restTs")
    early = started_before(st["resources"], info["urls"], rest_ts)
    rec("há mídia abaixo da dobra para adiar", info["lazyBelow"] > 0 or len(info["urls"]) > 0,
        {"lazyBelow": info["lazyBelow"], "urls": len(info["urls"])})
    rec("0 mídia abaixo da dobra antes do gatilho", len(early) == 0, early[:4])
    ctx.close()

    # ---------- 3. gesto/rolagem antes da 1ª dobra dispara o resto ----------
    ctx, pg = new_page(browser, net={"latency": 400, "down": 50_000, "up": 50_000})
    boot(pg, "gesto")
    pg.wait_for_timeout(50)
    before = pg.evaluate(PROG_JS)["prog"]
    y0 = pg.evaluate("window.scrollY")
    pg.mouse.move(720, 500)
    pg.mouse.wheel(0, 2200)
    pg.wait_for_timeout(2500)
    st = pg.evaluate(PROG_JS)
    pr = st["prog"] or {}
    if (before or {}).get("restTs") is not None:
        rec("rolagem antes do herói pronto dispara o resto", True,
            "herói já tinha disparado antes do gesto; caminho do gesto coberto no caso saveData")
    else:
        rec("rolagem antes do herói pronto dispara o resto",
            pr.get("restTs") is not None and pr.get("trigger") in ("rolagem", "gesto", "tecla")
            and (pr.get("foldTs") is None or pr.get("restTs") <= pr.get("foldTs")),
            {"antes": before, "depois": {k: pr.get(k) for k in ("foldTs", "restTs", "trigger", "foldTrigger")}})
    rec("rolagem de fato andou", st["scrollY"] > y0, {"de": y0, "para": st["scrollY"]})
    ctx.close()

    # ---------- 4. gatilho do herói / teto: o resto começa sem gesto ----------
    ctx, pg = new_page(browser)
    boot(pg, "fold")
    pg.wait_for_timeout(5000)
    st = pg.evaluate(PROG_JS)
    pr = st["prog"] or {}
    rec("resto começa sozinho (herói pronto ou teto)", pr.get("restTs") is not None,
        {"trigger": pr.get("trigger"), "foldTrigger": pr.get("foldTrigger"), "fold": pr.get("foldTs"), "rest": pr.get("restTs")})
    ctx.close()

    # ---------- 5. saveData: resto só no gesto ----------
    ctx, pg = new_page(browser, net={"latency": 150, "down": 200_000, "up": 93_750}, save_data=True)
    boot(pg, "save")
    pg.wait_for_timeout(7000)
    st = pg.evaluate(PROG_JS)
    rec("saveData: resto NÃO começa sozinho", (st["prog"] or {}).get("restTs") is None, st["prog"])
    y, _ = wheel_scroll(pg)
    pg.wait_for_timeout(900)
    st = pg.evaluate(PROG_JS)
    rec("saveData: rolagem dispara o resto", bool((st["prog"] or {}).get("restTs")), st["prog"])
    ctx.close()

    # ---------- 6. reduced-motion: só pôster ----------
    ctx, pg = new_page(browser, reduced=True)
    boot(pg, "rm")
    pg.wait_for_timeout(1400)
    vids = pg.evaluate(VIDEOS_JS)
    hero = vids[0] if vids else None
    loops = [v for v in vids[1:] if v["dataLoop"] or v["dataSrc"]]
    if hero:
        rec("reduced-motion: hero não baixa o loop", not hero["src"], {"src": hero["src"]})
    else:
        rec("reduced-motion: hero não baixa o loop", True, "sem <video> no herói (pôster estático)")
    rec("reduced-motion: loops abaixo da dobra não baixam",
        all(not v["src"] for v in loops), [v["src"] for v in loops][:4])
    ctx.close()

    # ---------- 7. vídeos: atributos, herói toca, loops lazy ----------
    ctx, pg = new_page(browser)
    boot(pg, "media")
    pg.wait_for_timeout(5600)
    vids = pg.evaluate(VIDEOS_JS)
    rec("vídeo/loop (opcional — pôster estático conta)", True, "%d vídeo(s)" % len(vids))
    if vids:
        hero = vids[0]
        rec("hero toca", (not hero["paused"]) and hero["t"] > 0 and hero["rs"] >= 2,
            {"paused": hero["paused"], "t": hero["t"], "rs": hero["rs"]})
        rec("hero com prioridade (src definido)", bool(hero["src"] or hero["currentSrc"]),
            hero["src"] or hero["currentSrc"])
        bad = [v["i"] for v in vids if not v["muted"] or not v["loop"] or not v["playsinline"]]
        rec("todos muted/loop/playsinline", not bad, bad)
        noposter = [v["i"] for v in vids if not (poster_is_webp(v["poster"]) or poster_is_webp(v["dataPoster"]))]
        rec("todos com poster WebP", not noposter, noposter)
        nodim = [v["i"] for v in vids if not (v["w"] and v["h"])]
        rec("todos com width/height", not nodim, nodim)
        noaria = [v["i"] for v in vids if not v["aria"]]
        rec("todos com aria-label", not noaria, noaria)

        loops = [v for v in vids if v["i"] > 0 and (v["dataLoop"] or v["dataSrc"])]
        rec("há loops abaixo da dobra", len(loops) > 0, len(loops))
        pre = [v["dataSrc"] for v in loops if v["src"]]
        rec("loops abaixo da dobra sem src antes de entrar na tela", not pre, pre[:4])
        for v in loops:
            pg.evaluate("i => { const el=[...document.querySelectorAll('video')][i]; el.scrollIntoView({block:'center'}); }", v["i"])
            pg.wait_for_timeout(1300)
            st = pg.evaluate("i => { const el=[...document.querySelectorAll('video')][i]; return {src: el.currentSrc || el.getAttribute('src'), paused: el.paused, t: el.currentTime}; }", v["i"])
            rec("loop %d baixa e toca ao entrar na tela" % v["i"], bool(st["src"]) and (not st["paused"]) and st["t"] > 0, st)
        pg.evaluate("window.scrollTo(0,0)")
        pg.wait_for_timeout(1200)
        paus = pg.evaluate("() => [...document.querySelectorAll('video[data-loop]')].filter(v => v.getAttribute('src') && !v.paused).length")
        rec("loops pausam ao sair da tela", paus == 0, {"tocando": paus})

        for idx, v in enumerate(vids):
            u = v["currentSrc"] or v["src"] or v["dataSrc"]
            if not u:
                continue
            from urllib.parse import urljoin
            size = media_size(ctx, urljoin(URL, u))
            limit = 2560 * 1024 if idx == 0 else 3072 * 1024
            rec("peso do vídeo %d dentro do limite" % idx, size is not None and size <= limit, {"bytes": size, "limit": limit})
            pu = v["poster"] or v["dataPoster"]
            if pu:
                try:
                    rr = ctx.request.get(urljoin(URL, pu))
                    ct = rr.headers.get("content-type", "")
                    rec("poster %d servido como WebP" % idx, "image/webp" in ct, {"content-type": ct})
                except Exception as e:
                    rec("poster %d servido como WebP" % idx, False, str(e))
    ctx.close()

    browser.close()

fails = [r for r in RESULTS if not r["ok"]]
if AS_JSON:
    print(json.dumps({"ok": not fails, "results": RESULTS}, ensure_ascii=False, indent=2))
else:
    total = len(RESULTS)
    print("\n%d/%d PASS" % (total - len(fails), total))
    if fails:
        print("REPROVADO — corrigir antes de publicar")
sys.exit(1 if fails else 0)
