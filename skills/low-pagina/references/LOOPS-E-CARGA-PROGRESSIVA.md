# Loops animados e carregamento progressivo da 1ª dobra — padrão de toda oferta

> **Regra fixa (regra de 20/11/2026) — página com vídeo ou loop.** Se a página usa vídeo/loop, TUDO aqui é
> obrigatório, não sugestão. A página não é dada por pronta nem publicada sem passar no portão de QA do fim
> deste arquivo. Referência interna (implementação e números): `OFERTAS/<slug>/MAPA.md` e `STATUS.md` da
> oferta piloto, linhas de 20/11/2026.
>
> Snippets abaixo são genéricos de propósito: nenhuma marca, domínio, cor da casa, ID de pixel ou dado da
> empresa. Onde o dado real for necessário, ele vem do arquivo local da oferta.

**A trava de rolagem de 5 s foi substituída em 20/11/2026 pelo carregamento progressivo.** Não existe mais
bloqueio de scroll em nenhuma página. A 1ª dobra carrega sozinha primeiro; o resto entra quando ela termina
(teto de segurança em conexão lenta) **ou** quando a pessoa rola antes — o que vier primeiro.

## 1. Carregamento progressivo (sem trava de scroll)

- **Rolagem livre desde o 1º segundo.** Nada de `overflow:hidden`, `preventDefault` em `wheel`/`touchmove`,
  classe `locked` no `<html>` ou `sessionStorage` de trava.
- **1ª dobra primeiro:** hero (headline, mockup/loop) + pôster do hero com prioridade
  (`rel="preload" as="image" fetchpriority="high"` no `<head>`). O loop do hero toca já na 1ª dobra.
- **O resto começa** quando a mídia do hero fica pronta (`loadeddata`/`readyState ≥ 2`) **ou** no primeiro
  sinal de intenção (`wheel`, `touchmove`, `pointerdown`, `scroll`, tecla de rolagem — listeners passivos,
  `once`) — o que vier primeiro.
- **Teto de segurança:** se o hero demorar, o resto começa sozinho em **~3,5 s** em rede boa e **~6 s** em
  rede lenta/3G. Em `saveData`/2G o resto **não** começa sozinho: só no gesto do usuário.
- **Fila controlada:** concorrência **4** em rede boa e **2** em 3G/lenta/`saveData`; prioridade por
  proximidade da viewport (`IntersectionObserver` com `rootMargin` 125 % na boa / 50 % na lenta).
- **Imagens:** `width`/`height` (ou `aspect-ratio` inline) desde o HTML, `loading="lazy"` + `decoding="async"`
  abaixo da dobra, WebP recomprimido. A fila devolve o `src` real em blocos, sem estourar a banda.
- **`prefers-reduced-motion`:** só pôster (hero e abaixo da dobra); loop só no toque/clique do usuário.
- **CLS 0:** o placeholder 1×1 mantém a proporção real (o `aspect-ratio` vem do `width`/`height` do HTML).
- **Pixel e Trackeador intocados.** Nenhum evento novo, nenhum evento a menos. O script só mexe em `<img>`
  lazy, no `<video>` do hero e nos loops abaixo da dobra.
- **Sem tarefas longas:** a fila usa `requestIdleCallback`/`scheduler.postTask` (prioridade background) para
  começar, e o trabalho por imagem é só atribuir `src` — nada de decodificar tudo de uma vez.

Snippet genérico (colar no `<head>`, antes do `</head>`; trocar só o seletor do hero se a página não usar
`#hero-loop`):

