# Modelo Padrão — v1 (04/11/2026)

> **REGRA FIXA (10/11/2026) — CONFIGURAÇÃO DA PÁGINA: IC SÓ NO CLIQUE QUE VAI PRO CHECKOUT (pixel Meta E Trackeador).** **O Modelo Padrão já vem configurado certo** (`modelos/modelo-padrao/index.html`, conferido 10/11/2026: botão do Básico `data-upsell` sem `data-tk-*`; Completo, botões do popup e saída com `data-plan` + `data-tk-value`/`data-tk-currency`; sem `fbq` de IC). Página feita a partir dele: **não reconfigurar, só CONFERIR** que isso se manteve (troca de valores, link de checkout por `data-plan`). Página fora do modelo: configurar igual.
> - Botão do Básico que só **abre o popup** de upgrade pro Completo mais barato: **sem** `data-tk-*`, **sem** `data-plan`, **sem** href de checkout (`data-upsell="1" href="#upgradepopup" role="button"`) e sem `fbq` próprio → 0 IC.
> - Botões do popup ("quero o Completo mais barato" / "sigo com o Básico"), botão do Completo na página e botão da oferta de saída: link real do checkout + `data-tk-value`/`data-tk-currency` com o valor DAQUELE botão → 1 IC no clique.
> - Popup de saída aparecer = 0 IC. Página não manda IC próprio (o Trackeador dispara; não duplicar).
> - Conferir antes de entregar: `scripts/qa-layout.js` + `low-gates-no-ar` › regra fixa do topo (contagem por botão no pixel Meta e no Trackeador).

**É a página padrão da casa, só nossa:** toda página nova parte daqui (a pessoa pede "Modelo Padrão"). Primeira oferta
feita nele: a oferta piloto de 04/11/2026 (dados dela ficam em `_memoria/` e em `OFERTAS/<slug>/`, nunca aqui).
Não depende de template de terceiros. **O modelo não tem marca, e-mail, domínio, ID de pixel nem preço real:
tudo é placeholder `{{…}}`. O valor real de cada um está em `_memoria/empresa.md` (placeholders) e no
`CLAUDE.md` da oferta.**

## Placeholders do modelo (troque todos ao criar a página)
| Marcador | O que é | De onde vem o valor real |
|---|---|---|
| `{{IDIOMA}}` / `{{LOCALE}}` | `lang` do HTML e locale do JS (ex.: `fr` / `fr-FR`, `es` / `es-ES`, `pt-BR`) | idioma da oferta (`OFERTA.md`) |
| `{{NOME_PRODUTO}}` · `{{ANO}}` | nome do produto e ano/período | `OFERTA.md` |
| `{{MARCA}}` | nome da empresa no rodapé (fora do BR) | `_memoria/empresa.md` |
| `{{DOMINIO}}` | domínio base usado em Termos/Privacidade | `_memoria/empresa.md` |
| `{{EMAIL_SUPORTE}}` | e-mail de suporte do rodapé | `_memoria/empresa.md` |
| `{{URL_PIXEL}}` | endereço do loader/endpoint do rastreador | `_memoria/empresa.md` (infra) |
| `{{ID_PIXEL}}` | ID do pixel Meta | `OFERTAS/<slug>/CLAUDE.md` |
| `{{QTD_UNIDADES}}` `{{UNIDADE}}` `{{QTD_COMPLEMENTO}}` `{{COMPLEMENTO}}` `{{QTD_BONUS}}` | números e nomes das unidades/bônus | `FUNIL.md` |
| `{{BARRA_URGENCIA}}` | texto da barra de urgência. **Padrão da casa (regra de 24/11/2026):** `{{PRECO_BASICO}} · {ACESSO IMEDIATO E VITALÍCIO} · {GARANTIA DE N DIAS}` no idioma da oferta — preço do plano mais barato **primeiro**, depois acesso, depois garantia (ex. FR: `5,90 € · ACCÈS IMMÉDIAT ET À VIE · GARANTIE DE 15 JOURS`; o `✦` já está no template, antes do placeholder). Sem « OFFRE DE LANCEMENT », sem data, sem contagem, sem « + N BONUS ». **Variante com tempo regressivo só se a pessoa pedir** (ver regra 18b) | `OFERTA.md` (preço + garantia) + idioma da oferta |
| `{{PRECO_*}}` e `{{VALOR_*}}` / `{{MOEDA}}` | preço exibido e valor numérico do `data-tk-value` + moeda | `OFERTA.md` |
| `{{GARANTIA_DIAS}}` | prazo de garantia | `OFERTA.md` |
| `{{TITULO_DOR}}` `{{DOR_1..6}}` `{{PONTE_1..2}}` `{{BULLET_1..3}}` | copy da dor/hero | `spyx.pagina[]` / `OFERTA.md` |
| `{{ITEM_1..8}}` | checklist do "o que recebe" | `FUNIL.md` / `OFERTA.md` |
| `{{BONUS_N_NOME}}` `{{BONUS_N_DESC}}` `{{BONUS_N_GANHO}}` `{{BONUS_N_VALOR}}` | um card por bônus real | `FUNIL.md` |

