// Baixa TODOS os vídeos do projeto em "1080p Aprimorada" (nitidez bem melhor que o 720p original), pulando os já baixados.
// uso: FLOW_CDP_PORT=<porta> FLOW_PROJECT_URL=https://flow.google.com/u/<N>/project/<ID> node flow-dl-1080.cjs <pasta-saida> [id-da-mídia ...]
// Saída: <pasta>/<id-da-mídia>.mp4 (o id está na URL /edit/<id>). Sem ids = todos os vídeos da grade. ~45 s por clipe.
const { chromium } = require(process.env.HOME + '/.local/share/google-flow-mcp/node_modules/playwright-core');
const fs = require('fs');
(async () => {
  const [dir, ...only] = process.argv.slice(2);
  fs.mkdirSync(dir, { recursive: true });
  const b = await chromium.connectOverCDP('http://127.0.0.1:' + (process.env.FLOW_CDP_PORT || '9316'));
  const ctx = b.contexts()[0];
  const page = await ctx.newPage(); await page.setViewportSize({ width: 1920, height: 993 }).catch(() => {}); // sem isso a grade sai com miniaturas à esquerda de 200 px e o script acha 0 tiles (22/11/2026)
  const proj = process.env.FLOW_PROJECT_URL;
  await page.goto(proj, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(7000);
  const tiles = () => page.evaluate(() => [...document.querySelectorAll('img')].filter(i => { const r = i.getBoundingClientRect(); return r.width > 60 && r.height > 100 && r.left > 100; }).length);
  await page.waitForTimeout(1000);
  const total = await tiles();
  console.log('tiles na grade:', total);
  let n = 0;
  for (let i = 0; i < total; i++) {
    try {
      if (i > 0) { await page.goto(proj, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(6500); }
      await page.evaluate((k) => { const l = [...document.querySelectorAll('img')].filter(x => { const r = x.getBoundingClientRect(); return r.width > 60 && r.height > 100 && r.left > 100; }); l[k].click(); }, i);
      await page.waitForTimeout(4500);
      const id = (page.url().split('/edit/')[1] || '').split(/[?#]/)[0];
      if (!id) { console.log('tile', i, 'não abriu'); continue; }
      if (only.length && !only.includes(id)) continue;
      const out = `${dir}/${id}.mp4`;
      if (fs.existsSync(out)) continue;
      if (!(await page.evaluate(() => document.body.innerText.includes('play_arrow')))) { console.log('imagem, pulei', i, id); continue; }
      await page.evaluate(() => [...document.querySelectorAll('button')].find(x => x.innerText.trim() === 'download').click());
      await page.waitForTimeout(1200);
      const [d] = await Promise.all([page.waitForEvent('download', { timeout: 240000 }), page.getByText('1080p', { exact: true }).first().click()]);
      await d.saveAs(out); n++; console.log('ok', i, id);
    } catch (e) { console.log('ERRO tile', i, e.message.slice(0, 120)); }
    await page.waitForTimeout(2000);
  }
  console.log('baixados agora:', n);
  await page.close(); await b.close();
})().catch(e => { console.error('ERR', e.message.slice(0, 300)); process.exit(1); });