```html
<script id="progressive-js">(function(){
  var d=document.documentElement,
      PH='data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7',
      HERO='#hero-loop, #hero-video, #vsl, .hero-media video',
      P=window.__prog={foldTs:null,restTs:null,trigger:null,foldTrigger:null};
  var c=navigator.connection||{}, et=c.effectiveType||'',
      economia=!!(c.saveData||/(^|-)2g$/.test(et)),
      lenta=!!(economia||/^3g$/.test(et)||(c.rtt&&c.rtt>=300)),
      CONC=lenta?2:4,
      MARGIN=lenta?'50% 0px':'125% 0px',
      CAP=lenta?6000:3500;
  var gated=[],queue=[],active=0,restStarted=false,foldDone=false,io=null;
  function mark(n){try{performance.mark(n);}catch(e){}}
  function save(img){
    if(!img||img.tagName!=='IMG'||img.__progSeen)return;
    var s=img.getAttribute('src'); if(!s||/^data:/.test(s))return;
    img.__progSeen=true; img.__progSrc=s; gated.push(img);
    if(!img.hasAttribute('decoding'))img.setAttribute('decoding','async');
    var w=+img.getAttribute('width'), h=+img.getAttribute('height');
    if(w>0&&h>0){try{var ar=getComputedStyle(img).aspectRatio;if(!ar||ar.indexOf('auto')===0)img.style.aspectRatio=w+' / '+h;}catch(e){}}
    img.setAttribute('src',PH);
  }
  function scan(root){
    if(!root||!root.querySelectorAll)return;
    var l=root.querySelectorAll('img[loading="lazy"]'); for(var i=0;i<l.length;i++)save(l[i]);
    if(root.tagName==='IMG'&&root.getAttribute('loading')==='lazy')save(root);
  }
  function whenIdle(fn){
    if(window.scheduler&&scheduler.postTask){try{scheduler.postTask(fn,{priority:'background'}).catch(fn);return;}catch(e){}}
    var r=window.requestIdleCallback; r?r(fn,{timeout:800}):setTimeout(fn,0);
  }
  function pump(){
    while(active<CONC&&queue.length){
      var img=queue.shift();
      if(!img||!img.isConnected||img.__progSrc==null)continue;
      active++; if(active>(P.activeMax||0))P.activeMax=active;
      (function(im,src){
        var done=function(){if(active>0)active--;pump();};
        im.addEventListener('load',done,{once:true});
        im.addEventListener('error',done,{once:true});
        im.setAttribute('loading','eager');
        im.setAttribute('src',src); im.__progSrc=null;
      })(img,img.__progSrc);
    }
  }
  function enqueue(img){
    if(!img||img.__progSrc==null)return;
    if(queue.indexOf(img)<0)queue.push(img);
    pump();
  }
  function observe(){
    scan(document);
    gated.sort(function(a,b){return a.getBoundingClientRect().top-b.getBoundingClientRect().top;});
    if(!('IntersectionObserver' in window)){gated.slice().forEach(enqueue);return;}
    io=new IntersectionObserver(function(es){
      es.forEach(function(e){if(e.isIntersecting){io.unobserve(e.target);enqueue(e.target);}});
    },{rootMargin:MARGIN});
    for(var i=0;i<gated.length;i++){var im=gated[i];if(im.__progSrc!=null&&!im.__progTracked){im.__progTracked=true;io.observe(im);}}
  }
  function rest(why){
    if(restStarted)return; restStarted=true;
    P.restTs=Math.round(performance.now()); P.trigger=why;
    mark('prog:rest');
    try{document.dispatchEvent(new Event('prog:rest'));}catch(e){}
    whenIdle(observe);
  }
  function fold(why){
    if(foldDone)return; foldDone=true;
    P.foldTs=Math.round(performance.now()); P.foldTrigger=why;
    mark('prog:fold-ready');
    if(!economia)rest('fold');
  }
  function watchHero(){
    var v=document.querySelector(HERO);
    if(!v||v.tagName!=='VIDEO'){
      var p=document.querySelector('.hero-media img, .hero img.loop-poster');
      if(p&&p.complete&&p.naturalWidth>0)fold('poster');
      else if(p)p.addEventListener('load',function(){fold('poster');},{once:true});
      else fold('sem-midia');
      return;
    }
    function ok(why){
      if(v.error){fold('hero-erro');return;}
      if(v.readyState>=2)fold(why);
    }
    ['loadeddata','canplay','playing'].forEach(function(ev){v.addEventListener(ev,function(){ok(ev);});});
    ok('estado');
  }
  ['wheel','touchmove','pointerdown'].forEach(function(ev){
    addEventListener(ev,function(){rest('gesto');},{passive:true,once:true});
  });
  addEventListener('scroll',function(){rest('rolagem');},{passive:true,once:true});
  function onKey(e){
    if([' ','Spacebar','PageUp','PageDown','Home','End','ArrowUp','ArrowDown','ArrowLeft','ArrowRight'].indexOf(e.key)<0)return;
    removeEventListener('keydown',onKey); rest('tecla');
  }
  addEventListener('keydown',onKey,{passive:true});
  if(window.MutationObserver){
    var mo=new MutationObserver(function(ms){
      for(var i=0;i<ms.length;i++){var n=ms[i];if(n.type==='childList')for(var j=0;j<n.addedNodes.length;j++)scan(n.addedNodes[j]);}
    });
    mo.observe(d,{childList:true,subtree:true});
  }
  scan(document);
  function boot(){watchHero();scan(document);
    setTimeout(function(){if(restStarted)return;
      if(!foldDone)fold('teto');
      if(!economia)rest('teto');
    },CAP);}
  if(document.readyState==='loading')addEventListener('DOMContentLoaded',boot,{once:true});
  else boot();
  addEventListener('load',function(){
    if(foldDone||economia)return;
    var v=document.querySelector(HERO);
    if(!v||v.tagName!=='VIDEO'||v.readyState>=1||v.error)fold('load');
  },{once:true});
})();</script>
```