Regra (12/11/2026): dado pessoal/da empresa nunca fica na skill nem no template — mora só em
`_memoria/`. O endereço do script do rastreador (infra) é a exceção; ainda assim, aqui ele é `{{URL_PIXEL}}`.

## Como usar
1. Copiar `index.html` + `img/` + `pages-proxy/` (a oferta nova sempre usa, regra 22) pra `OFERTAS/<slug>/site/`.
2. Trocar: textos (idioma da oferta), preços, `:root` (paleta/fontes do `DESIGN-SYSTEM.md`), imagens, `CONFIG.checkoutUrl`.
   Editar o `index.html` copiado (não há gerador; a página é editada direto).
3. QA obrigatório: `../../scripts/qa-layout.js` em 360×740, 375×667, 390×844, 1366×768, 1920×1080 → tudo `ok`.

> **Base de página nova = copiar o `index.html` deste modelo** (+ `img/`). Não há gerador: a página é editada direto.
> O gerador antigo está arquivado em `_arquivo/modelo-padrao-gerador-antigo-2026-11-06/`; não usar.

## Performance (regra 06/11/2026 — a página sai já otimizada)
A. **Fontes hospedadas, nunca Google Fonts.** O `<link>` do Google bloqueia a renderização (no navegador interno do
   Instagram em 4G atrasa o 1º paint e derruba "Vis. Página"). O template já traz `img/fonts/` (woff2 latin, `dmsans`
   variável 400-800 + Libre Baskerville) com `@font-face` + `font-display:swap` e `preload` das 2 principais. Fonte
   diferente da oferta → baixar o woff2 latin e trocar no `<style>`; nunca voltar ao `<link>` do Google.
   Fontes ficam em `img/fonts/` (o servidor já serve `img/` com cache de 1 ano; fora de `img/` o Dockerfile/allowlist barra).
B0. **Gate:** antes de subir, `../../scripts/qa-performance.js <url> --meta-id=<id>` tem que dar APROVADO (SKILL.md 9c).
B. **Imagens:** só hero com `fetchpriority=high` + `preload`; resto `loading="lazy"` com width/height. Antes do deploy
   rodar `../../scripts/otimizar-imagens.py <site/img>` (webp q75, só grava se ganhar ≥10%; na oferta piloto: 4,5→3,2 MB).
C. Cache: `img/` imutável de 1 ano → imagem trocada = **nome novo** (senão o Cloudflare serve a velha).
D. **Paleta = a da oferta modelada** (não o vermelho da casa; vermelho só na barra de urgência). A pergunta
   "manter ou mudar" com sugestões vem antes de montar (`SKILL.md` § 2a); as sugestões de paleta têm que combinar
   com o tema da oferta (nunca cor aleatória ou da casa).

