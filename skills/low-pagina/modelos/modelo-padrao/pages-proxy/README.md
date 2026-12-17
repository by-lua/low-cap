# Porta Cloudflare Pages — página hospedada na borda + dinâmico no Coolify

**Modelo padrão da casa (regra de 29/11/2026):** toda oferta nova hospeda a **página de vendas, as páginas
legais e os assets** como **asset estático do Cloudflare Pages** (borda) e deixa **só o dinâmico** na origem
Coolify — `/painel`, `/api`, `/offre-app`, `/app`, `/Produto Exemplo`, webhooks e qualquer rota fora dos assets.
O `_worker.js` serve o HTML do binding `ASSETS` e repassa o resto para `{{ORIGEM_HOST}}`.

**Por quê:** na oferta piloto o HTML atravessava Cloudflare → Alemanha (TTFB ~0,6 s, picos de 2–3 s).
Hospedado na borda caiu para ~0,15 s, sem picos, nos dois domínios. Prova: `OFERTAS/<slug>/_qa/2026-11-28-hospedar-cloudflare/PROVA.md`.

## O que esta pasta entrega

| Arquivo | O que é |
|---|---|
| `_worker.js` | worker genérico: assets do Pages por lista (`HTML_PATHS` + `STATIC_PREFIXES`), dinâmico por `DYNAMIC_ROUTES` + fallback pra origem; mídia com `Range/206` sem compressão |
| `publicar-estatico.sh` | publica o HEAD do repo no Pages, **falha antes do deploy** se o HTML do Pages divergir da origem; guarda o deployment anterior para rollback |
| `public/` | cópia do último bundle publicado (gerada pelo script) |

Dados reais (domínio da origem, projeto e conta Cloudflare, token) moram na oferta e em `_memoria/` —
**nunca** neste molde. Regra (12/11/2026).

## Placeholders a trocar ao copiar para `OFERTAS/<slug>/pages-proxy/`

| Placeholder | O que é | Onde mora o valor real |
|---|---|---|
| `{{ORIGEM_HOST}}` | URL da origem Coolify da oferta | `CLAUDE.md`/`STATUS.md` da oferta · `_memoria/empresa.md` |
| `{{ROTAS_DINAMICAS}}` | rotas que ficam no servidor, ex.: `"/painel","/api","/offre-app","/app","/Produto Exemplo"` | rotas do `site/server/` da oferta |
| `{{CAMINHOS_HTML}}` | HTML servido do Pages, ex.: `"/","/index.html","/mentions-legales.html",…` | páginas do `site/` |
| `{{PREFIXOS_ESTATICOS}}` | prefixos de assets, ex.: `"/img/"` | pastas do `site/` |
| `{{PROJETO_PAGES}}` | nome do projeto Cloudflare Pages | `_memoria/empresa.md` |
| `{{ARQUIVOS_HTML}}` | mesmos HTMLs, sem barras, ex.: `index.html mentions-legales.html …` | páginas do `site/` |
| `{{DIRETORIOS_ESTATICOS}}` | pastas enviadas junto, ex.: `img` | pastas do `site/` |
| `{{ARQUIVO_CREDENCIAIS}}` | arquivo com `CLOUDFLARE_PAGES_TOKEN`, ex.: `$HOME/.claude/<COFRE-DE-CREDENCIAIS>` | máquina da pessoa (fora do repo) |
| `{{CONTA_CLOUDFLARE}}` | ID da conta Cloudflare | `_memoria/empresa.md` |

Worker só de proxy (página ainda no Coolify): deixe `HTML_PATHS`, `STATIC_PREFIXES` e `DYNAMIC_ROUTES`
vazios (`[]`) — aí tudo vai para a origem, como a porta antiga.

## Passo a passo da oferta nova

1. A pasta `pages-proxy/` já sai copiada do modelo (o `low-pagina` entrega assim). Troque os placeholders.
2. **Investigue antes de publicar se o servidor altera o HTML por visita** (injeta UUID/UTM/cookie/idioma/
   preço/pixel/nonce/variante?). Se altera, **mantenha a página dinâmica** ou trate no worker — nunca sirva
   um HTML que deveria ser personalizado como asset fixo.
3. Mudou a página: commit/push em `site/` → espere o deploy do Coolify → `pages-proxy/publicar-estatico.sh preview`
   → **teste o preview** (HTML idêntico, `/painel`, `/api`, webhook, vídeo com `Range`) → `production`.
4. **Rollback guardado e testado:** o script imprime o ID do deployment anterior. Teste o `cf pages projects
   deployments rollback <ID>` uma vez antes de confiar nele.
5. **Regra dura:** mudou a página = publicar no **Coolify E** na **Cloudflare via script**. Publicar só num
   dos dois deixa versões divergentes (o script aborta de propósito quando o HTML do Pages ≠ origem).

## Prova obrigatória depois de publicar

```bash
# HTML do Pages idêntico ao da origem (o próprio script já compara antes e depois)
curl -fsS -H 'Accept-Encoding: identity' <URL_DO_PREVIEW>/ | cmp - <BUILD>/index.html

# rota dinâmica ainda na origem
curl -sI <URL_DO_PREVIEW>/painel | head -1        # 200 ou 401 conforme a rota

# mídia com Range de verdade
curl -sI -H 'Accept-Encoding: gzip' -H 'Range: bytes=0-1023' '<URL_DO_MP4>?v=<novo>' \
  | grep -iE 'HTTP/|content-range|content-length|content-encoding'
# esperado: 206 · content-range: bytes 0-1023/<total> · content-length: 1024 · SEM content-encoding
```

Depois, **prove o play no domínio público** (desktop e celular), não só o `curl`: `readyState ≥ 2`,
`currentTime` andando, `error === null`, request `206` no MP4; print em `_qa/`.

## Mídia — por que este worker existe

O worker antigo pedia o MP4 sem forçar `Accept-Encoding`; a origem (nginx) respondia `content-encoding: gzip`,
o worker copiava esse header e **remontava** o 206 a partir do buffer já descomprimido. O Cloudflare
recomprimia o corpo, sumia o `Content-Length` e o `<video>` morria (`ERR_CONTENT_DECODING_FAILED` /
`MediaError 4`, `readyState 0`). O worker atual pede `identity`, repassa 206/416 intactos, remove
`content-encoding`/`transfer-encoding` e só fatia quando a origem ignora `Range`.

Detalhe completo: `_skills/low-pagina/references/LOOPS-E-CARGA-PROGRESSIVA.md` § 5.
