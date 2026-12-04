// Servidor LOCAL de pré-visualização (não é produção): serve site/ e simula /painel/api.
// Login: "teste*" = tudo liberado; "basico*" = só Básico; outro = Completo. Sem gateway, sem webhook.
import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path'; import { execFile } from 'node:child_process'; import os from 'node:os'; import { fileURLToPath } from 'node:url';
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..', 'site'); const PORT = Number(process.argv[2] || 8765);
const MODS = JSON.parse(fs.readFileSync(path.join(ROOT, 'painel', 'modules.json'), 'utf8'));
const TYPES = { '.html':'text/html; charset=utf-8','.js':'text/javascript','.css':'text/css','.json':'application/json','.webp':'image/webp','.png':'image/png','.jpg':'image/jpeg','.svg':'image/svg+xml','.woff2':'font/woff2','.mp4':'video/mp4','.zip':'application/zip' };
const ownedFor = (email) => { const ids = (t) => MODS.filter(m => t.includes(m.tier)).map(m => m.id);
  if (/^teste/i.test(email)) return { plan:'teste', owned: ids(['basico','completo','extra']) };
  if (/^basico/i.test(email)) return { plan:'basico', owned: ids(['basico']) };
  return { plan:'completo', owned: ids(['basico','completo']) }; };
const send = (res, code, body, type='application/json', extra={}) => { res.writeHead(code, { 'content-type': type, 'cache-control': 'no-cache', ...extra }); res.end(body); };
http.createServer((req, res) => {
  const u = new URL(req.url, 'http://x'); let p = decodeURIComponent(u.pathname);
  if (p === '/painel/api/login' && req.method === 'POST') { let b=''; req.on('data', d => b+=d); req.on('end', () => { try { const e = JSON.parse(b).email || ''; if (!/.+@.+\..+/.test(e)) return send(res,400,'{"ok":false}'); send(res,200,JSON.stringify({ ok:true, email:e, ...ownedFor(e) })); } catch { send(res,400,'{"ok":false}'); } }); return; }
  const mp = p.match(/^\/painel\/api\/modulo-pdf\/([a-z0-9-]+)$/);
  if (mp) { const m = MODS.find(x => x.id === mp[1]); if (!m) return send(res,404,'{}'); const ed = u.searchParams.get('ed') === 'sur' ? 'sur' : 'norte';
    if (req.method === 'HEAD') return send(res,200,'','application/pdf');
    const out = path.join(os.tmpdir(), `cm-${m.id}-${ed}.pdf`);
    execFile('python3', [path.join(ROOT,'..','trabalho','pdf-modulo.py'), path.join(ROOT,'painel'), m.id, ed, out], (err) => { if (err) return send(res,500,'{}'); const buf = fs.readFileSync(out);
      send(res,200,buf,'application/pdf',{ 'content-disposition': `attachment; filename*=UTF-8''${encodeURIComponent(m.title)}.pdf` }); }); return; }
  if (p.endsWith('/')) p += 'index.html'; if (p === '/painel') { res.writeHead(302,{location:'/painel/'}); return res.end(); }
  const f = path.join(ROOT, p); if (!f.startsWith(ROOT) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) return send(res,404,'not found','text/plain');
  send(res,200,fs.readFileSync(f), TYPES[path.extname(f)] || 'application/octet-stream');
}).listen(PORT, '127.0.0.1', () => console.log('preview em http://127.0.0.1:' + PORT));