## Ordem das seções
barra → hero → dor (6 chips + ponte) → prévias (carrossel) → mecanismo (4 passos + frase + botão) → uso na vida real
(carrossel) → pitch intermediário (mockup diferente + botão) → pra quem é (6) → **o que recebe** (`#recebe`) → bônus
(cards) → [depoimentos: só reais] → oferta (2 planos + garantia) → passos de acesso → FAQ → fecho → rodapé → popup.
Antes × depois: só quando material técnico vira visual.

## Mudanças da casa (não desfazer)
1. **Barra de urgência vermelha e fixa** (`position:sticky;top:0`), data do dia por script.
2. **Hero centralizado:** pill → headline → mockup no meio → subheadline → **bullets com ✓ em círculo**
   (organizado, nunca cards espalhados nem parágrafos empilhados) → **pílula com o preço do plano mais barato**
   (« seulement {{PRECO_BASICO}} ») **logo acima do botão** → botão → **linha de confiança** (✓ acesso imediato · ✓ garantia N dias ·
   ✓ pagamento seguro).
3. **Hero cabe na tela até o botão, sem rolar**, em todo celular (até 375×667) e PC: mockup com `max-height` em vh,
   em tela baixa some o 3º bullet e o pill do topo.
4. **Botão do hero → seção "o que recebe" (`#recebe`).** Botões do meio → `#oferta`. Só o botão do card de preço vai pro checkout.
5. Fundos claros; paleta e fontes no `:root`; cores verdes fixas do template trocadas (hover e sombra do botão).
6. **Botões quebram linha** (sem `white-space:nowrap`) e aguentam texto +45% (tradução automática do navegador).
7. **Imagem do "o que recebe"** com altura automática + espaço antes do card (o template fixava 420px e cortava).
8. **Planos padrão de 2 planos da casa:** Básico sem imagem, menor e centralizado na altura do Completo, itens que não leva
   riscados (✗), seta « oferta ainda melhor ↓↓↓ » no celular; Completo com imagem (máx. ~280px), selo "O preferido",
   bônus principal em caixa destacada, "Bônus exclusivos" com 🎁, preço riscado → preço.
9. **Garantia** dentro da seção de oferta, logo abaixo dos planos: linha "✉ Acesso imediato", **selo dourado do banco `img/selos-garantia/` (GPT, alpha; criar se faltar idioma/prazo) com brilho e
   fundo transparente**, "Garantia incondicional · Risco zero" + texto.
10. **Passos de acesso:** headline + subheadline + bolinha numerada em cima de cada passo (nunca colada no título).
11. Sem seção "pensado pro país X" (a página já está no idioma do país).
12. Popup de saída com o básico mais barato; `CONFIG.checkoutUrl` único.
13. QA de layout (`qa-layout.js`): botão do hero acima da dobra, sem rolagem lateral, texto não vaza, texto não estoura
    botão, botão aguenta texto traduzido, nenhuma imagem coberta/cortada.
14. **Favicon** (`img/favicon.svg` + `favicon-32.png` + `apple-touch-icon.png`) na paleta da oferta — o QA acusa se faltar.
15. **Popup de upgrade no clique do Básico** (`#downsell`, padrão de 2 planos da casa): « leve tudo por quase o mesmo preço » — Completo num preço intermediário (básico < upgrade < completo), botão sim → checkout do upgrade, link "não, continuar com o básico" → checkout do básico.
16. **Popup de saída** (`#exitpopup`, padrão de 2 planos da casa): básico com desconto; 1x por visita (estado só na carga da página, SEM cookie/sessionStorage); PC = mouse sai pelo topo; celular = botão voltar (só depois de interação); **sem gatilho por tempo** (nada de «45 s parada» nem «só depois de 8 s», pessoa 03/12/2026); nunca depois de clicar num checkout, nem com o de upgrade aberto. O QA acusa se faltar algum dos dois.
17. **Proporção do hero:** mockup GRANDE (max-height 44vh no celular, 46vh no PC, 35/33vh em tela baixa), texto pequeno (h1 ~22-36px, sub 13,5px, bullets 13px) — o mockup é o protagonista.
18a. **Imagem recortada = fundo TRANSPARENTE de verdade (regra 07/11/2026):** selo de garantia, capas/mockups
   dos bônus e qualquer imagem "solta" sobre o fundo da página vão em WebP/PNG com canal alfa. Imagem gerada no GPT
   vem com fundo creme/branco embutido e vira **caixa branca atrás do selo/bônus** (erro real já visto numa oferta).
   Antes de publicar: `magick identify -format "%A" arquivo` tem que dar `Blend`/`True`; se der `Undefined`, recortar
   (`magick in.webp -alpha set -fuzz 9% -fill none -draw "color 0,0 floodfill"` nos 4 cantos, erode 1px) e conferir
   num fundo escuro. `drop-shadow` em imagem sem alfa desenha a sombra da caixa inteira.
