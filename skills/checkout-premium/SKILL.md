---
name: checkout-premium
description: Monta uma página de checkout própria com layout de alta conversão (barra de urgência full-bleed, banner colado no card, dados do comprador no começo — nome, e-mail e telefone com bandeira+DDI —, seletor de país com bandeiras e busca, formas de pagamento em blocos lado a lado com os campos abrindo AO CLICAR logo abaixo (nada aberto por padrão) via elemento seguro do gateway, order bump com foto real e checkbox DESMARCADO, prova social com fotos/nomes reais, notificação fake de compra, popup de saída) dentro de um projeto Next.js/React já existente. Use sempre que o usuário pedir "checkout premium", "checkout de alta conversão", "monta um checkout pra [produto]", pedir pra clonar/replicar um print de checkout (Hotmart ou concorrente), ou pedir para adicionar order bump / barra de urgência / prova social / notificação de compra fake a um checkout já existente. Também use quando o usuário mandar um print de checkout pedindo pra "fazer igual" ou "uma versão disso aqui".
---

<!-- gate-anti-vazamento -->
> **🔒 GATE ANTI-VAZAMENTO (obrigatório, vale antes de qualquer passo desta skill).** Esta skill é **modelo** reutilizável e compartilhável: nada de oferta real entra nela nem sai dela para um pacote público. Isso inclui **imagem** (capa, mockup, story, print de página ou de checkout, foto de produto, depoimento, rosto de pessoa real, print de anúncio ou de vídeo de terceiros), **nome** (oferta, produto, marca, expert, mentor, concorrente, cliente), **preço, copy, domínio, conta e ID**. Em exemplo, use `Oferta Exemplo`, `nicho`, `Mentor`.
> **Onde esta skill pedir uma imagem de REFERÊNCIA:** use só (1) a que a **pessoa anexar nesta sessão** (fica na pasta da oferta dela, nunca em `skills/`), (2) uma **imagem gerada nova**, sem marca, sem nome e sem rosto real, ou (3) a **descrição escrita** em `low-ticket/references/REFERENCIAS-VISUAIS.md`: descreva à pessoa o que ela precisa trazer e **pergunte**, em vez de inventar ou de buscar em outra oferta. Se um passo citar um arquivo de imagem que não existe aqui, ele pertence a uma oferta real e foi retirado de propósito.
> Regra completa e checklist de saída: `low-ticket/references/GATE-ANTI-VAZAMENTO.md`.

# checkout-premium

> **Oferta nova = cadastro completo no mesmo ato (regra de 23/11/2026):** criar produto + ofertas do funil e, junto,
> a **oferta de membro SEPARADA** (nunca reaproveitar a oferta do funil como « membro »), com preço pela
> `low-ticket/references/ESCADA-DE-PRECO.md` §5 (1 degrau abaixo do menor preço do item no funil, piso 2,90 em moeda
> forte, nunca empata, nunca sobe), SKUs/envs no servidor e o link registrado no arquivo da oferta e ligado no card
> da área de membros. Passo a passo com prova: `low-ticket/references/CHECKLIST-PRODUTO-NOVO.md` (passos 4–6).
> Checkout próprio não é exceção: a oferta de membro existe no mesmo gateway/catálogo e é provada no ar.

Template de checkout de alta conversão, para replicar dentro de QUALQUER
projeto Next.js/React que já tenha um produto, um preço e (geralmente) um
checkout anterior. Não é um app novo — é uma peça que entra num projeto que
já existe, então o trabalho real é **descobrir o que o projeto já tem** antes
de escrever qualquer JSX.

Nasceu generalizando um checkout construído ao vivo, copiando o layout de um print da Hotmart. Os
erros que aconteceram nessa sessão viram as seções "Não pule isto" abaixo —
cada uma custou um retrabalho visível pro usuário.

## 🛑 PADRÃO APROVADO — todo preset segue o checkout próprio do Trackeador (regra de 26/11/2026)

Regra fixa para **TODOS os presets desta skill**: premium nacional, estilo Cakto, Hotmart (cartão no
link e cartão na página), funil integrado e qualquer modelo novo. No Trackeador (Checkout Global) o
seletor mostra **um modelo Hotmart** e **um Estilo Cakto**, cada um com a escolha DENTRO dele —
**cartão na página** (padrão) ou **com link** (página segura da Stripe); é a mesma regra, só que a
escolha mora no modelo, não em duas entradas separadas. O padrão é o do checkout próprio
do Trackeador (Checkout Global) — detalhe de implementação, código de componente e checklist de QA
em **`references/PADRAO-CG-APROVADO.md`** e **`references/componentes-padrao.md`**. Gateway de
terceiro (checkout hospedado da Hotmart/Wiven/Cakto) não é nosso: ali vale o layout do gateway e
`low-ticket/references/CHECKOUT-BUMP-UPSELL.md`. As cinco regras:

