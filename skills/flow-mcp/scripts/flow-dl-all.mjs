const D = process.env.HOME + '/.local/share/google-flow-mcp/dist/';
import fs from 'node:fs';
const { loadConfig } = await import(D + 'config.js');
const { BrowserSession } = await import(D + 'browser/session.js');
const { createLogger } = await import(D + 'lib/logger.js');
const { mediaTiles, tileUrl, tryDownload } = await import(D + 'flow/media.js');
const config = { ...loadConfig(), logLevel: 'info' };
const log = createLogger({ level: 'info', dir: config.stateDir + '/logs' });
const session = new BrowserSession(config, log);
const page = await session.ensureConnected();
await page.goto(process.env.FLOW_PROJECT_URL, { waitUntil: 'domcontentloaded' });
await new Promise(r => setTimeout(r, 7000));
await page.reload({ waitUntil: 'domcontentloaded' }); await new Promise(r => setTimeout(r, 6000));
const out = process.argv[2]; fs.mkdirSync(out, { recursive: true });
const tiles = (await mediaTiles(page)).filter(t => t.kind === 'video');
console.log('videos no projeto:', tiles.length);
let i = 0;
for (const t of tiles) {
  i++;
  const r = await tryDownload(session.getContext(), tileUrl(t), 'video', out, 'n' + i);
  console.log(i, JSON.stringify(t.title), r.outcome, r.outcome === 'ok' ? r.file.path.split('/').pop() : r.reason);
}
process.exit(0);
