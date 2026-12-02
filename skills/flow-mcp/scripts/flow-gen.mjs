// teste do MCP patcheado sem reiniciar o servidor: node flow-mcp-test.mjs <prompt.txt> <img.jpg> <outdir> [send]
import fs from 'node:fs';
const D = process.env.HOME + '/.local/share/google-flow-mcp/dist/';
const { loadConfig } = await import(D + 'config.js');
const { BrowserSession } = await import(D + 'browser/session.js');
const { JobStore } = await import(D + 'flow/jobs.js');
const { createLogger } = await import(D + 'lib/logger.js');
const { Mutex } = await import(D + 'lib/mutex.js');
const { generateMedia } = await import(D + 'flow/composer.js');
const config = { ...loadConfig(), logLevel: 'info' };
const log = createLogger({ level: 'info', dir: config.stateDir + '/logs' });
const ctx = { config, log, session: new BrowserSession(config, log), jobs: new JobStore(config.stateDir + '/jobs'), lock: new Mutex() };
const [pf, img, out, send] = process.argv.slice(2);
// abas (regra de 13/11/2026: « abre uma guia nova a cada vídeo e não fecha as anteriores »): antes de abrir a nossa, fecha as abas de Flow
// que sobraram de envios anteriores (um gerador por vez na conta, então nenhuma delas está em uso); ao sair, fecha a nossa.
const port = process.env.FLOW_MCP_CDP_PORT || process.env.FLOW_CDP_PORT || '9316';
try {
  const tabs = (await (await fetch(`http://127.0.0.1:${port}/json/list`)).json()).filter(x => x.type === 'page' && /flow\.google\.com|labs\.google/.test(x.url));
  // deixa 1 aba para o Chrome não fechar a janela; fecha o resto
  for (const x of tabs.slice(1)) await fetch(`http://127.0.0.1:${port}/json/close/${x.id}`);
  if (tabs.length > 1) console.error(`fechei ${tabs.length - 1} aba(s) antiga(s) do Flow`);
} catch (e) { console.error('não consegui listar abas:', e.message); }
const fechar = async () => { try { await ctx.session.close(); } catch {} };
process.on('SIGTERM', async () => { await fechar(); process.exit(143); });
const r = await generateMedia(ctx, { kind: 'video', prompt: fs.readFileSync(pf, 'utf8').trim().replace(/\s*\n+\s*/g, ' '), /* UMA linha só: Enter no composer = enviar (erro real 18/11/2026: o pedido saiu em pedaços, 1ª linha com imagem sem a fala, resto sem imagem) */ model: 'omni-flash', ratio: '9:16', duration: Number(process.env.DURATION ?? 8), count: 1,
  referenceImages: [img], projectUrl: (process.env.FLOW_PROJECT_URL || (()=>{throw new Error('defina FLOW_PROJECT_URL (https://flow.google.com/u/N/project/ID)')})()), outputDir: out, autoConfirm: send === 'send', resume: false, jobId: undefined, editMode: false });
console.log(JSON.stringify(r, null, 1));
await fechar();
process.exit(0);
