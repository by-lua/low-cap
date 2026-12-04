const { execSync } = require('child_process'); const fs = require('fs');
const { chromium } = require(execSync('npm root -g').toString().trim() + '/playwright-core');
const js = fs.readFileSync(process.argv[2], 'utf8'); const url = process.argv[3];
(async () => {
  const exe = process.env.CHROMIUM_PATH || ['/usr/bin/chromium','/usr/bin/google-chrome-stable','/usr/bin/google-chrome','/usr/bin/chromium-browser'].find(p => fs.existsSync(p));
  const b = await chromium.launch({ executablePath: exe });
  for (const [w,h] of [[360,740],[375,667],[390,844],[1366,768],[1920,1080]]) {
    const p = await b.newPage({ viewport: { width: w, height: h } }); await p.goto(url, { waitUntil: 'load' }); await p.waitForTimeout(2500);
    const r = JSON.parse(await p.evaluate(js)); console.log(r.viewport, r.ok ? 'ok' : 'PROBLEMAS: ' + JSON.stringify(r.problemas)); await p.close();
  }
  await b.close();
})();