1. **Seletor de país com bandeiras** (estilo Cakto): botão fechado com a bandeira do país atual +
   "Trocar país" no idioma da tela; aberto, painel com busca, bandeira + nome do país no idioma da
   tela e o nome local quando difere, check no selecionado. Lista completa de países, mesma ordem em
   toda oferta. Igual no celular (folha cheia) e no PC (popover). Sem recarregar e sem apagar o que
   já foi digitado. Print: `(imagem de referência não incluída: ver `low-ticket/references/REFERENCIAS-VISUAIS.md`)`.
2. **Formas de pagamento em blocos lado a lado** (PayPal | Cartão | Apple Pay…). **NADA abre sozinho**
   (regra, 26/11/2026): nenhuma forma nasce escolhida e nenhum campo nasce aberto. Ao **clicar** numa
   forma com campos, eles aparecem **direto na página, logo abaixo dos blocos** — não no fim da página.
   Cartão → número, nome no cartão, validade, CVV e parcelas. MB WAY/telefone → campo de telefone.
   Número/validade/CVV **só** dentro do elemento seguro do gateway (Stripe Elements, Mercado Pago
   Brick, SDK oficial) — nunca input próprio (PCI). Print: `(imagem de referência não incluída: ver `low-ticket/references/REFERENCIAS-VISUAIS.md`)`.
3. **Forma de pagamento padrão do país**: PODE vir marcada, mas **fechada** — os campos só abrem no
   clique. Hoje o padrão é nenhuma marcada até o clique. Trocar de país reseta a escolha.
4. **Nome completo, e-mail e telefone SEMPRE no começo do formulário**, antes de bumps e pagamento.
   Telefone no formato `[bandeira + DDI] | [número]`, começando no país do comprador e acompanhando a
   troca de país, com máscara local. Print: `(imagem de referência não incluída: ver `low-ticket/references/REFERENCIAS-VISUAIS.md`)`.
5. **Formas de pagamento e textos mudam conforme o país** selecionado; idioma, `<html lang>`, moeda e
   nomes das formas acompanham. Nunca misturar idiomas na mesma tela.

**Antes de entregar, rodar o checklist de QA (celular 390 px e desktop 1440 px, em PT/BR/MX/ES/FR/US)**
de `references/PADRAO-CG-APROVADO.md` › "Checklist de QA". Sem ele, o checkout não está pronto.

## Dois modos — escolha ANTES de montar (regra de 11/11/2026)

Tudo que está nesta skill continua valendo. O que muda é o modo:

| | **Checkout Premium (local)** (um país, gateway nacional) | **Checkout Premium Internacional** (Stripe + PayPal) |
|---|---|---|
| Quando | Hotmart, Mundpay, Wiven, Cooud, Mercado Pago, XPag etc., um mercado só | Vários países/moedas, checkout próprio com Stripe |
| Visual, ordem, timer, selos, bump, prova social, popup de saída | Tudo desta skill | **Exatamente o mesmo** |
| Pagamento | Tabela de gateways por país abaixo | Padrão: cartão pelo link da Stripe (Checkout Session) + Apple/Google Pay + PayPal; alternativa: cartão na própria página (Payment Element) |
| Preço | Um preço, uma moeda | Catálogo por moeda no servidor; total calculado no servidor |
| País/moeda/idioma | Fixos do mercado | Detectados pelo IP na entrada + seletor de país com bandeira (ver § "País, idioma e moeda automáticos"); todo texto traduzido; locale do Stripe Elements |
| Extras | Nenhum | País → moeda → idioma, formatação de preço, métodos por país, depoimentos do mercado, IVA, tracking `event_id` |
| Regra de cobrança | Pedido criado uma vez, no clique | Igual: PaymentIntent só no clique |

**CHECKOUT PREMIUM INTERNACIONAL (regra de 11/11/2026)** = este mesmo checkout premium, adaptado para vender fora com Stripe + PayPal, em dois modelos prontos em `modelos/checkout-internacional-hotmart/` (leia o `AGENTS.md` de lá antes de tudo; a 1ª ação é a pergunta de abertura de `docs/FICHA-INTEGRACAO.md`: o que já está cadastrado na Stripe/PayPal só se integra; segredos ficam no **envelope de segredos** de cada pessoa, `~/.config/low-cap/segredos/<oferta>.env`, separado do kit — o agente não lê nem mostra valores, só passa o arquivo para o deploy):