18. **Barra de urgência fina:** 30px, 1 linha em qualquer tela (no celular o texto encurta, ex.: some o "+ 7 bonus").
18b. **Texto da barra de urgência — PADRÃO DA CASA (regra, 24/11/2026):**
   **`✦ {{PRECO_BASICO}} · {ACESSO IMEDIATO E VITALÍCIO} · {GARANTIA DE N DIAS}`** — preço do plano mais barato
   **primeiro**, depois o acesso imediato e vitalício, depois a garantia, tudo no idioma da oferta. **Sem « OFFRE DE
   LANCEMENT », sem contagem regressiva, sem data do dia e sem « + N BONUS »** — uma linha. É o que toda página nova
   sai usando; troque só idioma, preço e prazo de garantia, não o formato.
   Frases fixas por idioma (preço e prazo entram da oferta):
   - FR: `ACCÈS IMMÉDIAT ET À VIE` · `GARANTIE DE {{GARANTIA_DIAS}} JOURS`
   - PT-BR/PT-PT: `ACESSO IMEDIATO E VITALÍCIO` · `GARANTIA DE {{GARANTIA_DIAS}} DIAS`
   - ES: `ACCESO INMEDIATO Y DE POR VIDA` · `GARANTÍA DE {{GARANTIA_DIAS}} DÍAS`
   - EN: `IMMEDIATE AND LIFETIME ACCESS` · `{{GARANTIA_DIAS}}-DAY GUARANTEE`
   - IT: `ACCESSO IMMEDIATO E A VITA` · `GARANZIA DI {{GARANTIA_DIAS}} GIORNI`
   **Variante com tempo regressivo só quando a pessoa pedir explicitamente** ("quero com contador"): aí a barra leva
   `⏳ … <strong data-countdown>--:--:--</strong>` (o `tick()` do template já alimenta) e o resto da página não muda.
   Nunca ligar a contagem "por conta própria" nem no padrão.
19. **REGRA UNIVERSAL DA SEÇÃO « VEJA NO DIA A DIA / DANS LA VRAIE VIE »: o material precisa parecer REAL em uso por pessoas comuns, em situações normais da rotina. Impressos são folhas A4 de tamanho plausível, com espessura, proporção, perspectiva e manuseio naturais; celulares/tablets são aparelhos normais, com tela, escala e pegada reais. Usar as páginas verdadeiras da oferta; nunca pôster gigante no lugar de A4, tela inventada, mãos/anatomia impossíveis, pessoa com aparência artificial ou mockup com aspecto de montagem.** Cada card tem uma cena própria e diferente — pessoa, página, ambiente, ação e enquadramento. **No Modelo Padrão, usar 9 cenas distintas; nunca preencher os 9 cards repetindo 4 imagens ou duplicar a lista para simular variedade.** Conferir todos os cards, não apenas os primeiros visíveis, comparando o tamanho da folha/aparelho com mãos, rosto e objetos reais. Adaptar a direção das artes ao produto e à identidade de cada oferta. Cópias de imagem para loop não contam como cenas novas. Fotos em **4:5 (900×1125)**, com `height:auto` no `img`. **Referências da oferta piloto (local, fora do template): `_memoria/low-pagina-referencias/usage-cenas/` (+ `contact-sheet.jpg`); são referência de abordagem, não aprovação automática de realismo/escala nem fotos para reutilizar em produtos diferentes.**
20. **Preço de página internacional = valor na moeda da oferta + aviso cinza embaixo (regra 09/11/2026, SEM script de conversão):**
   todo lugar em que o preço aparece (pílula do hero, card de plano, popups, downsell) leva logo abaixo
   `<div class="price-note">* Le prix est converti dans votre devise locale lors du paiement.</div>` (~11px, peso 400, cinza,
   alinhado com o preço: esquerda no card de plano, centro no hero/popup). Já vem pronto no template; ao trocar de idioma
   troque o texto (ES/PT/EN em `low-ticket/references/PRECO-MOEDA-LOCAL.md`). Sem `/painel/api/fx`, sem `fx-geo.json`, sem
   `data-eur`. Oferta de UM país só (BR em R$, AR em ARS, PT em €): apagar os `.price-note`. Regra completa:
   `low-ticket/references/PRECO-MOEDA-LOCAL.md`.