O `<link>` do pôster do hero vai **no `<head>`, antes do script**:

```html
<link rel="preload" as="image" href="img/loops/hero-poster.webp" fetchpriority="high">
```

## 2. Ordem de carregamento (hero primeiro, resto depois)

1. Carrega **só a primeira dobra**: hero + loop/vídeo (ou pôster) com prioridade.
2. **Quando o hero fica pronto** (`loadeddata`/`readyState ≥ 2`, ou o pôster do hero carregou quando não há
   vídeo) → o resto começa: imagens abaixo da dobra, carrosséis, seções pesadas e os demais loops.
3. **Qualquer gesto antes disso** (scroll/roda/toque/tecla) → o resto começa **na hora**.
4. **Teto:** ~3,5 s (rede boa) / ~6 s (lenta) garante que o resto nunca fique esperando para sempre.
5. `saveData`/2G: o resto **não** começa sozinho; só no gesto. `prefers-reduced-motion`: só pôster.

Garantia equivalente para **imagens** (sem isso a carga progressiva não tem o que adiar):

- toda `<img>` com `width`/`height` (ou `aspect-ratio`) para não pular layout;
- **WebP** (ou AVIF), recomprimida, ~80–250 KB; nada pesado antes da dobra;
- hero com `fetchpriority="high"` + preload; **todo o resto abaixo da dobra com `loading="lazy"`**
  (`decoding="async"`) — é o que a fila segura e devolve;
- pôster de vídeo é WebP; loop abaixo da dobra **não** deixa o browser baixar o pôster na hora (ver § 3);
- nada de imagem sem lazy abaixo da dobra: sem lazy, ela baixa antes do gatilho e a regra `(2)` quebra.

## 3. Formato, peso e pôster do loop

| item | regra |
|---|---|
| container | **MP4 H.264** (`yuv420p`), sem trilha de áudio, `<video muted loop playsinline>` sem `controls` |
| duração | mid-pitch até **6 s**; hero até **8 s** |
| **resolução mínima** | **hero 9:16 = 720×1280** · **mid-pitch 4:5 = 1080×1350** — **não baixar para caber no peso**; fonte = take do Flow 1080p (`*-1080.mp4`), nunca subir de um 720p sem avisar a pessoa (⚠ desde 29/11/2026 take novo vem em 720p: hero serve; mid-pitch 4:5 pede aviso à pessoa) |
| encode | **24 fps**, `-preset slow`, **CRF ~20–22** com maxrate (**hero ~2800k**, **mid ~3500k**), `+faststart` |
| peso | alvo **hero ≤ ~1,6 MB**, **mid-pitch ≤ ~2,0 MB**; passou de **~2,5 MB**, baixa CRF/bitrate — **nunca a resolução** |
| pôster | **WebP** na **mesma resolução do vídeo** (~85) no `poster` (hero) e `data-poster` nos loops abaixo da dobra |
| dimensões no HTML | `width`/`height` no `<video>`; 9:16 no hero, 4:5 nos demais (cortar, não esticar) |
| acessibilidade | `aria-label` no idioma da página descrevendo o que aparece |
| **GIF** | **não faz parte da entrega** (240–270 px destrói a qualidade). Entregável = **MP4 + pôster WebP**. GIF só se a pessoa pedir, e no mínimo **480 px de largura** |

