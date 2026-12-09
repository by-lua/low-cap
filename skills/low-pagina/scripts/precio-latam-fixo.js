/* Precio en la moneda del visitante (LATAM y zona euro), con el US$ debajo.
   Cada `.price-note[data-usd]` marca un precio de la página. El precio de arriba (pprice, mdl-price, price-pill)
   pasa a la moneda local; debajo queda el aviso "Valor aproximado en tu moneda" y el US$ original.
   Valores: tabla HM = lo que cobra el checkout del Trackeador por moneda (API del CLI, regenerar con trabalho/gerar-hm-track.py); monedas que el Trackeador no cotiza (CRC, DOP, GTQ, HNL, NIO, PAB) quedan en US$.
   Sin país reconocido o sin cotización: la página queda solo en US$, como antes. Prueba: ?pais=MX */
(function () {
  'use strict';
  var USDC = { PA:1, EC:1, SV:1, PR:1, US:1 };  /* ya usan US$ */
  var CUR = { MX:'MXN', CO:'COP', AR:'ARS', PE:'PEN', CL:'CLP', UY:'UYU', BO:'BOB', PY:'PYG', CR:'CRC', DO:'DOP', GT:'GTQ', HN:'HNL', NI:'NIO',
    ES:'EUR', PT:'EUR', IT:'EUR', FR:'EUR', DE:'EUR', NL:'EUR', BE:'EUR', AT:'EUR', IE:'EUR', FI:'EUR', GR:'EUR', LU:'EUR', SK:'EUR', SI:'EUR', EE:'EUR', LV:'EUR', LT:'EUR', MT:'EUR', CY:'EUR', HR:'EUR' };
  /* Moneda con precio FIJO de la casa (no cotización): solo el valor local, sin aviso «aproximado» y sin US$ debajo. */
  var FIJA = {};  /* se llena abajo: toda moneda de la tabla HM (= lo que cobra el checkout, exacto) */
  var SEM_COTIZACION = {};  /* el Trackeador cotiza todo LATAM; PA y EC usan US$ de verdad (no están en CUR) */
  var TZ = {
    'America/Mexico_City':'MX','America/Cancun':'MX','America/Monterrey':'MX','America/Merida':'MX','America/Tijuana':'MX','America/Chihuahua':'MX','America/Hermosillo':'MX','America/Mazatlan':'MX',
    'America/Bogota':'CO','America/Argentina/Buenos_Aires':'AR','America/Buenos_Aires':'AR','America/Argentina/Cordoba':'AR','America/Argentina/Mendoza':'AR',
    'America/Lima':'PE','America/Santiago':'CL','America/Montevideo':'UY','America/La_Paz':'BO','America/Asuncion':'PY','America/Costa_Rica':'CR',
    'America/Santo_Domingo':'DO','America/Guatemala':'GT','America/Tegucigalpa':'HN','America/Managua':'NI','America/Panama':'PA',
    'Europe/Madrid':'ES','Atlantic/Canary':'ES','Africa/Ceuta':'ES','Europe/Lisbon':'PT','Atlantic/Azores':'PT','Atlantic/Madeira':'PT','Europe/Rome':'IT','Europe/Paris':'FR','Europe/Berlin':'DE','Europe/Amsterdam':'NL','Europe/Brussels':'BE','Europe/Vienna':'AT','Europe/Dublin':'IE','Europe/Helsinki':'FI','Europe/Athens':'GR','Europe/Luxembourg':'LU'
  };
  /* Valores que la Hotmart muestra en el checkout, por precio en US$ y moneda (se completa con la lectura de la Hotmart).
     Ejemplo: HM['5.90'] = { MXN: 118, EUR: 5.4 }. Moneda/precio ausente: se usa la cotización. */
  var HM = {"5.90": {"MXN": 116.9, "COP": 20990.0, "ARS": 7900.0, "PEN": 20.9, "CLP": 6090.0, "UYU": 242.9, "BOB": 70.9, "PYG": 36990.0, "CRC": 2612.9, "DOP": 361.9, "GTQ": 44.9, "HNL": 158.9, "NIO": 216.9, "EUR": 5.9}, "4.90": {"MXN": 97.9, "COP": 16990.0, "ARS": 6900.0, "PEN": 16.9, "CLP": 4990.0, "UYU": 201.9, "BOB": 58.9, "PYG": 30990.0, "CRC": 2169.9, "DOP": 300.9, "GTQ": 37.9, "HNL": 131.9, "NIO": 179.9, "EUR": 4.9}, "8.90": {"MXN": 176.9, "COP": 30990.0, "ARS": 12900.0, "PEN": 30.9, "CLP": 9190.0, "UYU": 365.9, "BOB": 106.9, "PYG": 55990.0, "CRC": 3941.9, "DOP": 546.9, "GTQ": 67.9, "HNL": 238.9, "NIO": 327.9, "EUR": 7.9}, "14.90": {"MXN": 296.9, "COP": 51990.0, "ARS": 16900.0, "PEN": 51.9, "CLP": 14990.0, "UYU": 612.9, "BOB": 179.9, "PYG": 93990.0, "CRC": 6599.9, "DOP": 914.9, "GTQ": 113.9, "HNL": 400.9, "NIO": 547.9, "EUR": 13.9}};  /* leitura Hotmart 07/12/2026, imposto incluso (trabalho/HOTMART-VALORES-MOEDA-07-12.md) */

  Object.keys(HM['14.90'] || {}).forEach(function (c) { FIJA[c] = 1; });
  var notes = document.querySelectorAll('.price-note[data-usd]');
  if (!notes.length) return;

  function withTimeout(p, ms) {
    return Promise.race([p, new Promise(function (_, rej) { setTimeout(function () { rej(new Error('timeout')); }, ms); })]);
  }
  function countryFromTrace() {
    return withTimeout(fetch('/cdn-cgi/trace', { cache: 'no-store' }), 1500)
      .then(function (r) { return r.text(); })
      .then(function (t) { var m = /^loc=([A-Z]{2})$/m.exec(t); return m ? m[1] : ''; });
  }
  function countryGuess() {
    var tz = ''; try { tz = Intl.DateTimeFormat().resolvedOptions().timeZone || ''; } catch (e) {}
    if (TZ[tz]) return TZ[tz];
    var l = (navigator.language || '').split('-')[1];
    return l ? l.toUpperCase() : '';
  }
  function getCountry() {
    var forced = /[?&]pais=([A-Za-z]{2})\b/.exec(location.search);
    if (forced && (CUR[forced[1].toUpperCase()] || USDC[forced[1].toUpperCase()])) return Promise.resolve(forced[1].toUpperCase());
    return countryFromTrace().catch(function () { return ''; }).then(function (c) { return (CUR[c] || USDC[c]) ? c : countryGuess(); });
  }
  function getRates() {
    try {
      var c = JSON.parse(localStorage.getItem('cm_fx') || 'null');
      if (c && Date.now() - c.t < 12 * 3600e3) return Promise.resolve(c.r);
    } catch (e) {}
    return withTimeout(fetch('https://open.er-api.com/v6/latest/USD'), 3000)
      .then(function (r) { return r.json(); })
      .then(function (j) {
        if (!j || !j.rates) throw new Error('sin cotización');
        try { localStorage.setItem('cm_fx', JSON.stringify({ t: Date.now(), r: j.rates })); } catch (e) {}
        return j.rates;
      });
  }
  function approx(v) {
    if (v >= 1000) return Math.round(v / 100) * 100;
    if (v >= 100) return Math.round(v / 5) * 5;
    return Math.round(v * 10) / 10;
  }
  function money(x, code, country) {
    var dec = (x >= 100 && x % 1 === 0) ? 0 : 2, s;  /* 116,90 MXN sigue con centavos: igual que el checkout */
    try {
      s = new Intl.NumberFormat('es-' + country, { style: 'currency', currency: code, currencyDisplay: 'narrowSymbol', minimumFractionDigits: dec, maximumFractionDigits: dec }).format(x).replace(/\s/g, '');
    } catch (e) { s = x.toFixed(dec) + code; }
    return /^-?\$/.test(s) ? s + '<small class="fx-code">' + code + '</small>' : s;
  }
  function usdText(v) {
    try { return 'US$ ' + new Intl.NumberFormat('es', { minimumFractionDigits: 2, maximumFractionDigits: 2 }).format(v); }
    catch (e) { return 'US$ ' + v.toFixed(2).replace('.', ','); }
  }
  /* Elementos de precio que acompañan al aviso: el precio vigente y, si hay, el tachado. */
  function targets(note) {
    var prev = note.previousElementSibling, out = { price: null, strike: null };
    if (!prev) return out;
    if (prev.classList.contains('pprice')) {
      var sp = prev.querySelectorAll('span');
      out.price = sp[sp.length - 1]; out.strike = prev.querySelector('.pold');
      if (out.strike === out.price) out.strike = null;
    } else if (prev.classList.contains('mdl-price')) {
      out.price = prev.querySelector('b'); out.strike = prev.querySelector('s');
    } else if (prev.classList.contains('price-pill')) {
      out.price = prev.querySelector('span');
    }
    return out;
  }

  var css = document.createElement('style');
  css.textContent = '.fx-code{font-size:.5em;font-weight:700;margin-left:.25em;letter-spacing:.02em}' +
    '.price-note.fx-note{font-size:11px;line-height:1.4}.price-note.fx-note .fx-usd{display:block;font-size:14px;font-weight:600;color:#5b4d50;margin-top:1px}';
  document.head.appendChild(css);

  /* Moneda FIJA: cualquier «US$ x» suelto de la página (tachados de bonus, total tachado, botones de los modales) pasa a la moneda local.
     Valor exacto de la tabla HM; el que no está (tachados de bonus) se deriva de la razón del Completo, terminando en 900. */
  function localizarTextos(code, country) {
    var base = HM['14.90'] && HM['14.90'][code] ? HM['14.90'][code] / 14.90 : 0;
    function redond(v) {  /* termina en 900 (ARS) / 990 (miles) / ,90 */
      if (code === 'ARS') return Math.max(1900, Math.round((v + 100) / 1000) * 1000 - 100);
      if (v >= 1000) return Math.max(990, Math.round((v + 10) / 1000) * 1000 - 10);
      return Math.max(0.9, Math.round(v + 0.1) - 0.1);
    }
    function conv(usd) {
      var h = HM[usd.toFixed(2)];
      if (h && h[code]) return h[code];
      if (!base) return null;
      return redond(usd * base);
    }
    var w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, null), nodes = [], t;
    while ((t = w.nextNode())) {
      var pn = t.parentNode && t.parentNode.nodeName;
      if (pn === 'SCRIPT' || pn === 'STYLE' || pn === 'NOSCRIPT') continue;
      if (/US\$\s*[\d]/.test(t.nodeValue)) nodes.push(t);
    }
    nodes.forEach(function (n) {
      var txt = n.nodeValue, re = /US\$\s*(\d[\d.,]*)/g, m, last = 0, frag = document.createDocumentFragment(), tocou = false;
      while ((m = re.exec(txt))) {
        var v = parseFloat(m[1].replace(/\./g, '').replace(',', '.')), c = v ? conv(v) : null;
        if (!c) continue;
        frag.appendChild(document.createTextNode(txt.slice(last, m.index)));
        var sp = document.createElement('span'); sp.style.whiteSpace = 'nowrap'; sp.innerHTML = money(c, code, country);  /* money() devuelve HTML */
        frag.appendChild(sp); last = m.index + m[0].length; tocou = true;
      }
      if (!tocou) return;
      frag.appendChild(document.createTextNode(txt.slice(last)));
      n.parentNode.replaceChild(frag, n);
    });
    /* Modal Upgrade: «Todo esto por solo X más» = diferencia REAL entre el precio del Upgrade y el del Básico, en la moneda local (no el «US$ 2» convertido). */
    var hl = document.querySelector('#downsell .mdl-hl span'), pu = HM['8.90'] && HM['8.90'][code], pb = HM['5.90'] && HM['5.90'][code];
    if (hl && pu && pb && pu > pb) { hl.innerHTML = money(Math.round((pu - pb) * 100) / 100, code, country); hl.style.whiteSpace = 'nowrap'; }
    /* Ruleta: el sello dice -67%; el tachado se calcula desde el precio local de la salida para que la cuenta cierre. */
    var mp = document.querySelector('#exitpopup .mdl-price s'), ps = HM['4.90'] && HM['4.90'][code];
    if (mp && ps) { mp.innerHTML = money(redond(ps / 0.33), code, country); mp.style.whiteSpace = 'nowrap'; }
    /* Moneda fija/cotizada exacta: fuera el aviso de «se convierte a tu moneda». */
    Array.prototype.forEach.call(document.querySelectorAll('.price-note:not([data-usd])'), function (e) {
      if (/se convierte a tu moneda/i.test(e.textContent)) e.style.display = 'none';
    });
  }
  /* Link del checkout con el país fijado (?pais=XX): el checkout cobra la moneda de ESE país aunque la detección por IP falle o haya VPN. */
  function conPais(href, country) {
    if (!/pay\.adstrackeador\.com\//.test(href)) return href;
    return /([?&])pais=/.test(href) ? href.replace(/([?&])pais=[A-Za-z]{2}/, '$1pais=' + country) : href + (href.indexOf('?') < 0 ? '?' : '&') + 'pais=' + country;
  }
  function fijarLinks(country) {
    try { sessionStorage.setItem('cm_pais', country); } catch (e) {}  /* retour.html lee el país de aquí */
    function aplicar() {
      Array.prototype.forEach.call(document.querySelectorAll('a[href*="pay.adstrackeador.com/"]'), function (a) { a.href = conPais(a.getAttribute('href'), country); });
    }
    aplicar();
    /* el loader del Trackeador y otros scripts reescriben el href al hacer clic: reaplicar justo antes de navegar */
    ['pointerdown', 'touchstart', 'click', 'keydown'].forEach(function (ev) { document.addEventListener(ev, function (e) {
      var a = e.target && e.target.closest && e.target.closest('a[href*="pay.adstrackeador.com/"]');
      if (a) a.href = conPais(a.getAttribute('href'), country);
    }, true); });
    setTimeout(aplicar, 1500);
  }
  getCountry().then(function (country) {
    var code = CUR[country];
    /* País que ya usa US$ (Panamá, Ecuador, El Salvador, Puerto Rico): la página queda en US$, sin aviso de «se convierte». */
    if (USDC[country]) {
      Array.prototype.forEach.call(document.querySelectorAll('.price-note'), function (e) { e.style.display = 'none'; });
      return;
    }
    if (!code || SEM_COTIZACION[code]) return;  /* el Trackeador no cotiza esta moneda: el checkout cobra en US$, la página queda en US$ */
    if (FIJA[code]) fijarLinks(country);
    return getRates().then(function (rates) {
      var rate = rates[code];
      if (!rate) return;
      function local(usd) {
        var h = HM[usd.toFixed(2)];
        return h && h[code] ? h[code] : approx(usd * rate);
      }
      Array.prototype.forEach.call(notes, function (n) {
        var usd = parseFloat(n.getAttribute('data-usd'));
        if (!usd) return;
        var t = targets(n);
        if (!t.price) return;
        t.price.innerHTML = money(local(usd), code, country);
        t.price.style.whiteSpace = 'nowrap';
        if (t.strike && !FIJA[code]) {
          var old = parseFloat((t.strike.textContent.match(/[\d.,]+/) || [''])[0].replace(/\./g, '').replace(',', '.'));
          if (old) { t.strike.innerHTML = money(local(old), code, country); t.strike.style.whiteSpace = 'nowrap'; }
        }
        if (FIJA[code]) { n.innerHTML = ''; n.style.display = 'none'; return; }
        n.classList.add('fx-note');
        n.innerHTML = '<span class="fx-aprox">Valor aproximado en tu moneda. El valor final se confirma en el checkout.</span><span class="fx-usd">' + usdText(usd) + '</span>';
      });
      if (FIJA[code]) localizarTextos(code, country);
    });
  }).catch(function () { /* la página queda solo en US$ */ });
})();