21. **Vídeo/loop na página = regra fixa (regra de 20/11/2026):** **carregamento progressivo** (substituiu a trava
   de 5 s): a 1ª dobra carrega primeiro e o resto entra quando ela termina (teto ~3,5 s/6 s em rede lenta) **ou**
   no primeiro gesto de rolagem — sem bloqueio de scroll em nenhum momento · loop MP4 H.264 muted/loop/playsinline
   com pôster WebP, duração e **resolução mínima** conforme 6c (hero 720×1280, mid-pitch 1080×1350; a resolução
   não se baixa para caber no peso) e lazy abaixo da dobra · imagens com `width`/`height`,
   WebP e `loading="lazy"` abaixo da dobra · loop só no hero e no mid-pitch (a seção «no dia a dia» fica
   estática), sempre take do Flow do produto real, mid-pitch começando diferente do hero · mockups em loop só
   na variante `index-mockups.html`. Detalhe e QA: `_skills/low-pagina/SKILL.md` § 6c e 9d +
   `_skills/low-pagina/references/LOOPS-E-CARGA-PROGRESSIVA.md`.
22. **HOSPEDAGEM = PÁGINA ESTÁTICA NO CLOUDFLARE PAGES, DINÂMICO NO COOLIFY (regra de 29/11/2026 — regra dura).**
   Toda oferta nova hospeda a **página de vendas, as páginas legais e os assets (`img/`) como asset do
   Cloudflare Pages** (borda) e deixa **só o dinâmico** na origem Coolify — `/painel`, `/api`, `/offre-app`,
   `/app`, `/Produto Exemplo`, webhooks e qualquer rota fora dos assets. O `_worker.js` serve o HTML do binding `ASSETS`
   e repassa o resto para a origem. por quê: na oferta piloto o HTML atravessava Cloudflare → Alemanha (TTFB
   ~0,6 s, picos 2–3 s); na borda caiu para ~0,15 s sem picos. A oferta nova **sai com `pages-proxy/`
   copiado deste modelo** — o worker genérico (placeholders) e o `publicar-estatico.sh`, que **falha se o HTML
   do Pages divergir da origem**.
   - **Antes de publicar, investigar se o servidor altera o HTML por visita** (injeta UUID/UTM/cookie/idioma/
     preço/pixel/nonce/variante?). Se altera, **manter dinâmico** ou tratar no worker — nunca servir como asset
     fixo um HTML que deveria ser personalizado.
   - **Preview antes de produção; rollback guardado e testado** (o script imprime o deployment anterior).
   - **Mudou a página = publicar no Coolify E na Cloudflare via script** — os dois, sempre. Publicar só num dos
     lados deixa versões divergentes (o script aborta de propósito quando o HTML do Pages ≠ origem).
   - Placeholders e passo a passo: `pages-proxy/README.md`. Nada de marca, domínio, conta Cloudflare, projeto,
     ID de pixel ou credencial aqui — só placeholder; valores reais em `_memoria/` e no `CLAUDE.md` da oferta.

