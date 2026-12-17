// MOLDE — porta Cloudflare Pages que HOSPEDA a página na borda (binding ASSETS)
// e repassa SÓ o dinâmico para a origem (Coolify/outro host).
//
// Modelo de hospedagem da casa (regra de 29/11/2026):
//   - HTML, páginas legais e assets (ex.: img/) saem do Pages (borda) → TTFB ~0,15 s.
//   - Tudo o mais (/painel, /api, /offre-app, /app, /Produto Exemplo, webhooks…) vai para ORIGIN.
//   - Rota em DYNAMIC_ROUTES sempre vai para a origem, mesmo que caia num prefixo estático.
//
// COMO USAR: copie para `OFERTAS/<slug>/pages-proxy/_worker.js` e troque só os
// {{PLACEHOLDERS}}. Domínio da origem, projeto e conta Cloudflare moram na oferta
// e em `_memoria/` — NUNCA neste molde.
//
// REGRA DE MÍDIA (aprendida 20/11/2026 — vídeo que baixa mas não toca):
//   1. Peça a origem com `Accept-Encoding: identity` para mídia. Se a origem manda
//      `content-encoding: gzip` no MP4, o Worker acaba devolvendo 206 comprimido.
//   2. NUNCA remonte o corpo do 206: repasse corpo e headers da origem
//      (ela já manda Content-Range/Content-Length/206 corretos).
//   3. Sempre remova `content-encoding` da resposta de mídia e marque o cache com
//      `no-transform`. Content-Length só existe se ninguém recomprimir o corpo.
//   4. Exceção: se a origem responder 200 mesmo com `Range`, fatie aqui — mas com o
//      corpo cru (sem content-encoding) e HEAD sem corpo.
// O sintoma do defeito: `curl -H 'Range: bytes=0-1023'` devolve 206 com
// `content-encoding: gzip` e sem `content-length`; o Chrome dá
// `ERR_CONTENT_DECODING_FAILED` / `MediaError 4` e o <video> não toca.
const ORIGIN = "{{ORIGEM_HOST}}";

// Rotas que continuam no servidor. Ex.: ["/painel","/api","/offre-app","/app","/Produto Exemplo"].
const DYNAMIC_ROUTES = [{{ROTAS_DINAMICAS}}];
// Páginas HTML servidas como asset do Pages. Ex.: ["/","/index.html","/mentions-legales.html"].
const HTML_PATHS = new Set([{{CAMINHOS_HTML}}]);
// Prefixos estáticos servidos do Pages. Ex.: ["/img/"].
const STATIC_PREFIXES = [{{PREFIXOS_ESTATICOS}}];

const MEDIA_PATH = /\.(mp4|m4v|webm|ogv|ogg|mov|m4a|mp3|wav|flac)$/i;
const MEDIA_TYPE = /^(video|audio)\//i;
const RANGE_RE = /^bytes=(\d*)-(\d*)$/;

// Rota dinâmica -> origem. Casa exata ou prefixo de pasta.
function isDynamic(pathname) {
  return DYNAMIC_ROUTES.some((route) => {
    const r = String(route).replace(/\/$/, "");
    return pathname === r || pathname.startsWith(r + "/");
  });
}

// Rota servida como asset do Pages (HTML conhecido ou prefixo de estático).
function isStaticAsset(pathname) {
  return HTML_PATHS.has(pathname) || STATIC_PREFIXES.some((p) => pathname.startsWith(p));
}

async function staticAsset(request, env, pathname) {
  const media = MEDIA_PATH.test(pathname);
  const headers = new Headers(request.headers);
  if (media) headers.set("Accept-Encoding", "identity");
  const assetUrl = new URL(request.url);
  // Pages redireciona *.html para URL sem extensão. Buscamos o nome canônico
  // internamente para manter os links públicos existentes em 200, sem salto extra.
  if (pathname === "/index.html") assetUrl.pathname = "/";
  else if (HTML_PATHS.has(pathname) && pathname.endsWith(".html")) assetUrl.pathname = pathname.slice(0, -5);
  const asset = await env.ASSETS.fetch(new Request(assetUrl, { method: request.method, headers }));
  const out = new Response(asset.body, asset);
  out.headers.set("Cache-Control", HTML_PATHS.has(pathname)
    ? "public, max-age=0, must-revalidate"
    : "public, max-age=31536000, immutable");
  if (media) {
    out.headers.set("Accept-Ranges", "bytes");
    out.headers.delete("Content-Encoding");
    out.headers.set("Cache-Control", "public, max-age=31536000, immutable, no-transform");
    // O binding ASSETS pode devolver 200 ao pedido Range. Fatia aqui para
    // preservar 206, Content-Range e os bytes crus.
    if (asset.status === 200 && (request.headers.has("Range") || request.method === "HEAD")) {
      return sliceMedia(request, out);
    }
  }
  return out;
}

