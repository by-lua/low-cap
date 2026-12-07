/* MODELO (skill low-pagina / low-ticket: references/PRECO-MOEDA-LOCAL.md § «Modo moeda local»). Copiar para site/js/ da oferta,
   incluir <script src="js/precio-moeda-local.js" defer> e marcar cada preço com <div class="price-note" data-usd="5.90"> logo depois dele.
   Preencher a tabela HM com a leitura da Hotmart (imposto incluso). Texto do aviso por idioma em TXT.

   Precio en la moneda del visitante (LATAM y zona euro), con el US$ debajo.
   Cada `.price-note[data-usd]` marca un precio de la página. El precio de arriba (pprice, mdl-price, price-pill)
   pasa a la moneda local; debajo queda el aviso "Valor aproximado en tu moneda" y el US$ original.
   Valores: tabla HM (lo que cobra Hotmart, precio con impuesto incluido) cuando existe; si no, cotización del día.
   Sin país reconocido o sin cotización: la página queda solo en US$, como antes. Prueba: ?pais=MX */
(function () {
  'use strict';
  var CUR = { MX:'MXN', CO:'COP', AR:'ARS', PE:'PEN', CL:'CLP', UY:'UYU', BO:'BOB', PY:'PYG', CR:'CRC', DO:'DOP', GT:'GTQ', HN:'HNL', NI:'NIO',
    PA:'PAB', ES:'EUR', PT:'EUR', IT:'EUR', FR:'EUR', DE:'EUR', NL:'EUR', BE:'EUR', AT:'EUR', IE:'EUR', FI:'EUR', GR:'EUR', LU:'EUR', SK:'EUR', SI:'EUR', EE:'EUR', LV:'EUR', LT:'EUR', MT:'EUR', CY:'EUR', HR:'EUR' };
  var TZ = {
    'America/Mexico_City':'MX','America/Cancun':'MX','America/Monterrey':'MX','America/Merida':'MX','America/Tijuana':'MX','America/Chihuahua':'MX','America/Hermosillo':'MX','America/Mazatlan':'MX',
    'America/Bogota':'CO','America/Argentina/Buenos_Aires':'AR','America/Buenos_Aires':'AR','America/Argentina/Cordoba':'AR','America/Argentina/Mendoza':'AR',
    'America/Lima':'PE','America/Santiago':'CL','America/Montevideo':'UY','America/La_Paz':'BO','America/Asuncion':'PY','America/Costa_Rica':'CR',
    'America/Santo_Domingo':'DO','America/Guatemala':'GT','America/Tegucigalpa':'HN','America/Managua':'NI','America/Panama':'PA',
    'Europe/Madrid':'ES','Atlantic/Canary':'ES','Africa/Ceuta':'ES','Europe/Lisbon':'PT','Atlantic/Azores':'PT','Atlantic/Madeira':'PT','Europe/Rome':'IT','Europe/Paris':'FR','Europe/Berlin':'DE','Europe/Amsterdam':'NL','Europe/Brussels':'BE','Europe/Vienna':'AT','Europe/Dublin':'IE','Europe/Helsinki':'FI','Europe/Athens':'GR','Europe/Luxembourg':'LU'
  };
  /* Valores que la Hotmart muestra en el checkout, por precio en US$ y moneda (se completa con la lectura de la Hotmart).
     Ejemplo: HM['5.90'] = { MXN: 118, EUR: 5.4 }. Moneda/precio ausente: se usa la cotización. */
  var HM = {};

  var TXT = {
    es: 'Valor aproximado en tu moneda. El valor final se confirma en el checkout.',
    pt: 'Valor aproximado na sua moeda. O valor final é confirmado no checkout.',
    fr: 'Valeur approximative dans votre devise. Le montant final est confirmé au paiement.',
    en: 'Approximate value in your currency. The final amount is confirmed at checkout.'
  };
  var LANG = ((document.documentElement.lang || 'es').slice(0, 2)).toLowerCase();
  var NOTE = TXT[LANG] || TXT.es;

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
    if (forced && CUR[forced[1].toUpperCase()]) return Promise.resolve(forced[1].toUpperCase());
    return countryFromTrace().catch(function () { return ''; }).then(function (c) { return CUR[c] ? c : countryGuess(); });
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
    var dec = x >= 100 ? 0 : 2, s;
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

  getCountry().then(function (country) {
    var code = CUR[country];
    if (!code) return;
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
        if (t.strike) {
          var old = parseFloat((t.strike.textContent.match(/[\d.,]+/) || [''])[0].replace(/\./g, '').replace(',', '.'));
          if (old) { t.strike.innerHTML = money(local(old), code, country); t.strike.style.whiteSpace = 'nowrap'; }
        }
        n.classList.add('fx-note');
        n.innerHTML = '<span class="fx-aprox">' + NOTE + '</span><span class="fx-usd">' + usdText(usd) + '</span>';
      });
    });
  }).catch(function () { /* la página queda solo en US$ */ });
})();