## Slots de mídia — padrão pôster estático, loop é troca opcional
O template nasce com **imagem estática** em cada slot (rápido e sem dependência de take):
- **hero** (`section.hero .hero-media`) — `img/loops/hero-poster.webp` (9:16), `fetchpriority="high"`.
- **mid-pitch** (`.mid-pitch-media`) — `img/loops/pitch-poster.webp` (4:5), `loading="lazy"`.
As duas imagens que vêm no modelo são pôsteres neutros de exemplo: troque pelo mockup oficial da oferta (E5).
**Só existem esses dois slots.** A seção « no dia a dia / dans la vraie vie » é sempre estática; mockups em
loop, se a pessoa pedir, vão numa variante `index-mockups.html` **não linkada**.

### Trocar imagem por loop (só quando existir o take do Flow)
1. O take tem que ser **do Flow** (`flow-mcp`) e mostrar o **produto real em uso** (capa oficial). Nunca
   gravação de tela, nunca zoom/pan numa página real fingindo gravação, nunca virar página.
2. Exporte **MP4 H.264 sem áudio**, mid-pitch ≤6 s / hero ≤8 s, na **resolução mínima do 6c** (hero 720×1280,
   mid-pitch 1080×1350 — nunca baixar para caber no peso) + poster WebP na mesma resolução.
3. No slot, troque a `<img class="loop-poster">` pelo `<video>`:
   ```html
   <!-- HERO: o vsl-js define o src e toca já na 1ª dobra -->
   <video id="hero-loop" muted loop playsinline preload="auto"
          poster="img/loops/hero-poster.webp" data-src="img/loops/hero.mp4"
          width="540" height="960" aria-label="[descrição no idioma da página]"></video>
   ```
   No mid-pitch use `<video data-loop muted loop playsinline preload="none" data-poster="…" data-src="…">`
   (sem `src`; o `data-src` é carregado pelo script de lazy que já está no fim do `index.html`).
   O hero **não** leva `data-loop` (ele toca nativo; só os loops abaixo da dobra usam o lazy script e pausam
   ao sair). O `vsl-js` define o `src` do hero a partir do `data-src`; com `saveData`/2G ou
   `prefers-reduced-motion`, fica no pôster e toca no toque.
4. O loop do **mid-pitch começa diferente** do hero (outro take/ângulo, primeiro quadro diferente).
5. Não mexa no pixel/rastreador; só a mídia troca. Rode o portão de QA (`qa-loop-assets.sh` + `qa-loops.py`).

Detalhe das regras e dos números: `references/LOOPS-E-CARGA-PROGRESSIVA.md`.

## Carregamento progressivo (já vem no template)
O `index.html` já traz o script: **sem bloqueio de scroll** — a rolagem é livre desde o 1º segundo. A **1ª dobra
carrega primeiro** (hero + pôster do hero com `fetchpriority="high"`); o **resto** começa quando o hero fica
pronto (`loadeddata`, teto ~3,5 s em rede boa / ~6 s em lenta) **ou** no primeiro gesto de rolagem — o que vier
primeiro. As imagens `loading="lazy"` abaixo da dobra ficam com placeholder 1×1 até o gatilho, então entram em
fila por proximidade (concorrência 4 na rede boa / 2 na lenta); `saveData`/2G não começa sozinho (só no gesto)
e `prefers-reduced-motion` fica no pôster. Pixel/rastreador intocados.
Conferir com `references/LOOPS-E-CARGA-PROGRESSIVA.md` § 1 e com `scripts/qa-loops.py`.
Para provar o comportamento sem página real: sirva esta pasta (`python3 -m http.server`) e abra
`_qa/progressivo-teste.html` (usa os loops de teste `img/loops/hero.mp4`/`pitch.mp4` e imagens lazy);
rode `scripts/qa-loops.py` na URL — 27 verificações, incluindo 0 mídia abaixo da dobra antes do gatilho.