// Headers de mídia: presos ao Range e sem nenhuma codificação de transporte.
function mediaHeaders(from, extra) {
  const h = new Headers(from);
  h.set("Accept-Ranges", "bytes");
  h.delete("Content-Encoding");
  h.delete("Transfer-Encoding");
  const cc = h.get("Cache-Control");
  if (cc && !/no-transform/i.test(cc)) h.set("Cache-Control", `${cc}, no-transform`);
  if (extra) for (const [k, v] of Object.entries(extra)) h.set(k, v);
  return h;
}

// Fallback: a origem respondeu 200 mesmo com Range (cache/edge que ignora Range).
// Fatia aqui — mas devolve o corpo cru, sem content-encoding, e HEAD sem corpo.
async function sliceMedia(request, res) {
  const buf = await res.arrayBuffer();
  const bytes = new Uint8Array(buf);
  const size = bytes.byteLength || Number(res.headers.get("Content-Length")) || 0;
  const range = RANGE_RE.exec(request.headers.get("Range") || "");
  const wantsRange = range && (range[1] || range[2]) && size > 0;

  if (!wantsRange) {
    return new Response(request.method === "HEAD" ? null : bytes, {
      status: 200,
      headers: mediaHeaders(res.headers, size ? { "Content-Length": String(size) } : null),
    });
  }

  let ini = range[1] ? Number(range[1]) : size - Number(range[2]);
  let fim = range[1] && range[2] ? Number(range[2]) : size - 1;
  if (ini < 0) ini = 0;
  if (fim >= size) fim = size - 1;
  if (ini >= size || ini > fim) {
    return new Response(null, {
      status: 416,
      headers: mediaHeaders(res.headers, { "Content-Range": `bytes */${size}`, "Content-Length": "0" }),
    });
  }
  return new Response(request.method === "HEAD" ? null : bytes.slice(ini, fim + 1), {
    status: 206,
    headers: mediaHeaders(res.headers, {
      "Content-Range": `bytes ${ini}-${fim}/${size}`,
      "Content-Length": String(fim - ini + 1),
    }),
  });
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    const method = request.method;

    // Estático do Pages: HTML conhecido ou prefixo de assets, fora das rotas dinâmicas.
    if (["GET", "HEAD"].includes(method) && !isDynamic(url.pathname) && isStaticAsset(url.pathname)) {
      return staticAsset(request, env, url.pathname);
    }

    // Dinâmico: vai para a origem.
    const target = new URL(url.pathname + url.search, ORIGIN);
    const headers = new Headers(request.headers);
    headers.set("X-Forwarded-Host", url.host);
    headers.set("X-Forwarded-Proto", "https");
    // Mídia: pede bytes crus à origem (sem gzip/br). Sem isto o nginx do Coolify
    // manda content-encoding: gzip no MP4 e o 206 sai comprimido.
    const media = MEDIA_PATH.test(url.pathname) || request.headers.has("Range");
    if (media) headers.set("Accept-Encoding", "identity");

    const init = { method, headers, redirect: "manual" };
    if (!["GET", "HEAD"].includes(method)) init.body = request.body;
    const res = await fetch(target, init);

    const contentType = res.headers.get("Content-Type") || "";
    if (MEDIA_PATH.test(url.pathname) || MEDIA_TYPE.test(contentType)) {
      // Origem já respondeu 206/416: repassa corpo e headers intactos, sem remontar nada.
      if (res.status === 206 || res.status === 416) {
        const h = mediaHeaders(res.headers, res.status === 416 ? { "Content-Length": "0" } : null);
        return new Response(res.status === 416 ? null : res.body, { status: res.status, statusText: res.statusText, headers: h });
      }
      if (res.status === 200 && (request.headers.has("Range") || method === "HEAD")) {
        return sliceMedia(request, res);
      }
      return new Response(res.body, { status: res.status, statusText: res.statusText, headers: mediaHeaders(res.headers) });
    }

    const out = new Response(res.body, res);
    const loc = out.headers.get("Location");
    if (loc && loc.startsWith(ORIGIN)) out.headers.set("Location", loc.replace(ORIGIN, url.origin));
    return out;
  },
};
