// uso: KIKI_CDP_PORT=<porta> node kiki-subir-amostra.cjs <amostra.wav> <nome-claro>
// KikiVoice «Clonagem de Voz»: Carregar Áudio -> sobe a amostra -> dá o nome -> Próximo Passo -> confere «Em Uso». Obrigatório antes de kiki-gerar.cjs / kiki-trocar-voz.cjs (VOZ-CLONAGEM.md).
const { chromium } = require(process.env.HOME + '/.local/share/google-flow-mcp/node_modules/playwright-core');
(async () => {
  const [arq, nome] = process.argv.slice(2);
  if (!arq || !nome) throw new Error('uso: kiki-subir-amostra.cjs <amostra.wav> <nome-claro>');
  const b = await chromium.connectOverCDP('http://127.0.0.1:' + (process.env.KIKI_CDP_PORT || '9314'));
  const ctx = b.contexts()[0];
  let page = ctx.pages().find(p => /kikivoice/.test(p.url())) || await ctx.newPage();
  if (!/ai-voice-cloning/.test(page.url())) { await page.goto('https://kikivoice.ai/ai-voice-cloning/br', { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(6000); }
  await page.setViewportSize({ width: 1920, height: 993 }).catch(() => {});
  await page.getByText('Carregar Áudio', { exact: true }).last().click({ force: true }); await page.waitForTimeout(1500);
  await page.locator('input[type=file]').first().setInputFiles(arq);
  await page.waitForTimeout(3000);
  console.log('APOS UPLOAD:', (await page.evaluate(() => document.body.innerText.replace(/\n+/g, ' | '))).slice(0, 900));
  const campo = page.locator('input[type=text]:visible, input:not([type]):visible').first();
  if (await campo.count()) { await campo.fill(nome).catch(() => {}); }
  const prox = page.getByRole('button', { name: /Próximo Passo/ }).first();
  if (await prox.isVisible().catch(() => false)) { await prox.click(); await page.waitForTimeout(4000); }
  const emUso = await page.locator('div').filter({ hasText: new RegExp(nome) }).filter({ hasText: /Em Uso/ }).count();
  console.log(emUso ? 'EM USO: ' + nome : 'NAO ficou Em Uso: conferir a tela');
  await b.close();
})().catch(e => { console.error('ERRO', e.message); process.exit(1); });