## Página no Cloudflare Pages + dinâmico no Coolify — modelo pronto (regra 22)
Toda oferta nova copia `pages-proxy/` deste modelo (`_worker.js` + `publicar-estatico.sh` + `README.md`) e troca
só os `{{PLACEHOLDERS}}` (origem, projeto/contas ficam em `_memoria/`/oferta). O `_worker.js` serve HTML/legais/
`img/` do binding `ASSETS` e repassa `/painel`, `/api`, `/offre-app`, `/app`, `/Produto Exemplo`, webhooks e o resto para a
origem. O `publicar-estatico.sh` publica o HEAD no Pages e **falha antes do deploy** se o HTML do Pages divergir
do da origem; guarda o deployment anterior para rollback.
Regra que não pode voltar a quebrar: mídia sai com `Range`/`206` **sem compressão** e com `Content-Length`
(sem `content-encoding`). Prova:
`curl -sI -H 'Accept-Encoding: gzip' -H 'Range: bytes=0-1023' '<URL_DO_MP4>?v=N'` → `206`,
`content-range: bytes 0-1023/<total>`, `content-length: 1024`; e **play provado no domínio público**.
O defeito antigo (206 comprimido → `ERR_CONTENT_DECODING_FAILED` / `MediaError 4`) está descrito em
`references/LOOPS-E-CARGA-PROGRESSIVA.md` § 5.

## Variantes de planos e roleta (regra de 02/12/2026)
23. **A página tem 1 plano OU 2 planos.** Padrão legado = 2 planos (Básico + Completo, popup de upgrade, popup de saída com o básico).
   **Plano único** = `variantes/plano-unico.html` no lugar do `.plans2`, sem `#downsell`, sem `data-upsell`, `CONFIG.checkoutUrl = { completo, saida }`.
   Não existe mais de um modo no mesmo arquivo: escolher na hora de montar e apagar o que não usa.
   **Plano único: sem título acima do card** (nada de «Seu acesso completo:»); o card sozinho abre a seção `#oferta`. O visual de referência é o da Oferta Exemplo D (`variantes/plano-unico.html`).
24. **Roleta de saída é OPCIONAL** (`variantes/roleta-saida.html`, no lugar do conteúdo do `#exitpopup`): **plano único = roleta LIGADA por padrão**;
   2 planos = DESLIGADA (popup normal), salvo pedido da pessoa. **O prêmio é do plano de entrada: no plano único = o plano único (Completo); com 2 planos = o Básico** (regra de 02/12/2026: «com 2 planos é o Básico»), como no popup de saída legado. Fatias em **percentuais** (mín. −65%, variados) sobre a **âncora** (preço «de» do plano, ex. R$67), e a roda **sempre para** numa fatia cujo % dá o preço de saída (ex. −70% de R$67 ≈ R$19,90; array `alvos`); a tela do prêmio diz «Parabéns! Você ganhou −NN%…», risca a âncora e mostra o preço de saída (regra de 02/12/2026). Girar não dispara IC, só o botão do prêmio. Mesmos gatilhos de saída do JS do modelo.
   Preço de saída na Wiven/checkout = oferta própria, criada antes de publicar.
   **Visual da roleta = o molde do <Oferta Exemplo> FR** (tag, título, roda com cubo central e ponteiro, botão «girar», tela «Parabéns» com mockup e preço), sempre na paleta da página via `var(--…)`.