**MODELO "ESTILO CAKTO" (regra de 16/11/2026)** = página de compra no formato dos checkouts da Cakto: coluna única de 720 px sobre fundo cinza, faixa vermelha de urgência 10:00, banner colado, e-mail, **formas de pagamento em quadradinhos** (Cartão · Apple Pay · Google Pay; ativo = verde), **order bumps SEMPRE presentes na prévia** (caixa tracejada dourada com faixa "SIM, ADICIONO…"), resumo com borda serrilhada e botão verde. Pasta pronta: `modelos/checkout-estilo-cakto/` (HTML estático; README lá tem as medidas). Use quando a pessoa pedir "igual o da Cakto" ou quiser tiles de pagamento + bumps tracejados; pagamento = Stripe (cartão na página segura). No Trackeador (Checkout Global) é o preset `estilo_cakto`. Prints CAKTO × MODELO × TRACKEADOR: `prints/cg-modelo-cakto/` do worktree do Trackeador. Sem marca/logo da Cakto; conteúdo sempre de exemplo.
1. **Checkout Premium Internacional — modelo Hotmart com Stripe, cartão pelo link** — **o padrão**: `/stripe`. A página escolhe plano, bumps (antes da forma de pagar) e forma de pagar; o cartão é digitado na página segura da Stripe (Checkout Session); PayPal no PayPal. Menos código, carteiras sem registrar domínio, cartão salvo para o upsell de 1 clique.
2. **Checkout Premium Internacional — modelo Hotmart, pagamento na própria página**: `/`. Cartão digitado na própria página (Stripe Payment Element), Apple/Google Pay pelo Express Checkout (registrar o domínio na Stripe), PayPal.
Os dois: idioma e moeda pelo país (IP + seletor, país detectado sempre com nome), e-mail lembrado no navegador, total calculado no servidor, entrega assinada para a área de membros e espelho no Trackeador, rodam em Cloudflare, Coolify ou Docker (deploy na Cloudflare provado). Só essas duas telas: ajuste = editar a própria tela, sem `v2`, `v3`.

**Modo internacional com Stripe = abrir também** `~/.claude/skills/stripe-checkout/references/ROTEIRO-NOVO-CHECKOUT.md` (passo a passo: organização, mercados, formas de pagamento, PayPal, entrega, testes) e `MAPA-PREMIUM-x-STRIPE.md` (o que cada skill manda). Em checkout de um só país, os extras internacionais NÃO entram.

**Lacunas do premium quando o gateway é Stripe** (a tabela de gateways abaixo ganha esta linha): Stripe = tile "Cartão" que abre o Payment Element, botões de Apple Pay/Google Pay (só se elegíveis), tile PayPal; ícones pretos do padrão Cakto (item 6 da anatomia); selo "Pagamento seguro via Stripe/Link" ao lado do cartão.

## País, idioma e moeda automáticos + seletor de país (padrão Cakto, pessoa 25/11/2026)

Vale para TODO checkout que vende em mais de um país (internacional, Estilo Cakto e qualquer
modelo novo). Em checkout de um país só, o seletor pode ficar fora.
Print do seletor (bandeiras + busca + check): `(imagem de referência não incluída: ver `low-ticket/references/REFERENCIAS-VISUAIS.md`)`.
Implementação completa, código e checklist de QA: `references/PADRAO-CG-APROVADO.md`.

**1. Ao entrar, o checkout descobre o país pelo IP** e já abre no idioma e na moeda dele.
- Ordem de decisão: `?country=`/`?lang=` na URL > país que a pessoa escolheu antes (cookie) >
  cabeçalho de geo da CDN (`cf-ipcountry`, `x-vercel-ip-country`) > **IP real** (primeiro IP
  público do `x-forwarded-for`, numa base GeoIP offline) > `Accept-Language` > idioma do produto.
- **Erro que já aconteceu:** ler só o `cf-ipcountry`. Se o domínio do checkout NÃO passa pela
  Cloudflare (sem `cf-ray` na resposta), esse cabeçalho nunca chega, o país fica vazio e o idioma
  sai ao acaso. Sempre ter o fallback pelo IP real. **A cobrança usa o MESMO país** que a tela
  mostra (o front manda o país no corpo); senão a tela mostra a forma local e o servidor recusa.
- País → idioma: PT→pt-PT, BR→pt-BR, ES/MX/AR/CO/CL/PE/UY/PY/BO/EC→es, FR→fr, US/GB→en.
  País sem tradução cai em inglês. **Nunca misturar idiomas na mesma tela**; `<html lang>` acompanha.
- País → moeda: só entre as moedas que a OFERTA tem. Oferta só em EUR mostra EUR em qualquer país,
  no idioma do país.

**2. Seletor de país visível, igual ao da Cakto:**
- Fechado: pílula pequena com a **bandeira do país detectado** + "Trocar país" no idioma da tela
  ("Change country", "Cambiar país", "Changer de pays") + setinha ▾; borda cinza clara.
- Aberto: painel (no celular, folha de tela cheia) com título "Trocar país" + X, campo "Buscar país"
  com lupa e lista rolável, uma linha por país: **bandeira em SVG (nunca emoji)** + nome no idioma da
  tela e, se diferente, também no nome local ("Spain | España", "Mexico | México"). O país atual tem
  fundo cinza e check verde à direita. A busca acha pelos dois nomes.
- **A lista é SEMPRE todos os países**, com a mesma ordem em qualquer oferta: no topo AR, BO, CL, CO,
  EC, ES, MX, PE, PY, UY, US, BR, PT, FR; depois todos os outros de A a Z. Nunca filtrar pelos
  mercados da oferta.
- Trocar o país muda idioma, moeda (se a oferta tiver) e formas de pagamento **na hora, sem recarregar
  e sem apagar o que já foi digitado** (e-mail, bumps marcados). Guarda a escolha em cookie e na URL
  (`?country=`).
- País sem configuração própria herda as formas de "Todos os países", no idioma do país.
- Bandeiras: pacote `country-flag-icons` (MIT), copiado para `public/`.

