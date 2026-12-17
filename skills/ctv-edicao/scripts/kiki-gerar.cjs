// uso: KIKI_CDP_PORT=<porta> node kiki-gerar.cjs <texto.txt> <saida.mp3> [modelo=Multilingual]
// Clona a voz "Em Uso" no KikiVoice (perfil de navegador do sistema, porta em KIKI_CDP_PORT), até 1000 caracteres por geração, e baixa o resultado mais novo.
// A voz-amostra tem de estar "Em Uso" na página antes (Carregar Áudio → Próximo Passo). Captcha na tela: imprime 'CAPTCHA' e ESPERA a pessoa resolver (até 15 min), sem abortar.
const { chromium } = require(process.env.HOME + '/.local/share/google-flow-mcp/node_modules/playwright-core');
const fs = require('fs');
(async () => {
  const [tf, out, modelo = 'Multilingual'] = process.argv.slice(2);
  const texto = fs.readFileSync(tf, 'utf8').trim();
  if (texto.length > 1000) throw new Error('texto com ' + texto.length + ' caracteres (limite 1000)');
  const b = await chromium.connectOverCDP('http://127.0.0.1:' + (process.env.KIKI_CDP_PORT || '9314'));
  const page = b.contexts()[0].pages().find(p => /kikivoice/.test(p.url()));
  // 🔒 REGRA (18/11/2026): ANTES de gerar, a amostra de voz da expert (ATIVOS.md § 7, ex.: _refs/elenco/voz-ref.wav) tem de ter sido SUBIDA na
  // Clonagem (Carregar Áudio → nome claro → Próximo Passo) e estar «Em Uso». Env obrigatória: KIKI_AMOSTRA=<nome da amostra na lista>. Sem ela o KikiVoice
  // usa a última voz que sobrou na página (já saiu voz de outra amostra) — erro real no <Oferta Exemplo>.
  const AMOSTRA = process.env.KIKI_AMOSTRA;
  if (!AMOSTRA) throw new Error('defina KIKI_AMOSTRA=<nome da amostra da expert que está Em Uso> (suba a amostra do ATIVOS.md § 7 antes: Carregar Áudio → Próximo Passo)');
  const usoOk = await page.evaluate((nome) => { const els = [...document.querySelectorAll('div')].filter(d => d.innerText && d.innerText.includes(nome) && /Em Uso/.test(d.innerText) && d.innerText.length < 400); return els.length > 0; }, AMOSTRA);
  if (!usoOk) throw new Error('a amostra «' + AMOSTRA + '» NÃO está «Em Uso» na página: subir o áudio de referência da expert e conferir Em Uso antes de gerar');
  console.log('amostra Em Uso =', AMOSTRA);
  // cartão do modelo = o rótulo que está na coluna da direita (a lista de resultados, à esquerda, repete o nome)
  const cards = page.locator(':text-is("Kiki ' + modelo + '")');
  const nc = await cards.count(); let ok = false;
  for (let i = 0; i < nc; i++) { const bx = await cards.nth(i).boundingBox().catch(() => null); if (bx && bx.x > 600) { await cards.nth(i).click(); ok = true; break; } }
  if (!ok) throw new Error('cartão do modelo ' + modelo + ' não achado');
  await page.waitForTimeout(800);
  if (!(await page.evaluate((m) => document.body.innerText.includes('Modelo Kiki ' + m + ':'), modelo))) throw new Error('modelo ' + modelo + ' não ficou selecionado');
  // REGRA (16/11/2026): NUNCA deixar idioma/sotaque/gênero em "automático". Env obrigatória:
  //   KIKI_LANG="Ital" (trecho do nome do idioma na busca: Ital, Spanish, French…) · KIKI_GENDER=Male|Female · KIKI_ACCENT=<código, ex. AR>|nenhum
  //   (KIKI_ACCENT: só vale para idioma que mostra lista de sotaque regional — espanhol/inglês; italiano não mostra, use KIKI_ACCENT=nenhum)
  const LANG = process.env.KIKI_LANG, GEN = process.env.KIKI_GENDER, ACC = process.env.KIKI_ACCENT;
  if (!LANG || !GEN || !ACC) throw new Error('defina KIKI_LANG, KIKI_GENDER (Male|Female) e KIKI_ACCENT (código ou nenhum): idioma/sotaque/gênero nunca em automático');
  const optIdioma = page.locator('.clone-language-selector button').filter({ hasText: new RegExp(LANG + '.*\\([a-z]{2,3}\\)', 'i') });
  if (!(await optIdioma.first().isVisible().catch(() => false))) await page.locator('.clone-language-selector button').first().click({ force: true });
  await optIdioma.first().waitFor({ state: 'visible', timeout: 10000 });
  await optIdioma.first().click({ force: true }); await page.waitForTimeout(800);
  const idiomaAtual = await page.locator('.clone-language-selector button').first().innerText().catch(() => '');
  if (!new RegExp(LANG, 'i').test(idiomaAtual)) throw new Error('idioma não ficou em ' + LANG + ' (botão mostra: ' + idiomaAtual.trim() + ')');
  console.log('idioma =', idiomaAtual.trim());
  // selects visíveis: gênero (Male/Female) e sotaque (lista de países)
  const sels = await page.evaluate(() => [...document.querySelectorAll('select')].map((s, i) => ({ i, vis: s.getBoundingClientRect().width > 0, vals: [...s.options].map(o => o.value) })).filter(s => s.vis));
  const sg = sels.find(s => s.vals.includes('Male'));
  if (!sg) throw new Error('select de gênero não achado');
  await page.locator('select').nth(sg.i).selectOption(GEN); console.log('gênero =', GEN);
  const sa = sels.find(s => s !== sg && s.vals.includes('auto') && s.vals.length > 2);
  if (sa) {
    if (!ACC || ACC === 'nenhum') throw new Error('este idioma tem lista de sotaque regional: defina KIKI_ACCENT=<código> (ex. AR)');
    await page.locator('select').nth(sa.i).selectOption(ACC); console.log('sotaque =', ACC);
  } else console.log('sotaque: este idioma não tem lista regional (voz da amostra define)');
  await page.evaluate((t) => {
    const ta = [...document.querySelectorAll('textarea')].find(x => x.getBoundingClientRect().width > 0);
    ta.focus();
    Object.getOwnPropertyDescriptor(HTMLTextAreaElement.prototype, 'value').set.call(ta, t);
    ta.dispatchEvent(new Event('input', { bubbles: true }));
  }, texto);
  const cb = page.locator('#terms-checkbox').first();
  if (!(await cb.isChecked())) await cb.check({ force: true });
  const dl = page.getByRole('button', { name: /^Download$/ });
  const primeiro = () => page.evaluate(() => { const b = [...document.querySelectorAll('button')].find(x => /^Download$/.test(x.innerText.trim())); let c = b; for (let k = 0; k < 6 && c; k++, c = c.parentElement) if (/Expira em/.test(c.innerText)) return c.innerText.replace(/\s+/g, ' '); return ''; });
  const antes = await primeiro();
  // 🔒 NUNCA GERAR EM DOBRO (regra de 13/12/2026): se o resultado mais novo da lista JÁ é deste texto/modelo, baixa esse e NÃO clica em «Clonar Voz Agora»
  // (gasta crédito e cria 2º resultado). Regerar de propósito = KIKI_REGERAR=1.
  const iniPre = texto.replace(/\s+/g, ' ').slice(0, 18);
  if (!process.env.KIKI_REGERAR && antes && antes.includes(iniPre) && antes.includes('Kiki ' + modelo)) {
    console.log('resultado deste texto JÁ está no topo da lista: baixando sem gerar de novo (KIKI_REGERAR=1 força nova geração)');
    const [d0] = await Promise.all([page.waitForEvent('download', { timeout: 20000 }), dl.first().click()]);
    await d0.saveAs(out); console.log('ok', out); await b.close(); return;
  }
  const btn = page.getByRole('button', { name: /Clonar Voz Agora/ }).first();
  await btn.scrollIntoViewIfNeeded(); await btn.click({ force: true, timeout: 10000 }).catch(() => btn.evaluate(e => e.click()));
  for (let i = 0; i < 80; i++) {  // 'let i' é reiniciado após o captcha                       // até ~4 min
    await page.waitForTimeout(3000);
    const pular = page.getByRole('button', { name: /Pular, continuar com o modelo atual/ }).first();
    if (await pular.isVisible().catch(() => false)) { await pular.click(); console.log('pulou oferta de todos os modelos'); }
    if (await page.getByText(/Verificação de Segurança/).first().isVisible().catch(() => false)) {
      console.log('CAPTCHA: aguardando a pessoa resolver na janela do KikiVoice (quebra-cabeça + OK - Continuar Clonagem)');
      for (let w = 0; w < 300 && (await page.getByText(/Verificação de Segurança/).first().isVisible().catch(() => false)); w++) await page.waitForTimeout(3000);
      i = 0;
    }
    const agora = await primeiro();
    const ini = texto.replace(/\s+/g, ' ').slice(0, 22);
    if (agora && agora.includes(ini.slice(0, 18)) && agora.includes('Kiki ' + modelo) && !(antes || '').includes(ini.slice(0, 18))) break;
    if (i === 79) throw new Error('sem resultado DETECTADO. NÃO rode de novo: o áudio pode já estar na lista (gera crédito e duplica). Abra a página, confira «Meus resultados» e rode este mesmo comando outra vez só se a lista estiver sem o texto; se ele estiver lá, o próprio script baixa sem gerar.');
  }
  await page.waitForTimeout(1500);
  const [d] = await Promise.all([page.waitForEvent('download', { timeout: 20000 }), dl.first().click()]);
  await d.saveAs(out); console.log('ok', out);
  await b.close();
})().catch(e => { console.error('ERR', e.message.slice(0, 300)); process.exit(1); });
