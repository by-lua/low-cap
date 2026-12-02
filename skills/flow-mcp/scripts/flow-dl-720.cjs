// Baixa UM vídeo do projeto no item "720p Upscaled/Aprimorada" do menu de download (REVOGADO para criativo em 29/11/2026: o 720p do Flow estoura; usar o 360p + upscale local, ctv-edicao/references/UPSCALE-360-NATURAL.md).
// uso: FLOW_CDP_PORT=<porta> FLOW_PROJECT_URL=https://flow.google.com/u/<N>/project/<ID> node flow-dl-720.cjs <saida.mp4> [NEWEST | <prefixo-do-id-em-/edit/>]
// NEWEST (padrão) = o 1º vídeo da grade (o mais recente). Confere por ffprobe depois: tem de dar 720x1280.
const { chromium } = require(process.env.HOME + '/.local/share/google-flow-mcp/node_modules/playwright-core');
(async () => {
  const [out, want = 'NEWEST'] = process.argv.slice(2);
  const b = await chromium.connectOverCDP('http://127.0.0.1:' + (process.env.FLOW_CDP_PORT || '9316'));
  const page = await b.contexts()[0].newPage(); await page.setViewportSize({ width: 1920, height: 993 }).catch(() => {});
  const proj = process.env.FLOW_PROJECT_URL;
  await page.goto(proj, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(8000);
  const tiles = () => page.evaluate(() => [...document.querySelectorAll('img')].filter(i => { const r = i.getBoundingClientRect(); return r.width > 60 && r.height > 100 && r.left > 100; }).length);
  const n = await tiles();
  let ok = false;
  for (let k = 0; k < n && !ok; k++) {
    if (k > 0) { await page.goto(proj, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(6500); }
    await page.evaluate((i) => { [...document.querySelectorAll('img')].filter(x => { const r = x.getBoundingClientRect(); return r.width > 60 && r.height > 100 && r.left > 100; })[i].click(); }, k);
    await page.waitForTimeout(4500);
    const id = (page.url().split('/edit/')[1] || '').split(/[?#]/)[0];
    if (!id || !(await page.evaluate(() => document.body.innerText.includes('play_arrow')))) continue;
    if (want !== 'NEWEST' && !id.startsWith(want)) continue;
    await page.evaluate(() => [...document.querySelectorAll('button')].find(x => x.innerText.trim() === 'download').click());
    await page.waitForTimeout(1200);
    const [d] = await Promise.all([page.waitForEvent('download', { timeout: 240000 }), page.getByText('720p', { exact: true }).first().click()]);
    await d.saveAs(out); ok = true; console.log('ok', id, out);
  }
  if (!ok) { console.log('NÃO ACHEI o vídeo', want); process.exitCode = 1; }
  await page.close(); await b.close();
})().catch(e => { console.error('ERR', e.message.slice(0, 300)); process.exit(1); });
