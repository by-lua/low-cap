// uso: KIKI_CDP_PORT=<porta> node kiki-trocar-voz.cjs <audio-origem.wav> <trecho-do-nome-da-voz-de-destino> <saida.mp3>
// KikiVoice «Modificador de Voz» (speech-to-speech): troca a voz do áudio de origem pela voz de destino (a amostra do clone já carregada em
// «Minhas Vozes de Destino»), preservando palavras, ritmo, pausas e emoção ⇒ sincronia de boca mantida. Regra 16/11/2026: clipe falado do Flow
// que não é a amostra do clone passa por aqui (ver ctv-edicao/references/VOZ-CLONAGEM.md). Captcha: imprime CAPTCHA e espera a pessoa.
const { chromium } = require(process.env.HOME + '/.local/share/google-flow-mcp/node_modules/playwright-core');
(async () => {
  const [src, alvo, out] = process.argv.slice(2);
  if (!src || !alvo || !out) throw new Error('uso: kiki-trocar-voz.cjs <origem.wav> <nome-da-voz-destino> <saida.mp3>');
  const b = await chromium.connectOverCDP('http://127.0.0.1:' + (process.env.KIKI_CDP_PORT || '9314'));
  const ctx = b.contexts()[0];
  let page = ctx.pages().find(p => /kikivoice/.test(p.url())) || await ctx.newPage();
  if (!/ai-voice-changer/.test(page.url())) { await page.goto('https://kikivoice.ai/ai-voice-changer/br', { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(6000); }
  await page.setViewportSize({ width: 1920, height: 993 }).catch(() => {});
  // 1) voz de destino = amostra do clone
  await page.getByText('Voz de Destino Personalizada', { exact: true }).first().click({ force: true }); await page.waitForTimeout(1500);
  const card = page.locator('div').filter({ hasText: new RegExp(alvo) }).filter({ has: page.locator('button') }).last();
  const usar = card.getByRole('button', { name: /^Usar$/ }).first();
  if (await usar.isVisible().catch(() => false)) { await usar.click(); await page.waitForTimeout(2000); }
  const emUso = await page.locator('div').filter({ hasText: new RegExp(alvo) }).filter({ hasText: /Em Uso/ }).count();
  if (!emUso) throw new Error('voz de destino «' + alvo + '» não ficou Em Uso (amostra expirou? subir de novo na Clonagem)');
  // 2) áudio de origem
  await page.getByText('Carregar Áudio', { exact: true }).last().click({ force: true }); await page.waitForTimeout(1500);
  await page.locator('input[type=file]').first().setInputFiles(src);
  const env = page.getByRole('button', { name: /Enviar Áudio de Origem/ });
  await env.waitFor({ state: 'visible', timeout: 20000 });
  for (let i = 0; i < 30 && (await env.isDisabled()); i++) await page.waitForTimeout(1000);
  await env.click(); await page.waitForTimeout(5000);
  // 3) termos + converter
  const cb = page.locator('#terms-checkbox, input[type=checkbox]').first();
  if (await cb.count() && !(await cb.isChecked())) await cb.check({ force: true });
  const antes = await page.getByRole('button', { name: /^(Download|Baixar)$/ }).count();
  const ini = page.getByRole('button', { name: /Iniciar Convers/ }).first();
  await ini.scrollIntoViewIfNeeded(); await ini.click({ force: true });
  for (let i = 0; i < 120; i++) {
    await page.waitForTimeout(3000);
    if (await page.getByText(/Verificação de Segurança/).first().isVisible().catch(() => false)) {
      console.log('CAPTCHA: aguardando a pessoa resolver na janela do KikiVoice (quebra-cabeça + OK - Continuar)');
      for (let w = 0; w < 300 && (await page.getByText(/Verificação de Segurança/).first().isVisible().catch(() => false)); w++) await page.waitForTimeout(3000);
      i = 0;
    }
    if ((await page.getByRole('button', { name: /^(Download|Baixar)$/ }).count()) > antes) break;
    if (i === 119) throw new Error('sem resultado da conversão');
  }
  await page.waitForTimeout(1500);
  const dl = page.getByRole('button', { name: /^(Download|Baixar)$/ }).first();
  const [d] = await Promise.all([page.waitForEvent('download', { timeout: 30000 }), dl.click()]);
  await d.saveAs(out); console.log('ok', out);
  await b.close();
})().catch(e => { console.error('ERR', e.message.slice(0, 300)); process.exit(1); });