Lazy dos loops abaixo da dobra: `preload="none"` + `data-src` (sem `src`), pôster em `data-poster` (o Chrome
baixa `poster` de `<video>` fora da tela na hora — em `data-poster` ele não é pedido), e um único script com
`IntersectionObserver` (`rootMargin: 250px`) que define `src` e dá `play()` só ao entrar na tela e `pause()`
ao sair. Esse script só arma **depois do gatilho do resto** (`prog:rest`), para o loop do meio não competir com
a 1ª dobra. Com `saveData`/2G ou `prefers-reduced-motion`, mostra só o pôster e toca no toque do usuário.
Fallback: se o vídeo falhar, o pôster permanece.

```html
<!-- hero: pôster no <head>; o vsl-js define o src (toca já na 1ª dobra) -->
<link rel="preload" as="image" href="img/loops/hero-poster.webp" fetchpriority="high">
<div class="hero-media loop-slot"><video id="hero-loop" muted loop playsinline preload="auto"
  poster="img/loops/hero-poster.webp" data-src="img/loops/hero.mp4"
  width="720" height="1280" aria-label="[descrição no idioma da página]"></video></div>

<!-- loop abaixo da dobra (só este vai com data-src, sem src) -->
<div class="loop-media"><video data-loop muted loop playsinline preload="none"
  data-poster="img/loops/secao-poster.webp" data-src="img/loops/secao.mp4"
  width="1080" height="1350" aria-label="[descrição no idioma da página]"></video></div>
```

```html
<script id="vsl-js">(function(){var v=document.getElementById('hero-loop');if(!v)return;
function start(){if(v.getAttribute('src'))return;v.src=v.getAttribute('data-src');var p=v.play();if(p&&p.catch)p.catch(function(){});}
var c=navigator.connection,lento=c&&(c.saveData||/2g/.test(c.effectiveType||''));
var rm=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
if(lento||rm){v.addEventListener('click',start,{once:true});return;}
start();})();</script>

<script id="loops-js">(function(){
var vs=[].slice.call(document.querySelectorAll('video[data-loop]'));if(!vs.length)return;
function poster(v){var p=v.getAttribute('data-poster');if(p&&!v.getAttribute('poster'))v.setAttribute('poster',p);}
function load(v){poster(v);if(!v.getAttribute('src'))v.src=v.getAttribute('data-src');var p=v.play();if(p&&p.catch)p.catch(function(){});}
var c=navigator.connection,economia=c&&(c.saveData||/(^|-)2g$/.test(c.effectiveType||''));
var rm=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
function bind(){
  if(economia||rm){vs.forEach(function(v){poster(v);v.addEventListener('click',function(){load(v);},{once:true});});return;}
  if(!('IntersectionObserver' in window)){vs.forEach(load);return;}
  var io=new IntersectionObserver(function(es){es.forEach(function(e){var v=e.target;if(e.isIntersecting)load(v);else if(v.getAttribute('src')&&!v.paused)v.pause();});},{rootMargin:'250px'});
  vs.forEach(function(v){io.observe(v);});
}
if(window.__prog&&window.__prog.restTs)bind();
else document.addEventListener('prog:rest',bind,{once:true});})();</script>
```

CSS do loop (o fundo troca pela cor da oferta):

```html
<style id="loops-css">.loop-media{display:block;background:#1c1a19}
@media(prefers-reduced-motion:reduce){video[data-loop]{pointer-events:auto;cursor:pointer}}</style>
```

## 4. Conteúdo: sempre take do Flow, sempre o produto real

- **Só take do Flow** (skill `flow-mcp`), mostrando o **produto real em uso**: capa oficial e páginas
  oficiais da oferta. **Nunca** gravação de tela; **nunca** zoom/pan numa página real do produto fingindo
  ser gravação. **Nunca** virar página: a mão só **passa** pela página ou **aponta**.
- Estrutura de cada loop: **produto aberto em uso (≈2 s) → corte → outro ângulo/detalhe (≈2 s) → corte →
  outro detalhe (≈2 s)**. Sem transição, só corte.
- **Onde:** na página principal, loop só em **duas** seções — o **hero** (no lugar do vídeo) e o
  **mid-pitch** (a seção da dor/pergunta, com a agenda e a mão apontando). **Não** na seção
  «no dia a dia / dans la vraie vie» — essa fica **estática**.