25. **Sem vídeo ainda = mockup, não moldura (regra de 02/12/2026).** Enquanto o hero e o mid-pitch não têm take do Flow, NÃO usar `.loop-slot` (a moldura tracejada com listras e `object-fit:cover` corta o mockup). Usar `.hero-media.mock` / `.mid-pitch-media.mock`: imagem inteira (`object-fit:contain`), centralizada, em tamanho legal (hero `max-height:min(40vh,380px)`, mid-pitch largura total), sem borda. Mockup com fundo branco: `mix-blend-mode:multiply` no fundo claro; mockup com fundo cinza/escuro: moldura arredondada + sombra (`border-radius:16px`), nunca caixa chapada. Quando o vídeo existir, volta ao `.loop-slot` com `<video>` (regra 21). O `hero` ainda tem que caber na tela até o botão (QA, regra 13).
26. **Contraste e alinhamento (QA visual obrigatório, pessoa 02/12/2026):** (a) destaque do título (`h1 em`) NUNCA da mesma cor do sublinhado/fundo — com paleta de amarelo vivo, destaque em `var(--green)` (cor do CTA), sem sublinhado amarelo; (b) card de plano único: tudo centralizado em coluna (kicker, "todos os materiais", nota, preço, botão) e lista/bônus em bloco de até 400px alinhado à esquerda DENTRO do centro (CSS em `variantes/plano-unico.html`); (c) olhar print de celular e de PC de cada seção antes de entregar, não só o `qa-layout.js`.
27. **Back-redirect (regra de 02/12/2026) — `variantes/backredirect-retour.html` → `site/retour.html`.** Com a roleta (ou o popup de saída) ligada: 1º «voltar» do navegador = abre a roleta/popup; **2º «voltar» (saída já mostrada na sessão) = vai para `retour.html`**, página «seu pedido já está reservado, falta só um passo» (barra 90 %, mockup, preço de saída, botão). **Mesma oferta e mesmo link de checkout da oferta de saída**; IC só no clique do botão (`data-tk-*`); cores da paleta da página. **SEM cookie, sessionStorage ou localStorage e SEM tempo de permanência (regra de 03/12/2026):** o estado é uma variável só da carga da página (`shown`); no JS do modelo o `popstate` fica: `if (checkout) return; if (shown) { location.href = 'retour.html' + location.search; return; } show(); pushState(...)`. Quem entra de novo na página (ou volta do checkout, `pageshow` persistido) recomeça do zero: roleta de novo no 1º «voltar»/mouse saindo, `retour` no seguinte. **Proibido** gatilho por tempo («45 s parado», «só depois de 8 s»): só vale a intenção de sair. **Com a roleta/popup já mostrado, QUALQUER nova tentativa de sair (mouse saindo de novo pelo topo, rolagem rápida pra cima, voltar de outro app, ou o botão voltar) vai direto para `retour.html`** (função `intent()`: 1ª = `show()`, depois de 1,5 s da roleta aberta = `go()`); a roleta aberta não segura a pessoa. Não redirecionar depois de clicar num checkout. **Qualquer intenção de saída abre a roleta primeiro (mouse sai pelo topo ou 1º «voltar»; nunca por tempo); `show()` chama `arm()` para a trava do histórico existir mesmo sem clique antes**, assim o próximo «voltar» sempre cai no `retour`. Liberar `retour.html` na allowlist do Dockerfile/pages-proxy. Referência viva: <Oferta Exemplo> FR (`offre-app/retour.html`).
28. **Headline em duas partes (regra de 02/12/2026):** a 2ª parte (`<em>`) liga à 1ª com **vírgula e minúscula**, nunca ponto («Você não perde o rola por falta de força, <em>você perde por decidir errado.</em>»). Ponto só no fim.

29. **Bônus SEMPRE «de $X por GRÁTIS» (regra de 07/12/2026):** todo card de bônus mostra o valor cheio riscado (`<s>{{BONUS_N_VALOR}}</s>`) e ao lado «GRÁTIS» no idioma da oferta («GRATIS HOY», «OFFERT AUJOURD'HUI»…), nunca só «incluído». O valor X vem de `FUNIL.md` (referência: preço do bump individual da escada do mercado); sem valor definido, perguntar à pessoa antes de publicar. Vale para toda página nova e para as de ângulo.
30. **🔒 Capa do bónus GRANDE, preenchendo o card (Lua, 15/12/2026: «a capa dos bónus está um pouco pequena, tem espaço e não está usando»).** A imagem do bónus (`img/bonus/NN.webp`, 900×900, produto quase de ponta a ponta) ocupa o topo do card inteiro: `.bonus-art img{width:100%;height:100%;object-fit:contain}`, `.bonus-art` 262 px e `.bonus-card-top` min 270 px no PC; celular 330 px / 340 px. Nunca a capa fixa em 150×190 com margem vazia em volta. Conferir com screenshot do `.bonus-grid` em 1280 e 390 de largura: a capa preenche o topo do card e o título não é cortado.

