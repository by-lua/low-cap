// MODELO DA SKILL. Textos de exemplo em PT-PT: traduzir para o idioma da oferta. Cores vêm das variáveis CSS do painel.
// Avisos de oferta dentro da área de membros, sem ser invasivo.
// Fonte: member.offers de /api/member (só o que a pessoa NÃO tem). Sem pedir permissão ao navegador.
// Regras: sino com número; no máximo 1 aviso pequeno a cada 24 h, só depois de a pessoa estar um pouco na área;
// fechou no X = 7 dias sem aviso; pode desligar de vez; nada abre sozinho por cima do conteúdo.
(() => {
  const ESPERA = 25000, INTERVALO = 864e5, SILENCIO = 7 * 864e5, DURACAO = 20000;
  const original = window.fetch.bind(window);
  let ofertas = [], chave = '', timer = null, ui = null;

  const ler = () => { try { return JSON.parse(localStorage.getItem(chave)) || {}; } catch { return {}; } };
  const gravar = (mudanca) => { try { localStorage.setItem(chave, JSON.stringify({ ...ler(), ...mudanca })); } catch { /* sem armazenamento */ } };
  const medir = (id, label) => { try { window.Trackeador?.track('cta_click', { cta_id: id, cta_label: label }); } catch { /* sem pixel */ } };
  const euro = (n) => Number(n).toFixed(2).replace('.', ',') + ' €';
  const el = (tag, cls, texto) => { const e = document.createElement(tag); if (cls) e.className = cls; if (texto) e.textContent = texto; return e; };

  window.fetch = async (...args) => {
    const resposta = await original(...args);
    if (String(args[0]?.url || args[0]).includes('api/member')) {
      resposta.clone().json().then((dados) => {
        if (dados?.member) atualizar(dados.member.email, dados.member.offers || []);
        else limpar(); // sem sessão ou saiu da área
      }).catch(() => {});
    }
    return resposta;
  };

  function limpar() {
    clearTimeout(timer); ofertas = [];
    ui?.raiz.remove(); ui = null;
  }

  function atualizar(email, lista) {
    limpar();
    if (!lista.length) return;
    chave = `avisos:${email}`; ofertas = lista;
    montar();
    timer = setTimeout(avisar, ESPERA);
    if (location.hash === '#novidades') { history.replaceState(null, '', location.pathname); abrir(); } // veio da notificação
  }

  const novas = () => ofertas.filter((o) => !(ler().vistas || []).includes(o.key));

  function montar() {
    const raiz = el('div', 'av');
    const sino = el('button', 'av-sino');
    sino.type = 'button';
    sino.setAttribute('aria-expanded', 'false');
    sino.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9a6 6 0 1 1 12 0c0 6 2.5 7 2.5 7h-17S6 15 6 9Z"/><path d="M10 20a2.2 2.2 0 0 0 4 0"/></svg>';
    const numero = el('span', 'av-num');
    sino.append(numero);
    const caixa = el('section', 'av-caixa'); caixa.hidden = true; caixa.setAttribute('aria-label', 'Novidades para ti');
    const nota = el('div', 'av-nota'); nota.hidden = true; nota.setAttribute('role', 'status');
    raiz.append(nota, caixa, sino);
    document.body.append(raiz);
    ui = { raiz, sino, numero, caixa, nota };
    contar();
    sino.addEventListener('click', () => (caixa.hidden ? abrir() : fechar()));
    raiz.addEventListener('keydown', (e) => { if (e.key === 'Escape') { fechar(); sino.focus(); } });
  }

  function contar() {
    const n = novas().length;
    ui.numero.textContent = n; ui.numero.hidden = !n;
    ui.sino.setAttribute('aria-label', n ? `Novidades para ti: ${n} por ver` : 'Novidades para ti');
  }

  function linkOferta(o, origem, texto) {
    const a = el('a', 'av-ir', texto);
    a.href = o.href;
    a.addEventListener('click', () => medir(`area-${origem}-${o.key}`, o.title));
    return a;
  }

  function abrir() {
    const { caixa, nota, sino } = ui;
    nota.hidden = true; clearTimeout(timer);
    caixa.replaceChildren(el('h2', '', 'Novidades para ti'), el('p', 'av-sub', 'Materiais que ainda não tens, com preço de membro. No pagamento usa o mesmo e-mail desta área.'));
    ofertas.forEach((o) => {
      const item = el('div', 'av-item');
      const textos = el('div'); textos.append(el('b', '', o.title), el('span', '', o.desc));
      item.append(textos, linkOferta(o, 'sino', euro(o.price)));
      caixa.append(item);
    });
    caixa.append(telemovel());
    const desligado = !!ler().desligado;
    const botao = el('button', 'av-desligar', desligado ? 'Voltar a mostrar avisos' : 'Esconder os avisos nesta área');
    botao.type = 'button';
    botao.addEventListener('click', () => { gravar({ desligado: !desligado }); fechar(); });
    caixa.append(botao);
    caixa.hidden = false; sino.setAttribute('aria-expanded', 'true');
    gravar({ vistas: ofertas.map((o) => o.key) }); contar();
    medir('area-sino-abrir', 'Novidades para ti');
  }

  // Notificações no aparelho: a permissão só é pedida quando a pessoa toca no botão.
  const instalada = () => matchMedia('(display-mode: standalone)').matches || navigator.standalone === true;
  const chavePublica = (k) => Uint8Array.from(atob(k.replace(/-/g, '+').replace(/_/g, '/')), (c) => c.charCodeAt(0));
  const servidor = (method, endpoint) => original('/api/push/subscribe', { method, headers: { 'content-type': 'application/json' }, body: JSON.stringify({ endpoint }) });

  function telemovel() {
    const bloco = el('div', 'av-push');
    const iphone = /iphone|ipad|ipod/i.test(navigator.userAgent);
    if (!('serviceWorker' in navigator) || !('PushManager' in window) || !('Notification' in window)) {
      // No iPhone o push só existe com a área adicionada ao ecrã principal.
      if (iphone && !instalada()) bloco.append(el('span', '', 'Para receber notificações no iPhone: no Safari, toca em Partilhar, depois «Adicionar ao ecrã principal», e abre a área por esse ícone.'));
      return bloco;
    }
    if (Notification.permission === 'denied') { bloco.append(el('span', '', 'As notificações estão bloqueadas nas definições do navegador.')); return bloco; }
    const botao = el('button', 'av-ativar', 'Receber no telemóvel'); botao.type = 'button';
    const texto = el('span', '', 'No máximo uma notificação a cada 3 dias. Desligas quando quiseres.');
    bloco.append(botao, texto);
    let atual = null;
    const pintar = () => { botao.textContent = atual ? 'Desligar notificações' : 'Receber no telemóvel'; botao.classList.toggle('av-desativar', !!atual); };
    navigator.serviceWorker.getRegistration('/panel/').then((r) => r?.pushManager.getSubscription()).then((s) => { atual = s || null; pintar(); }).catch(() => {});
    botao.addEventListener('click', async () => {
      botao.disabled = true;
      try {
        if (atual) { await servidor('DELETE', atual.endpoint); await atual.unsubscribe(); atual = null; texto.textContent = 'Notificações desligadas.'; }
        else {
          if ((await Notification.requestPermission()) !== 'granted') { texto.textContent = 'Sem permissão, não enviamos nada.'; return; }
          await navigator.serviceWorker.register('/panel/sw.js', { scope: '/panel/' });
          const registo = await navigator.serviceWorker.ready;
          const { key } = await (await original('/api/push/key')).json();
          const nova = await registo.pushManager.subscribe({ userVisibleOnly: true, applicationServerKey: chavePublica(key) });
          const r = await servidor('POST', nova.endpoint);
          if (!r.ok) { await nova.unsubscribe(); throw new Error('servidor'); }
          atual = nova; texto.textContent = 'Ativadas. Vais receber já a confirmação.'; medir('area-push-ativou', 'Receber no telemóvel');
        }
        pintar();
      } catch { texto.textContent = 'Não foi possível agora. Tenta de novo mais tarde.'; } finally { botao.disabled = false; }
    });
    return bloco;
  }

  function fechar() { if (ui) { ui.caixa.hidden = true; ui.sino.setAttribute('aria-expanded', 'false'); } }

  function avisar() {
    if (!ui) return;
    const estado = ler(), agora = Date.now();
    if (estado.desligado || agora < (estado.silencioAte || 0) || agora - (estado.ultimo || 0) < INTERVALO) return;
    // Não interrompe: se a pessoa está com um conteúdo aberto ou noutro separador, tenta mais tarde.
    const modal = document.getElementById('modal');
    if (document.hidden || (modal && !modal.hidden) || !ui.caixa.hidden) { timer = setTimeout(avisar, ESPERA); return; }
    const vez = estado.vez || 0, o = ofertas[vez % ofertas.length]; // roda: cada dia uma oferta diferente
    const { nota } = ui;
    const x = el('button', 'av-x', '×'); x.type = 'button'; x.setAttribute('aria-label', 'Fechar aviso');
    x.addEventListener('click', () => { nota.hidden = true; gravar({ silencioAte: Date.now() + SILENCIO }); });
    nota.replaceChildren(x, el('small', '', 'Para completares a tua coleção'), el('b', '', o.title), el('span', '', o.desc), linkOferta(o, 'aviso', euro(o.price)));
    nota.hidden = false;
    gravar({ ultimo: agora, vez: vez + 1 });
    medir('area-aviso-viu', o.title);
    const some = () => { if (nota.matches(':hover') || nota.contains(document.activeElement)) timer = setTimeout(some, 5000); else nota.hidden = true; };
    timer = setTimeout(some, DURACAO);
  }

  const css = document.createElement('style');
  css.textContent = `
.av{position:fixed;right:16px;bottom:calc(16px + env(safe-area-inset-bottom,0px));z-index:30;display:flex;flex-direction:column;align-items:flex-end;gap:10px;pointer-events:none;font-family:var(--text)}
.av>*{pointer-events:auto}
.av [hidden]{display:none!important}
.av-sino{position:relative;width:48px;height:48px;border-radius:50%;border:1px solid var(--line);background:var(--card);color:var(--lime2);cursor:pointer;box-shadow:0 8px 22px #0007;display:grid;place-items:center}
.av-sino svg{width:22px;height:22px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.av-num{position:absolute;top:-3px;right:-3px;min-width:19px;height:19px;border-radius:10px;background:var(--lime);color:#1b1230;font:700 11px/19px var(--text);padding:0 5px}
.av-caixa,.av-nota{width:min(340px,calc(100vw - 32px));background:var(--card);color:var(--txt);border:1px solid var(--line);border-radius:14px;box-shadow:0 18px 40px #0009;text-align:left}
.av-caixa{padding:16px;max-height:min(70vh,520px);overflow:auto}
.av-caixa h2{margin:0 0 4px;font:700 17px/1.3 var(--display)}
.av-sub{margin:0 0 6px;color:var(--mut);font-size:12.5px;line-height:1.45}
.av-item{display:flex;gap:10px;align-items:center;justify-content:space-between;padding:11px 0;border-top:1px solid var(--line)}
.av-item b,.av-item span{display:block}.av-item b{font-size:13.5px}.av-item span{color:var(--mut);font-size:12px;line-height:1.4}
.av-ir{flex:none;background:var(--lime);color:#1b1230;text-decoration:none;font-weight:700;font-size:13px;border-radius:9px;padding:9px 12px;text-align:center}
.av-push{border-top:1px solid var(--line);padding-top:10px;text-align:center}.av-push:empty{display:none}
.av-push span{display:block;color:var(--mut);font-size:12px;line-height:1.45;margin-top:6px}
.av-ativar{width:100%;background:var(--lime);color:#1b1230;border:0;border-radius:9px;padding:11px;font-weight:700;font-size:13.5px;cursor:pointer}
.av-desativar{background:none;color:var(--mut);border:1px solid var(--line)}
.av-desligar{display:block;margin:6px auto 0;background:none;border:0;color:var(--mut);font-size:12px;text-decoration:underline;cursor:pointer;padding:8px}
.av-nota{position:relative;padding:13px 38px 14px 15px;display:flex;flex-direction:column;gap:4px;animation:av-sobe .35s var(--ease)}
.av-nota small{color:var(--lime2);font-size:11px}.av-nota b{font-size:14px}.av-nota span{color:var(--mut);font-size:12.5px;line-height:1.4}
.av-nota .av-ir{align-self:flex-start;margin-top:6px}
.av-x{position:absolute;top:4px;right:6px;width:32px;height:32px;background:none;border:0;color:var(--mut);font-size:21px;cursor:pointer}
@media(max-width:560px){
.av-nota{position:fixed;left:12px;right:74px;width:auto;bottom:calc(12px + env(safe-area-inset-bottom,0px));min-height:56px;padding:7px 34px 7px 12px;display:grid;grid-template-columns:1fr auto;align-items:center;column-gap:8px;row-gap:0}
.av-nota small,.av-nota>span{display:none}.av-nota b{font-size:12.5px;line-height:1.3}.av-nota .av-ir{margin:0;padding:8px 10px;font-size:12px}
.av-x{top:50%;right:2px;transform:translateY(-50%)}}
@keyframes av-sobe{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}
@media(prefers-reduced-motion:reduce){.av-nota{animation:none}}`;
  document.head.append(css);
})();