- **O loop do mid-pitch tem que começar diferente do loop do hero**: outro take/ângulo, primeiro quadro
  diferente, e variar um pouco na movimentação.
- **Mockups em loop** (kit, páginas soltas) **não vão na página principal**. Ficam como **opção salva**
  numa variante `index-mockups.html`, **não linkada**, para a pessoa pedir depois.
- Página pronta → **perguntar à pessoa: « Quer trocar algum loop? »** (qual seção, mais um take do Flow) e
  só então regenerar. **Nunca trocar loop por conta própria.**

## 5. Deploy: vídeo com Range (proxy Cloudflare Pages → origem)

**Molde pronto:** `references/pages-proxy-worker.js` (genérico, só placeholder de `ORIGIN`). Copie para
`pages-proxy/_worker.js` da oferta e troque **só** o `ORIGIN`. Não invente outro worker; não copie o worker
velho de outra oferta (o defeito abaixo se espalha pela cópia).

**O defeito que já aconteceu (20/11/2026):** o vídeo **baixa inteiro mas não toca** atrás do proxy. O worker
antigo:

1. pedia o MP4 à origem sem forçar `Accept-Encoding` — o nginx respondia `content-encoding: gzip` (até em
   `video/mp4`);
2. copiava esse `content-encoding: gzip` para a resposta e **remontava o 206** a partir do buffer já
   descomprimido (`arrayBuffer()` + `slice`);
3. com isso o Cloudflare **recomprimia** o corpo, **sumia o `Content-Length`** e mantinha o
   `Content-Range` do arquivo inteiro; o navegador recebia 206 gzip que ele não pediu →
   `ERR_CONTENT_DECODING_FAILED` / `MediaError 4`, `readyState 0`;
4. `HEAD` com `Range` virava `416 bytes */0` (corpo de HEAD é vazio).

**Regras do worker correto (o molde já faz):**

- mídia (`*.mp4|webm|mov|m4a|mp3|…` ou request com `Range`) → origem com `Accept-Encoding: identity`;
- origem já respondeu **206/416** → repassar **status + corpo + headers** intactos, sem remontar nada;
- `Accept-Ranges: bytes`, **remover `content-encoding`** e `transfer-encoding`, e pôr `no-transform` no
  `Cache-Control`;
- origem respondeu **200 com `Range`** (edge/cache que ignora Range) → fatiar aqui, corpo cru, `HEAD` sem corpo,
  `416` com `Content-Range: bytes */<total>` e `Content-Length: 0`;
- `HEAD` e GET sem `Range` continuam 200 com o arquivo inteiro;
- resto do proxy (página, `/painel`, `/api`, webhook, `Location` reescrito) não muda.

**Checklist de deploy (obrigatório; reprovou não publica):**

1. publicar a porta (`pages-proxy/`, ver `README.md` da oferta) — nada de deploy de página junto;
2. na URL **pública**, com cache-buster, provar o Range:
   ```bash
   curl -sI -H 'Accept-Encoding: gzip' -H 'Range: bytes=0-1023' '<URL_DO_MP4>?v=<novo>'
   # esperado: 206 · content-range: bytes 0-1023/<total> · content-length: 1024 · SEM content-encoding
   ```
3. **se o MP4 já estava no ar**, subir a versão da URL (`?v=`) na página: o 206 comprimido antigo pode estar
   no cache de borda com `max-age` longo e continuar sendo servido mesmo depois da correção;
4. abrir a página pública e **provar o play** no desktop e no celular (não só `curl`): `readyState ≥ 2`,
   `currentTime` andando, `error === null`, request `206` no MP4; print em `_qa/`;
5. repetir 2 e 4 em **toda oferta** que usa esse proxy — o defeito é do molde, não da página.

## 6. Portão de QA (a página não é dada por pronta sem isto)

Rodar **nesta ordem**, com a página servida localmente e de novo **no domínio público**:

1. **Assets dos loops** — `bash _skills/low-pagina/scripts/qa-loop-assets.sh <site>/img/loops`:
   H.264, **sem trilha de áudio**, mid-pitch ≤6 s / hero ≤8 s, **resolução mínima** (hero ≥720×1280, mid-pitch
   ≥1080×1350), peso alvo (hero ≤~1,6 MB, mid ≤~2,0 MB) e pôster WebP na mesma resolução.
   Com o `index.html` como 2º argumento, o script também confere no HTML: **sem trava de scroll**
   (`fold-locked`/`cm-locked`/`preventDefault` de rolagem) e **com o script de carregamento progressivo**.