**3. Provas antes de entregar:** testar PT, BR, MX, ES, FR e US (pela URL e trocando pelo seletor),
em 390 e 1440 px, conferindo idioma do texto, `<html lang>`, moeda do total e formas de pagamento.
Testar também SEM cabeçalho de geo, com um IP de outro país no `x-forwarded-for`.

## PADRÃO da casa = visual do checkout padrão da casa (regra de 10/11/2026)

A skill é o **design system do checkout padrão da casa**
(extraído do CSS real e guardado em `modelos/checkout-base/`). Sem
print de referência novo, todo checkout premium nasce com este visual, trocando
só produto, textos, banner e (se pedido) a cor de destaque. Abrir o modelo
de referência antes de montar.

**Tokens (copiar pro `globals.css`):**
```css
--color-night:#fffcf6;      /* fundo creme */
--color-bone:#2a1b0f;       /* texto principal */
--color-mist:#7c6650;       /* texto secundário */
--color-plum:#4a2308;
--color-gold-soft:#ffc65c; --color-gold:#e8a31e; --color-gold-deep:#b26a00;
/* fontes: títulos Cormorant Garamond (serifa, peso leve, grande) · corpo/inputs Inter */
.btn-gold{letter-spacing:.01em;color:#1a1208;background:linear-gradient(100deg,#ffc65c,#e8a31e 50%,#b26a00);
  border-radius:999px;padding:1.05rem 2.4rem;font-weight:600;position:relative;overflow:hidden;
  box-shadow:0 18px 45px -18px #e8a31ebf;transition:transform .25s,box-shadow .25s}
.btn-gold:hover:not(:disabled){transform:translateY(-2px);box-shadow:0 24px 60px -18px #e8a31ee6}
.btn-gold:after{content:"";position:absolute;inset:0;pointer-events:none;transform:translate(-120%);
  background:linear-gradient(100deg,#0000 20%,#ffffff80 50%,#0000 80%);animation:sheen 4.5s ease-in-out infinite}
.checkout-page{isolation:isolate;min-height:100dvh;position:relative}
.checkout-page:before{content:"";position:fixed;inset:0;z-index:-1;background:
  radial-gradient(60rem 40rem at 50% -10%,#e8a31e1a,transparent 70%),
  radial-gradient(50rem 40rem at 5% 70%,#b26a0014,transparent 70%),var(--color-night)}
```
**Receita visual:** coluna única estreita (~`max-w-xl`), margens generosas;
eyebrow dourado em caixa-alta com tracking largo + barra fina de gradiente
dourado (`gold-deep → gold-soft`); título centrado em Cormorant; subtítulo em
`mist`; campos Inter arredondados (`rounded-xl`), fundo bege `#f7f4ee`, borda
dourada translúcida, placeholder em `mist`; rótulo acima em Inter 500; botão
principal SEMPRE `.btn-gold` pílula com brilho (`sheen`); cartões brancos/bege
com borda fina `gold/25` e `rounded-2xl`; caixa de segurança com ✓ ("Datos
cifrados / No guardamos tu tarjeta"). Nada de preto puro, nada de dark.

**Sempre junto em todo checkout premium:**
- **Fluxo de compra (premium):** tudo numa coluna só, visível desde o começo, nesta ordem: **nome · e-mail · telefone** (telefone com bandeira + DDI; sem botão "Continuar"; o formato é validado ao clicar em comprar) → **order bumps** ("Aproveite e adicione", checkbox desmarcado, ela marca ou não) → **forma de pagamento** (forma padrão do país pode vir marcada, mas **fechada**; os campos da forma só aparecem ao clicar, logo abaixo dos blocos — **nada aberto por padrão**, regra 26/11/2026) → **botão de compra** (`.btn-gold`, grande, largura total, logo abaixo, com "acceso inmediato por e-mail · garantía X días" embaixo). **🛑 REGRA FIXA (regra de 10/11/2026): o pedido/cobrança (POST pro gateway/API) é criado UMA ÚNICA VEZ, no clique em comprar.** Escolher forma de pagamento, marcar/desmarcar bump e digitar dados NÃO criam pedido; só atualizam a tela (valores locais). Nada de gerar pedido ao escolher o método e gerar outro ao marcar o bump (isso duplicava pedido e é proibido). Botão de compra trava (disabled + flag) assim que clica, pra não duplicar com duplo clique. Evento InitiateCheckout também só nesse clique. Se o código antigo (ex.: `CheckoutHotmartTeste`) cria cobrança ao escolher método ou refaz ao marcar bump, remover. **Marcou/desmarcou um bump, tudo recalcula na hora:** preço do cabeçalho (e o riscado), linha do bump em "Tu pedido", total e o valor no botão de compra. Modelo: `modelos/checkout-base/index.html`.
- **Sem timer/contador por padrão (regra de 20/11/2026):** o checkout nasce **sem** barra de contagem; só entra se a pessoa pedir explicitamente para aquela oferta. Quando pedido: regressivo e SEM memória (10:00 → 00:00, **reinicia em 10:00** a cada entrada/recarga), nunca prazo fixo/absoluto e nunca persistir o tempo (sem localStorage/cookie/sessão).
- Barra de urgência vermelha full-bleed (padrão Hotmart) — **só se o timer for pedido**: contador `00:10:00` (10 min) + ícone de cronômetro + "Discount available for a limited time only" traduzido. **Nunca `position:sticky`** (26/11/2026): presa no topo ela cobria o nome/preço do produto ao rolar, principalmente no desktop; a faixa rola junto com a página.
- Garantia 7 dias BR / 15 dias internacional; "Acesso imediato por e-mail".
- Banner com 1 seta pequena pra baixo no rodapé da imagem, apontando pra parte branca do checkout.
- **Confiança (premium) = ícone PRETO + texto**, caixa `rounded-xl border-black/10 bg-neutral-50` na coluna do resumo, abaixo de "Tu pedido": Privacidad ("Tu información 100% segura") · Compra segura ("Ambiente seguro y autenticado") · Contenido aprobado ("100% revisado y aprobado"), traduzidos pro mercado. **Nada de azul e nada do estilo Hotmart no premium** — o visual azul com cards e a barra Hotmart só vão no checkout do Hotmart. O resto (visual e comentários) é igual ao do padrão da casa. Modelo: `modelos/checkout-base/index.html`.

## Regra de identidade visual: clone exato por padrão

Quando o usuário pede "checkout premium" ou manda um print pra clonar, é
**clone visual EXATO** — mesma paleta de cor, mesma tipografia, mesmo
espaçamento/formato de card, bumps, abas de pagamento, tudo igual ao print de
referência. Só troca produto/oferta/banner/texto. **Nunca adapte a paleta pro
tema/identidade visual do projeto por conta própria** — isso é uma decisão à
parte que o usuário pede explicitamente ("faz com a cor/identidade do
produto"), nunca a leitura padrão do pedido. Confirmado em sessão anterior
(14/09/2026): o clone saiu no tema dark/gold do resto do site em vez do
cream/branco/laranja do print de referência, e o usuário corrigiu na hora.

## Antes de escrever código: levantar o projeto

Nunca escreva o componente sem primeiro achar isto no projeto (procure, não
pergunte tudo de cara — só pergunte o que não achar no código):

| Precisa saber | Onde costuma estar |
|---|---|
| Título e preço do produto | `lib/pricing.ts` ou equivalente — função tipo `price()`/`comparePrice()`, nunca hardcode um número |
| Se há order bump/add-on já modelado | mesmo arquivo de pricing — um SKU secundário com preço e `compareAt` |
| Copy REAL do order bump | outro componente que já vende o mesmo bump (modal de upsell, página de oferta) — nunca inventar a descrição |
| País/gateway de pagamento | lib tipo `lib/country.ts` (`isMx`, `country.gateway`) — determina os métodos de pagamento a mostrar |
| Componente de popup de saída (exit-intent) já existente | procure por "exit", "rescate", "resgate" nos componentes — REUSE, não recrie |
| Fotos/depoimentos reais já usados no site | lib tipo `lib/testimonios.ts` ou pasta `public/testimonios/` — nunca "Cliente Ejemplo" |
| Banner de produto já existente | componente tipo `BannerProducto` — pode ter largura travada pra outro contexto, ver seção 2 abaixo |

Se qualquer um destes já existir no projeto, **reaproveite** — a skill inteira
é sobre reduzir trabalho reaproveitando o que o projeto já validou (copy,
preço, popup, fotos), não sobre escrever tudo do zero com dados inventados.
Só pergunte ao usuário o que genuinamente não existe ainda (ex.: se não há
nenhum componente de exit-offer, pergunte se ele quer um).

## Anatomia do checkout

De cima pra baixo, nesta ordem:

1. **Barra de urgência full-bleed — OPCIONAL (padrão desde 20/11/2026: SEM contador/timer).**
   Só montar se a pessoa pedir explicitamente para aquela oferta; nesse caso, largura de toda a
   janela (fora do container do card), contador regressivo + texto curto. Gradiente com
   cor de urgência (vermelho tipicamente), ícone de relógio de verdade (não
   lupa/ampulheta — um `<circle>` com um ponteiro simples já resolve).
   **Se pedido:** timer de **10 minutos**, formato
   `HH:MM:SS` (`00:10:00`), texto "Discount available for a limited time only"
   traduzido pro idioma do mercado (PT-BR "Desconto disponível por tempo
   limitado", ES "Descuento disponible por tiempo limitado"). Nunca "¡Aprovecha
   esta oferta!" nem 15 min.
2. **Banner do produto** — imagem 16:9 colada direto no topo do card branco
   (sem gap entre banner e card: banner com `rounded-t-2xl`, card com
   `rounded-b-2xl border-t-0`, emendados). Ver seção "Não pule isto" #2 sobre
   por que não dá pra sempre reusar um componente de banner já existente.
3. **Header do card**: nome do produto em destaque — cor de marca (dourado,
   azul, o que for a paleta do projeto), NUNCA preto puro, que não chama
   atenção nenhuma. Preço à direita com comparação riscada. Selo de garantia
   (verde, com ícone de escudo) logo abaixo do nome — este selo é fácil de
   esquecer e o usuário vai notar a falta. **Garantia sempre igual ao produto:**
   Brasil 7 dias, internacional 15 dias. Entrega: segundo selo ao lado do de garantia, mesma pílula da garantia porém **cinza** (`rounded-full border-neutral-200 bg-neutral-100 text-neutral-600`; a garantia continua verde), ícone de envelope + "Acceso inmediato por e-mail" (traduzido pro mercado). Os dois selos ficam lado a lado (flex-wrap), **acesso por e-mail à esquerda, garantia à direita**, logo abaixo de "Pago único · Acceso de por vida".
4. **Dados do comprador no começo — nome, e-mail e telefone (regra de 26/11/2026).**
   Os três ficam juntos, antes de bumps e pagamento. O telefone é o controle
   `[bandeira + DDI] | [número]` (print `(imagem de referência não incluída: ver `low-ticket/references/REFERENCIAS-VISUAIS.md`)`): começa no país
   do comprador, acompanha a troca de país (bandeira, DDI e máscara) e envia E.164.
   Substitui a lição antiga do "só e-mail" do padrão Hotmart: no checkout próprio a
   identificação vem completa. Capture o e-mail cedo (onBlur) — ver "Não pule isto" #4.
5. **Order bump** — card com checkbox **DESMARCADO por padrão, SEMPRE** (a pessoa
   marca se quiser; nunca vem pré-marcado — regra, 09/11/2026), foto pequena (56×56 aprox.) do que está
   sendo oferecido, título, descrição curta, preço riscado + com desconto.
   Ver seção "Não pule isto" #1 e #5 sobre a foto e o copy.
6. **Forma de pagamento — blocos no PADRÃO CAKTO (regra de 25/11/2026, vale em todo modelo).**
   Os métodos dependem do país/gateway do projeto (nunca hardcode um par fixo; ver a tabela de
   gateways abaixo), mas o VISUAL é sempre este:
   - **Grade de blocos iguais** (`grid-cols-2`/`grid-cols-3`), cantos arredondados, borda cinza
     clara, **ícone em cima e nome embaixo**, nome no idioma do checkout.
   - **Ícone MONOCROMÁTICO PRETO**, um por forma, inclusive Google Pay, Apple Pay, MB WAY, PayPal,
     Pix e Mercado Pago. **Nunca logo colorido, nunca bandeiras de cartão** (Visa/Master/Amex).
   - **Cartão de crédito e cartão de débito são DOIS blocos separados**, cada um com ícone de cartão.
   - **Selecionado = bloco preenchido com a cor do checkout e ícone e nome BRANCOS** (o SVG usa
     `currentColor`, então a troca é só de cor). Não selecionado = fundo claro, ícone preto. O
     verde que aparece nos prints da Cakto é só o bloco selecionado.
   - **Nada aberto por padrão** (regra 2/3 do padrão aprovado): a forma padrão do país pode vir
     marcada, mas fechada. Ao **clicar** numa forma com campos, eles abrem **logo abaixo dos blocos**
     — no Cartão: número, nome no cartão, validade, CVV e parcelas; no MB WAY/telefone: o telefone.
     Número/validade/CVV só dentro do elemento seguro do gateway (Stripe Elements / SDK),
     **nunca input próprio**. Print: `(imagem de referência não incluída: ver `low-ticket/references/REFERENCIAS-VISUAIS.md`)`.
   - **Ícones prontos:** `assets/pay-icons/` desta skill (cartão, débito, Apple Pay, Google Pay,
     PayPal, Mercado Pago, Pix, boleto, MB WAY, Multibanco, OXXO, SPEI, PSE, Nequi e banco para
     transferência). Copie para `public/` do projeto e use o MESMO componente de ícone no checkout e
     em qualquer painel. Referência ao vivo: um checkout da Cakto, trocando de país.
   - Texto puro sem ícone continua proibido.
7. **Resumo + CTA** — em desktop, coluna própria `sticky` ao lado do
   formulário (`md:grid-cols-[1fr_20rem]` é um bom ponto de partida).
   Soma produto + bumps marcados, botão "Comprar agora" no fim.
8. **Prova social** — bloco de avaliações com fotos e nomes REAIS já usados
   no projeto (nunca avatar genérico), estrelas variando entre 4 e 5 (nunca
   100% cinco estrelas — fica óbvio que é fabricado). Contador de clientes
   com número não-redondo (`700 + random(180)` por exemplo, fixado uma vez
   por sessão) — "Más de 1.000" ou "500+" lê como placeholder de template.
9. **Notificação fake de compra recente** — toast fixo no canto (superior
   direito costuma incomodar menos que inferior esquerdo, que colide com
   widgets de chat), aparecendo em ciclos de ~10-15s, nomes e cidades
   variados sem dado real de ninguém.
10. **Popup de saída (exit-intent)** — se o projeto já tem um componente pra
    isso, PLUGUE nele em vez de recriar (ver "Não pule isto" #3). Se não
    tem, pergunte antes de escrever um do zero.
11. **Selos de confiança no rodapé** — criptografia/PCI DSS, links de
    política (podem não ser funcionais num protótipo), ícone de cadeado.

## Principal, bump e upsell SEPARADOS (regra de 19/11/2026) — vale em TODO modelo

**REGRA FIXA, independente do modelo e do gateway:** checkout-base, premium local, estilo Cakto, internacional
Stripe/PayPal (com cartão pelo link ou na página), Mercado Pago, qualquer um que nasça desta skill. Modelo novo
herda; nenhum modelo pode sair sem isso. Gateway de terceiro (Hotmart, Wiven etc.) não é premium: ali vale a
matriz de `low-ticket/references/CHECKOUT-BUMP-UPSELL.md`.

O premium é o checkout que NÓS controlamos, então a separação sai daqui. Regra: o pedido guarda `items[]` =
`{ sku, name, role, amount }` com `role` ∈ `front | bump | upsell | downsell`; a soma dos `amount` fecha com o total
cobrado. Marcar bump só atualiza a tela; no clique o pedido nasce com os itens congelados.
- **Bump (mesmo pagamento):** item extra da preferência (MP) ou `line_items` (Stripe) E os itens viajam pro
  Trackeador: MP grava `metadata.items` na preferência; Stripe/PayPal manda `items` no espelho `generic`.
- **Upsell/downsell (pagamento novo):** espelho com `order_id` = pedido PAI, `is_upsell: true`, `role: upsell`.
  Nunca venda solta sem pai.
- **Achado 19/11/2026:** o painel mostrava só o produto básico em venda com bump (MP), e o preset `generic` do
  Trackeador também ignora `items`. Sem a conexão mapear `items`/`item_role`/`item_amount`, o bump some. Detalhe,
  matriz de TODOS os gateways e prova (`trackeador bumps`): `low-ticket/references/CHECKOUT-BUMP-UPSELL.md`.
- Checkout premium novo só está pronto com compra de teste (bump + upsell) aparecendo separada no Trackeador.
- **Modelos já existentes fora desse contrato** (corrigir quando forem mexidos ou ao subir nova oferta):
  `modelos/checkout-internacional-hotmart` (manda `items` no espelho, mas a conexão `generic` precisa mapear),
  `OFERTAS/Oferta Exemplo E/site/server/checkout.mjs` (MP, ainda sem `metadata.items`; é a "implementação de
  referência" da skill `mercadopago-checkout`, então copiar de lá propaga a lacuna).

## Gateways de pagamento por país — nunca hardcode

Antes de escrever os dois botões de "Forma de pago", confirme qual gateway o
projeto usa. Descobrir isso tarde (depois de já mostrar os métodos errados
pro usuário) é o erro mais caro desta lista:

| País/gateway | Métodos típicos lado a lado |
|---|---|
| México, XPag (sem cartão) | SPEI (transferência) / OXXO (efectivo) |
| Argentina, Mercado Pago | Tarjeta débito o crédito (via Mercado Pago) / Transferencia manual |
| Brasil, PIX-first | PIX / Cartão de crédito |
| Internacional, Stripe (checkout próprio) | Cartão (Payment Element incorporado) / Apple Pay / Google Pay / PayPal — ver `stripe-checkout/references/ROTEIRO-NOVO-CHECKOUT.md` |

Leia a variável/lib de país do projeto (`isMx`, `country.gateway` etc.) e
renderize condicionalmente — nunca um par de botões fixo, mesmo que o
primeiro teste tenha sido só num país.

## Não pule isto — erros que já aconteceram

**1. Imagem gerada por IA salva com extensão errada quebra o Next Image.**
Se a imagem do order bump (ou qualquer imagem) foi gerada via
`gpt-imagem-playwright`, ela normalmente baixa como PNG. Salvar esse
arquivo como `.jpg` faz o otimizador de imagem do Next servir a resposta
com `Content-Disposition: attachment` (mismatch de tipo declarado vs real)
— o navegador nunca pinta a imagem, ela simplesmente não aparece, sem erro
visível no console. Sempre rode `file <caminho>` antes de referenciar o
arquivo no componente, e use a extensão que bate com o que `file` disse.

**2. Um componente de banner "pronto" pode ter largura travada pra outro
contexto.** Se o projeto já tem um `BannerProducto` (ou nome parecido),
olhe o CSS dele antes de reusar — pode ter um `max-w-xs`/`max-w-sm` pensado
pra ficar ao lado de um resumo em outro layout, e aqui ele prenderia o
banner inteiro na largura de mobile mesmo em desktop. Nesse caso não lute
contra o componente: monte o `<Image fill>` direto, na largura do
container deste checkout.

**3. Reuse o popup de saída existente em vez de recriar.** Se o projeto já
tem um componente de exit-offer (geralmente chamado algo como
`CheckoutExitOffer`), ele já escala sozinho com o carrinho/bump e já tem o
copy testado — plugue nele. Escrever um popup novo do zero duplica lógica
de preço que só existe corretamente num lugar do projeto.

**4. Capture o email ANTES do clique em comprar, não só no submit.** O
motivo é remarketing: se a pessoa preenche o email e fecha a aba sem
terminar, sem uma captura antecipada esse email nunca chega a lugar
nenhum. Dispare a captura no `onBlur` do campo de email (chamando uma API
que persiste o email associado ao lead, não só o `submit` do formulário) —
não trave essa chamada atrás do clique final.

**5. O copy do order bump tem que bater com o produto real, não pode ser
inventado.** Se já existe outro lugar no projeto vendendo o mesmo add-on
(um modal de upsell, uma seção de oferta), a descrição do bump no checkout
precisa contar a MESMA história — texto solto que soa bem mas não bate com
o que o produto realmente entrega é a primeira coisa que o usuário vai
pegar na revisão.

**6. Fotos e nomes de depoimento têm que ser reais e do MERCADO certo.** Se
o projeto atende mais de um país/mercado, cada mercado tem seu próprio set
de fotos/nomes (não misture uma cliente mexicana no checkout argentino) —
procure a lib de depoimentos existente e monte um set por mercado, nunca
"Cliente Ejemplo" genérico.

**7. Ícone de marca conhecida (Mercado Pago, PayPal, Google Pay...) parte do
desenho oficial — nunca gerado por IA nem redesenhado do zero. Nos blocos de
pagamento ele aparece em PRETO monocromático (padrão Cakto, item 6 da
anatomia); use os de `assets/pay-icons/`.** O texto abaixo vale para achar
um desenho que ainda não esteja lá (depois converta para preto/`currentColor`). Um logo gerado sai deformado e é uso indevido de
marca registrada; mas esconder a marca por completo também erra pro outro
lado — em mercados onde ela é muito reconhecida (Mercado Pago na
Argentina), NOMEAR o gateway aumenta confiança em vez de reduzir, o
oposto do que parece intuitivo. Pra achar o SVG oficial: baixe a home do
site oficial do gateway (`curl` com `-A` de browser) e grep por
`logo.*\.(svg|png)` nos assets referenciados — geralmente aparece um link
pra CDN própria da marca (ex.: `http2.mlstatic.com/.../logo-mercadopago.svg`
pro Mercado Pago). Salve em `public/checkout/` e referencie com
`next/image`. Método sem marca própria (transferência, débito/crédito
genérico) não tem esse problema: aí sim vale ícone neutro desenhado.

## Referências

- **PADRÃO APROVADO (ler antes de montar):** `references/PADRAO-CG-APROVADO.md` — as 5 regras
  (país com bandeiras, blocos de pagamento + cartão aberto, forma padrão do país, nome+telefone no
  começo, país→textos) com a tabela de padrão por país e o **checklist de QA celular + desktop**.
  Código de componente: `references/componentes-padrao.md`.
- **Prints da pessoa:** `(imagem de referência não incluída: ver `low-ticket/references/REFERENCIAS-VISUAIS.md`)`, `(imagem de referência não incluída: ver `low-ticket/references/REFERENCIAS-VISUAIS.md`)`,
  `(imagem de referência não incluída: ver `low-ticket/references/REFERENCIAS-VISUAIS.md`)`.
- **MODELO OFICIAL (abrir primeiro):** `modelos/checkout-base/index.html` (+ `assets/`: CSS e fontes originais do padrão da casa). Cópia fiel do padrão da casa com os ajustes da pessoa (selos acesso por e-mail + garantia, seta no banner, confiança em ícone preto, fluxo nome/e-mail/telefone → bumps → pagamento → botão de compra, recálculo ao marcar bump). Qualquer checkout premium novo parte dele; a implementação em React segue o mesmo visual. Desde 26/11/2026 ele já traz o seletor de país com bandeiras, o telefone com DDI e os campos da forma abrindo ao clicar (nada aberto por padrão). **Atenção (regra 20/11/2026):** o modelo ainda traz a barra de timer (`#timer`, 10 min) de antes; no checkout novo, **remover esse bloco** (HTML + CSS + JS) salvo pedido explícito da pessoa para usar timer.
- **Preset estilo Cakto:** `modelos/checkout-estilo-cakto/` já implementa o padrão aprovado
  (seletor com bandeiras, nome/e-mail/telefone, campos da forma abrindo ao clicar, nada aberto por padrão).
- **Preset Hotmart internacional:** `modelos/checkout-internacional-hotmart/` (`/` cartão na página,
  `/stripe` cartão no link) — nome/telefone no topo, cartão aberto no preset de página.

- `references/exemplo-componente.md` — trecho comentado do componente que
  originou esta skill, com a estrutura completa de JSX pra copiar como
  ponto de partida (adaptar cores, textos e gateway ao projeto atual).
- Skill `gpt-imagem-playwright` — gerar a foto do order bump quando o
  projeto ainda não tiver uma pronta.
- Skill `banner-checkout-gpt` — gerar a arte do banner (16:9) quando o
  projeto ainda não tiver uma, incluindo o que precisa estar queimado na
  imagem (título, garantia 7d BR/15d fora, acesso imediato por e-mail, acesso vitalício, seta pequena no rodapé).

> **Selo de garantia (10/11/2026):** sempre imagem gerada no GPT no padrão dourado — ver `imagens-pagina-low/SKILL.md` §"SELO DE GARANTIA". Nunca CSS/HTML.
