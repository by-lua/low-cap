// Grava a tela do painel ES (agenda) rolando, 1080x1920. Uso: node gravar-painel.cjs <saida-dir> [modulo]
// Painel local: node ../../trabalho/painel-dev-server.mjs (porta 8765; login mock teste*).
const { execSync } = require('child_process'); const fs = require('fs'); const path = require('path');
const { chromium } = require(execSync('npm root -g').toString().trim() + '/playwright-core');
const out = process.argv[2]; const mod = process.argv[3] || 'agenda-magica';
(async () => {
  const exe = process.env.CHROMIUM_PATH || ['/usr/bin/chromium','/usr/bin/google-chrome-stable','/usr/bin/google-chrome'].find(p => fs.existsSync(p));
  const b = await chromium.launch({ executablePath: exe });
  const ctx = await b.newContext({ viewport: { width: 1080, height: 1920 }, recordVideo: { dir: out, size: { width: 1080, height: 1920 } } });
  const T0 = Date.now(); const p = await ctx.newPage();
  await p.goto('http://localhost:8765/painel/'); await p.addStyleTag({ content: 'html{zoom:2}' });
  await p.fill('#email', 'teste-gravacao@ejemplo.com'); await p.keyboard.press('Enter'); await p.waitForTimeout(1500);
  await p.click('#modal-box button:has-text("Hemisferio Norte")'); await p.waitForTimeout(1200);
  await p.click('.card[data-module="' + mod + '"]'); await p.waitForTimeout(1200);
  await p.screenshot({ path: path.join(out, '_reader.png') });
  fs.writeFileSync(path.join(out, 'inicio-rolagem.txt'), String((Date.now() - T0) / 1000));
  // rolagem suave e continua (movimento sempre, nada parado)
  await p.evaluate(async () => { const t0 = performance.now(); const dur = 9000; const max = Math.min(document.documentElement.scrollHeight - innerHeight, 5200);
    await new Promise(r => { function f(n){ const k = Math.min(1, (n - t0) / dur); window.scrollTo(0, max * (k < .5 ? 2*k*k : 1 - Math.pow(-2*k + 2, 2)/2)); k < 1 ? requestAnimationFrame(f) : r(); } requestAnimationFrame(f); }); });
  await p.waitForTimeout(300); await ctx.close(); await b.close();
  const v = fs.readdirSync(out).find(f => f.endsWith('.webm')); console.log('video:', v);
})();