2. **Comportamento** — `uv run --with playwright python _skills/low-pagina/scripts/qa-loops.py <url>`:
   **rolagem livre desde o 1º segundo** · script progressivo presente (`window.__prog`) · **0 mídia abaixo da
   dobra antes do gatilho** (comparação por `resource timing` × `restTs`) · gatilho dispara (fold-ready **ou**
   rolagem/gesto antes) · hero toca · loops abaixo da dobra só baixam/tocam ao entrar na tela e pausam ao
   sair · muted/loop/playsinline/pôster WebP/width/height/repetindo · `saveData` mantém o resto parado até o
   gesto · `prefers-reduced-motion` fica no pôster.
3. **Publicado** — repetir o teste 2 na URL pública e o `curl` de Range do § 5; print do play no domínio
   público vai para `_qa/`.
4. **Layout e performance** — `scripts/qa-layout.js` (9b) e `scripts/qa-performance.js` (9c) continuam
   valendo; a primeira dobra não pode passar do orçamento de bytes por causa do loop.

Colar o resultado no `STATUS.md` da oferta. Reprovou → corrige e roda de novo; nunca "depois a gente vê".

## 7. Erro real (regra de 09/12/2026): loop com faixas pretas e com caneta que vira — e como não repetir
Print da pessoa: o loop do meio da página aparecia com **faixa preta nos dois lados** e mostrava a mão com a **caneta** (a caneta vira/deforma no take). Passou despercebido porque a página nova era **cópia de uma página já no ar** e eu só conferi o texto, os links e uma captura do desktop; o defeito veio junto da cópia.
**Causas e regras:**
1. **`object-fit:cover` é obrigatório nos vídeos de loop** (`.hero-mock video, .mid-pitch-media video`, e em qualquer `<video>` de loop). A caixa fica mais baixa que o `aspect-ratio` quando há `max-height` por tela; sem `cover` o vídeo encaixa (`contain`) e o `background` do `<video>` (preto) aparece nos lados. Colocar a regra no CSS-fonte que injeta o bloco dos loops (no script de build da oferta) **e** nas páginas já geradas; um `<video>` com fundo escuro e sem `cover` é defeito.
2. **Take com caneta não entra em loop** (nem escrevendo, nem apontando): a caneta troca de lado/orientação no meio do clipe (`ctv-imagem` § «Caneta que vira»). Ao montar ou remontar o loop, conferir CADA take escolhido em quadros a cada 0,5 s (`criativo/scripts/qa-take-quadros.sh`) e preferir take só de mão/dedo apontando.
3. **O loop é compartilhado**: o arquivo do loop e o CSS valem para todas as páginas da oferta que o usam (principal, página de ângulo, cópias). Corrigiu um: republicar **todas** e conferir cada URL (`curl` com a regra do CSS e a data do `.mp4`).
4. **Página clonada herda os defeitos da origem.** Antes de publicar uma página copiada de outra, rodar o portão do § 6 inteiro nela, inclusive o item novo abaixo.
**Portão de QA — itens que faltavam (somar ao § 6):**
5. **Faixas:** captura da página em 3 larguras (celular ~390 px, tablet ~768 px, notebook ~1280 px com altura baixa ~720 px) e olhar o hero e o loop do meio: nenhuma faixa preta/escura nos lados nem em cima/embaixo do vídeo. Ver o loop tocando (e o pôster) em cada largura, não só a página parada.
6. **Takes do loop sem caneta que vira e sem mão trocando de lado**, conferidos em quadros (item 2).
7. **Trocou o loop? Troque o NOME do arquivo (`mid-v2.mp4`, `mid-v2-poster.webp`) e as referências das páginas (regra de 09/12/2026: «os sites ainda tão com problema»).** `/img/*` fica em cache por 1 hora no navegador e na borda: o arquivo novo com o mesmo nome NÃO chega a quem já abriu a página, e a pessoa continuou vendo o loop antigo com caneta depois do deploy. Versionar o nome força o download novo na hora. Depois do deploy, conferir que o HTML de cada página aponta para o nome novo (`curl | grep`).
Registrar no `STATUS.md` da oferta o que foi corrigido e em quais páginas.

