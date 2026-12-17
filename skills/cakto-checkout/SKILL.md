---
name: cakto-checkout
description: Cadastra e opera produto/oferta na Cakto (app.cakto.com.br) — gateway nacional (Cakto Pay, BR) e internacional (Cakto Commerce OÜ, Estônia, 190+ países/135 moedas). Tem API REST própria com OAuth2, usada por script, sem precisar de browser pra criar produto/oferta. Use quando o usuário pedir para criar produto/oferta na Cakto, checkout Cakto, vender internacional pela Cakto, ou mencionar Cakto, Cakto Pay, Cakto Commerce, Cakto API, CaktoMCP.
---

> **REGRA FIXA (10/11/2026; preço e membro atualizados 23/11/2026), vale em TODO checkout:** (1) order bump **"Upgrade Básico → Completo"** obrigatório no checkout do Básico (1º bump, produto próprio, libera o Completo); (2) **ofertas de membro** criadas neste gateway **no mesmo ato do cadastro**, para tudo que a pessoa ainda não tem, como **oferta SEPARADA da oferta do funil** (nunca reaproveitar a oferta do funil como « membro »), nome `<item> - Área de Membros`, redirect `/painel`, preço pela **`low-ticket/references/ESCADA-DE-PRECO.md` §5** (1 degrau abaixo do MENOR preço do item no funil, bump incluso; **piso internacional 2,90**; **nunca empata** e **nunca sobe** se já existe); Brasil = tabela BR fixa, piso de membro R$ 9,90; (3) upsell/app no topo da área de membros (internacional: 1 degrau abaixo do upsell pós-compra + 2 dias grátis; Brasil: preço de sempre) (Stripe; sem Stripe, este mesmo checkout). Tudo nos 2 webhooks (entrega + Trackeador). **Passo a passo com prova: `low-ticket/references/CHECKLIST-PRODUTO-NOVO.md` (passo 4).** Regra completa: `area-membros-netflix` › REGRA FIXA 10/11/2026.

# Cakto — checkout nacional + internacional

Pesquisado e testado em 29/10/2026 (conta da operação; login, e-mail e perfil: `_memoria/contas-e-codigos.md` → Cakto). Fonte: `docs.cakto.com.br`,
`cakto.com.br/cobertura`, `cakto.com.br/pagamentos` — reconfirmar se algo não bater (preço/taxa muda rápido).

## Quando usar

- Oferta nova ou existente que vai vender fora do Brasil (190+ países) sem trocar de gateway.
- Criar produto/oferta/checkout via **API** (preferir isso, não Playwright — ver "Como operar" abaixo).
- Dúvida de taxa, método de pagamento por país, ou cobertura.

## Perfil e credenciais

- Perfil de browser e porta: `_memoria/contas-e-codigos.md` → Cakto — só pro login inicial / 2FA /
  tarefas que a API não cobre. `~/.claude/bin/browsers.sh <perfil>`
- Login: **sem senha por padrão** (magic link) ou **com senha + código de 6 dígitos por e-mail**
  (toggle "Login com senha" na tela). Conta usa 2FA por e-mail sempre — não tem como pular.
  - E-mail de recebimento do código, webmail e perfil de navegador: `_memoria/contas-e-codigos.md` →
    Cakto (credenciais em `<COFRE-DE-CREDENCIAIS>`).
  - **O e-mail do código NÃO cai na caixa de entrada nem no spam: fica na pasta « support » do webmail** (aviso da pessoa, 13/11/2026).
  - **Código expira rápido** (~60-90s) — entre pegar no e-mail e digitar na Cakto, não demorar.
    Se digitar e der "código inválido", é porque pegou um e-mail de tentativa anterior: clicar
    "Reenviar Código", esperar os ~90s de cooldown, abrir o e-mail **mais recente** de novo.
- Credenciais em `<COFRE-DE-CREDENCIAIS>`:
  - `CAKTO_EMAIL` / `CAKTO_PASSWORD` — login do painel.
  - `CAKTO_CLIENT_ID` / `CAKTO_CLIENT_SECRET` — chave de API "low-ticket-skill" (escopos: leitura,
    escrita, produtos, pedidos, ofertas). Criada em Integrações → Cakto API → Criar Chave API.
    **O client_secret só aparece uma vez na tela** — se perdeu, cria chave nova (não tem como recuperar).
  - Atenção ao copiar client_secret da tela/print: fonte confunde `O`/`0` e `l`/`1`/`I` — preferir
    clicar no botão "Copiar" e ler clipboard, ou pegar pelo snapshot de acessibilidade (texto puro),
    nunca transcrever de imagem a olho.

## Como operar: API, não Playwright

A Cakto tem **API REST pública com OAuth2** (`docs.cakto.com.br`) que cobre criar produto, criar
oferta, listar produtos, ver pedidos. **Usar a API pra isso — não abrir browser.** Playwright só serve
pra: login inicial, pegar/criar a chave de API, e o que a API não expõe (configurações visuais do
checkout, Integrações de app, etc.).

### Autenticação (token OAuth2)

```bash
set -a; source <COFRE-DE-CREDENCIAIS>; set +a
curl -s -X POST https://api.cakto.com.br/public_api/token/ \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "client_id=$CAKTO_CLIENT_ID" \
  -d "client_secret=$CAKTO_CLIENT_SECRET"
# → {"access_token": "...", "expires_in": 36000, "token_type": "Bearer", "scope": "..."}
```

Token dura 10h (`expires_in: 36000`). Guardar em variável, usar em todo request:
`Authorization: Bearer <access_token>`.

**Não usar `grant_type` no body** — a Cakto não segue esse campo padrão OAuth2, só `client_id` +
`client_secret`. Mandar `grant_type` devolve `{"error": "unsupported_grant_type"}`.

### Criar produto

```bash
curl -X POST https://api.cakto.com.br/public_api/products/ \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Nome do produto",
    "description": "Descrição",
    "price": "27.90",
    "salesPage": "https://minhaoferta.com",
    "contentDeliveries": [],
    "paymentMethods": []
  }'
```

Resposta traz `id` e `short_id`. **Não existe endpoint "criar checkout" separado** — ao criar o
produto, a Cakto já gera checkout + link de pagamento automático. Pegar o link:

```bash
curl https://api.cakto.com.br/public_api/products/{id}/checkouts/ \
  -H "Authorization: Bearer $TOKEN"
# checkout com "default": true é o padrão
```

### Criar oferta (preço alternativo DO MESMO produto — não é order bump, ver seção própria abaixo)

```bash
curl -X POST https://api.cakto.com.br/public_api/offers/ \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"product": "<id do produto>", "price": "17.90", "name": "...", "currency": "USD", "type": "unique"}'
```

`product` tem que ser id de produto **já criado na mesma conta** — senão 400
`{"detail": "Produto não encontrado."}`. **Oferta não herda a moeda do produto** — se o produto é
USD e a oferta vai sem `currency`, nasce em BRL (bug de app real, 29/10/2026: criei 4 ofertas de
teste sem `currency` e todas saíram em reais num produto que devia ser dólar — tive que deletar e
recriar). Link público de pagamento: `https://pay.cakto.com.br/{id_da_oferta}`.

### O modelo real (confirmado na doc + testado): Produto → Oferta → Checkout → Order Bump

```
Produto (name/description/price/currency/type) ──> Oferta padrão (nasce junto)
                                                 ──> Checkout padrão (nasce junto, sempre existe 1 default:true)
Oferta ──> link público: pay.cakto.com.br/{id_da_oferta}
Order Bump ──> é OUTRO PRODUTO inteiro, linkado ao principal por POST /products/{id}/bumps/
              {"product": "<id do produto complementar>", "offer": "<id da oferta dele>"}
```

- **REGRA FIXA (14/11/2026) — planos do mesmo funil = ofertas do MESMO produto:** básica,
  completa e oferta de saída (downsell) são **ofertas do mesmo produto**. Nunca criar um
  produto separado para a completa/oferta mais cara. Criar oferta já a adiciona à lista
  `offers` do checkout padrão do produto (`PATCH /products/{id}/checkouts/{cid}/` com
  `name`+`offers`+`default` para ajustar). Order bump continua produto próprio (item
  complementar), não oferta do principal. **Limite medido:** o checkout mostra o nome do
  PRODUTO (a oferta não tem título próprio na tela) e os bumps são do PRODUTO — então uma
  oferta "completa" no mesmo produto herda o nome do produto e todos os bumps dele. Antes de
  promover a oferta completa a link público, avisar a pessoa desse efeito e decidir com ela.
  **Produto separado que já exista: desativar, nunca apagar** — o produto continua cadastrado e
  no webhook de entrega para compras antigas (ver « Migração »).
- **Criar produto já cria oferta padrão + checkout + link de pagamento** — não existe endpoint
  "criar checkout" separado.
- **Order bump NÃO é uma oferta do mesmo produto.** É um produto PRÓPRIO (com sua própria oferta),
  anexado ao checkout do produto principal via `POST /public_api/products/{id_do_produto_PRINCIPAL}/bumps/`.
  Erro real já cometido nesta skill: tratei "upgrade/downgrade" e "combo" como ofertas do mesmo
  produto — isso é certo pra VARIAÇÃO DE PREÇO do mesmo item (ex.: entrada $5,90 vs combo $12,90
  do mesmo kit), mas pra um **item complementar de verdade** (ex.: order bump separado tipo
  "Environment Pack"), precisa ser produto novo + vínculo por `bumps/`.
- Campos do order bump: `offer` (id da oferta a exibir), `referencePrice` (preço riscado), `cta`,
  `title`, `description`, `position` (ordem no checkout), `showImage`. **REGRA FIXA
  (14/11/2026): todo order bump sai SEMPRE com imagem do produto → `showImage: true` e a
  imagem do produto-bump preenchida.** Bump sem imagem não aparece; usar a capa/mockup que já
  existe na pasta da oferta (ou gerar no GPT no visual do produto e no idioma do mercado).
- Mesma oferta não pode virar bump duas vezes do mesmo produto → 400
  `{"detail": "Oferta já cadastrada como order bump deste produto."}`.

### Vender em dólar (internacional) — regras reais, testadas 29/10/2026

- **13/11/2026 — só BRL e USD:** `currency: "EUR"` volta 400 `"Para vender no exterior, crie o produto em dólar (USD)."` Oferta em euro (França etc.) = produto em USD; o preço em USD é decisão da pessoa. Chamadas por Python/urllib precisam de `User-Agent` de navegador (UA padrão → 403 no token); nunca `curl` direto no Overclock (hook bloqueia).

- **A moeda se define SÓ na criação do produto**, com `"currency": "USD"`. Não dá pra editar depois
  — tentativa de PUT/PATCH com `currency` diferente volta 400
  `"A moeda não pode ser alterada após a criação do produto."`. Pra vender o mesmo conteúdo em
  BRL e USD, cria **dois produtos**, um em cada moeda.
- **Só pagamento único em dólar.** `"type": "subscription"` num produto USD é recusado:
  `"Assinatura não está disponível para produtos internacionais."`.
- **Preço mínimo: US$ 1,00** no produto em dólar (contra **R$ 5,00** no produto em BRL — o exit
  popup a US$4,90 que a pessoa pediu bateu nesse chão quando criei sem moeda, por isso o erro
  "O preço mínimo é R$ 5.00" apareceu num preço que devia ser dólar).
- **Oferta e order bump de produto em dólar têm que ser dólar também** — sem `currency: "USD"` no
  corpo, a API recusa com `"A oferta deve ter a mesma moeda do produto."` / `"O order bump deve
  ter a mesma moeda do produto."`.
- **Não manda `paymentMethods` num produto em dólar** — a Cakto resolve sozinha pelo país do
  comprador; se mandar, é ignorado em silêncio com um aviso em `warnings` na resposta.
- O checkout internacional identifica país pela conexão do comprador (pode trocar no seletor), abre
  no idioma do país (inglês se o país não tem idioma definido), mostra preço convertido pra moeda
  local em países com cobrança local (ex. peso mexicano) ou em dólar nos demais/PayPal. Documento
  (CPF/equivalente) só é pedido em países que exigem (Argentina, Colômbia).
- **Venda em dólar entra em saldo separado** do saldo em reais — converte ou saca (Payoneer) à parte
  no Financeiro do painel.

### REGRA FIXA (15/11/2026): conversão EUR → USD por tipo de item

A Cakto só cadastra a oferta internacional em USD. Converter o preço em EUR com a cotação **da própria Cakto**, considerando o spread e o método de pagamento; conferir no checkout público em francês/EUR. A cotação muda, portanto valores USD de um dia não são tabela permanente.

| Tipo | Preço a cadastrar na Cakto |
|---|---|
| Principal básico, upgrade do popup do clique, completo | EUR convertido para USD **menos US$ 0,90** (subtração fixa decidida pela pessoa em 15/11) |
| Oferta de saída e oferta de desconto do popup de saída | EUR convertido para USD **sem subtrair taxa**; arte, texto e oferta devem mostrar o preço-base definido pela pessoa |
| Order bump | EUR convertido para USD **sem subtrair taxa**; a fee não é cobrada outra vez por bump |

**Fato medido em 15/11/2026:** o checkout público ainda exibiu « Service fee » de **US$ 0,99** por compra. A subtração decidida de US$ 0,90 não remove nem altera essa taxa da Cakto. Por isso, registrar **preço cadastrado + fee exibida + total efetivo** para cada oferta, inclusive as de saída; se o total superar o preço anunciado, informar a diferença. Nunca afirmar que o total bate com a página sem leitura pública. Para bumps, marcar cada item e conferir o acréscimo no total.

**Não confundir os dois números:** a **subtração da regra é fixa em US$ 0,90**; os **US$ 0,99** são a taxa que a Cakto soma sozinha no checkout. Nunca subtrair 0,99 (regra antiga de 13/11, revogada) — ela deixava o plano 0,09 abaixo do alvo. Aplicar 0,90 e depois conferir o total real.

**Exemplo medido no checkout público em 15/11/2026** (país France, cartão; `fx` USD→EUR 0,90602188, spread 3,30%; prova textual no arquivo local da oferta):

| Tipo | Cadastro USD | Item no checkout | Fee | Total efetivo |
|---|---:|---:|---:|---:|
| Principal básico | 5,40 | 5,06 € | 0,92 € | **5,98 €** |
| Upgrade do popup do clique | 7,54 | 7,06 € | 0,92 € | **7,98 €** |
| Completo | 12,88 | 12,06 € | 0,92 € | **12,98 €** |
| Oferta de saída | 5,24 | 4,90 € | 0,92 € | **5,83 €** |
| Oferta do popup de saída | 5,24 | 4,90 € | 0,92 € | **5,83 €** |

Os três planos fecham **0,08 € acima** do preço de página: é o efeito da fee de 0,99 menos a subtração de 0,90, ambos em dólar. As saídas anunciam o item a 4,90 €, mas o total cobrado é 5,83 €. **Não anunciar o total como o preço da página** enquanto a fee existir; registrar sempre a diferença. A soma das linhas já arredondadas pode variar 1 centavo do total (arredondamento interno da Cakto).

**Cálculo local medido em 14/11:** `item_local = round(round(price_usd × (1+spread), 2) × fx, 2)`, com spread 3,30% em cartão/Apple Pay e 0% em PayPal. `fx` é a cotação USD→EUR do checkout e expira em horas. A taxa é calculada em separado e o arredondamento do total pode diferir um centavo da soma das linhas exibidas. Para calibrar centavos, iterar preços USD e ler o checkout em francês (seletor « Change country » → France). O checkout é SPA e pode demorar a hidratar; preço antigo pode ficar em cache após editar.

**Prova antes de concluir:** conferir `https://pay.cakto.com.br/<id_da_oferta>` em USD e, para o mercado francês, em EUR. Anotar preço da oferta, Service fee, total e preço de cada bump marcado. Conferir também a imagem e os textos do popup de saída; preço fixo da pessoa prevalece sobre um percentual genérico de desconto quando os dois divergem.

**API:** atualizar oferta existente com `PUT /offers/{id}/` e corpo completo (`product`, `price`, `name`, `currency`, `type`, `default`); `PATCH` na oferta dá 405. Atualizar o preço do produto com `PATCH /products/{id}/`. Bump: `PATCH /public_api/bumps/{id}/` para `referencePrice`, título etc. Não alterar moeda de produto existente. Os planos básico, completo, upgrade e saída são ofertas do mesmo produto; bumps são produtos próprios. Produto antigo separado continua desativado, nunca apagado.

### Layout do checkout pela API (13/11/2026) — não precisa do painel
`GET/PATCH /public_api/products/{id}/checkouts/{checkout_id}/`: o campo `config` (`mobile` e `desktop`, cada um com `rows`, `extra`, `settings`) é o construtor visual inteiro. `PATCH` exige `name` (mande também `offers` e `default`). Linhas (`rows[].columns[].components[]`) com tipos `countdown`, `image`, `text`, `advantage`, `list`, `checkout`. Layout aprovado pela pessoa (20/11/2026): **só 2 linhas, nesta ordem: `image` (banner) → `checkout`** — **sem `countdown`/temporizador**; sem título « Finalisez votre commande », sem cartões de selo e sem lista de confiança (o banner já traz garantia/acesso). Guarde o JSON anterior antes de trocar. Garantia e imagem do produto continuam só no painel.

**Desligar um `countdown` que já existe (API, sem painel):** `GET` o checkout e guarde o JSON; monte o `config` sem os componentes `type:"countdown"` de `config.desktop.rows` **e** `config.mobile.rows` (descarte também a linha que ficar sem nenhum componente; não invente conteúdo) e mande o `config` inteiro no `PATCH` junto de `name`, `offers` e `default`. Confirme no `GET` de volta que não sobrou `countdown` em nenhum dos dois e prove no checkout público (`pay.cakto.com.br/<oferta>`, desktop e celular) que a barra não aparece. Não mexe em preço, ofertas, banner, formulário nem webhooks.

### Popup de saída do checkout pela API (14/11/2026) — REGRA FIXA
**Toda oferta na Cakto sai com o popup de saída ATIVO:** usar o preço de saída definido
para a oferta (padrão 30% de desconto, salvo preço fixo posterior da pessoa), **sem order bump**, com urgência (oferta válida só agora) e textos no idioma do
mercado. **A regra é da casa e vale para TODO gateway que tenha popup de saída no checkout**
(Wiven, Mundpay, Cooud, Hotmart, …), não só a Cakto — em cada um, usar o popup nativo e
conferir no ar. O popup mora no checkout, em `config.desktop.extra.exitPopup` **e**
`config.mobile.extra.exitPopup` (cada um tem o seu). Campos:
```json
{"type":"image","image":"<URL pública da arte>","offer":"<id da oferta com o desconto>",
 "title":"...","description":"...","actionLabel":"...","actionOnClick":"offer",
 "enabled":true,"url":null,"video":null,
 "textButtonColor":"#ffffff","backgroundButtonColor":"#0f7865"}
```
- Aplica com `PATCH /products/{pk}/checkouts/{cid}/` mandando `name`, `offers`, `default` e o
  `config` inteiro (basta trocar os dois `exitPopup`). Guardar o JSON anterior.
- `actionOnClick: "offer"` = o botão leva à oferta do campo `offer`; `"url"` usa `url`.
- **Sem bump no popup:** o popup é do checkout e o checkout carrega os bumps do produto; não
  existe campo de bump no popup. Para o popup sair sem bump, a oferta do popup precisa estar
  num checkout/produto sem bumps (ou o preço do popup já ser o único item). Se o popup abrir
  num checkout com bumps, avisar a pessoa.
- `image` tem que ser URL pública (CDN do checkout). Não há endpoint de upload documentado
  na API pública: subir a arte pelo painel (Personalizar checkout → popup) ou reusar uma
  imagem já no CDN. Conferir no painel depois de aplicar pela API.
- **Texto ≠ arte:** `title`, `description` e `actionLabel` são campos separados e vêm com
  placeholder em pt-BR («Temos uma oferta especial para você!» / «Escreva algo aqui…»).
  Trocar arte NÃO troca texto: reescrever os três no idioma do mercado, senão o popup abre
  em português no checkout estrangeiro.
- **Gatilho medido (14/11/2026):** no desktop abre na saída do ponteiro pelo topo — às vezes
  só na 2ª tentativa ou depois de alguns segundos na página. Na emulação mobile (iPhone 16,
  Chrome) NÃO abriu com voltar do navegador, rolagem rápida para cima nem troca de aba;
  testar num celular real antes de dizer que o mobile está quebrado.
- Sempre testar a saída no checkout público (desktop e mobile) e provar que o preço do popup
  é o com desconto e que não há bump somado.

### Migração: oferta com produto separado → ofertas no produto principal (14/11/2026)

Quando a oferta já tem um produto separado (completa/upgrade/saída) e a pessoa aprova reunir:

1. **Criar as ofertas dentro do produto principal** (`POST /offers/` com `product` do principal,
   mesma moeda, preço/config das atuais). Criar oferta já a adiciona ao checkout padrão; ajustar
   a lista e o `default` com `PATCH /products/{id}/checkouts/{cid}/` (`name`+`offers`+`default`).
2. **Mapear a entrega das ofertas novas** no servidor da área de membros ANTES de trocar link.
   **Manter os códigos velhos no mapa** como compatibilidade para compras antigas — nunca remover.
3. **Trocar todos os links de compra:** página (config de checkout), popup/downsell, painel e
   qualquer CTA. Confirmar que os parâmetros de rastreio (`_tkid`, `sck`…) seguem preservados no
   clique.
4. **Testar e publicar** pelo caminho habitual do site (rodar os testes do repo, commit, deploy).
5. **Confirmar que os checkouts novos abrem** e cobram o preço certo.
6. **DESATIVAR o produto antigo, nunca apagar.** A API não tem status « inativo » para produto (só
   `active`/`waiting_config`/`blocked`/`deleted`); a desativação não destrutiva é por **oferta**:
   `PUT /offers/{id}/` com corpo completo e `status: "disabled"` em todas as ofertas do produto
   antigo. Nunca usar `deleted`. Conferir que o link antigo passa a responder 404.
7. **Conferir que o produto antigo segue na lista dos webhooks** (entrega e Trackeador), para
   compras antigas continuarem entregando, estornando e dando chargeback.
8. **Atualizar o registro da oferta** (produtos, ofertas, ids, webhooks e o estado novo).

### Conexão Cakto no Trackeador (15/11/2026) — REGRA FIXA

Ao ligar o webhook da Cakto no Trackeador (ou criar conexão nova), o **`payload_mapping`** tem que
ler os campos que existem de verdade no payload da Cakto. O preset `cakto` do servidor nasceu
errado e cria conexão órfã — **não confiar nele sem conferir**:

- **Errado:** `tracking_id = data.tracking_id` (campo **inexistente** no payload) e nenhuma UTM mapeada.
- **Certo:** `tracking_id = data.sck | data.tracking_id | tracking_id` (o `data.sck` é o `_tkid` do
  clique) e `utm_source/medium/campaign/content/term = data.utm_*`; mapear também `data.currency`,
  `data.paidAt|data.createdAt` e os fallbacks de nome/e-mail.
- **Conferir sempre após configurar:** abrir a lista de vendas e procurar **vendas órfãs**
  (`tracking_id` nulo, `attributed=false`, `meta_ad_id` nulo). Se aparecerem, o mapa está errado
  mesmo que o webhook responda 200 — entrega 200 só prova que o evento chegou, não que atribuiu.
- **Recuperar sem esperar venda nova:** reenviar os eventos do histórico de entregas da Cakto com
  `POST /public_api/webhook/event_resend/{histórico}/`, só no webhook do Trackeador, com o payload
  cru e a assinatura originais. O upsert do Trackeador reaplica com o mapa novo e preenche
  `tracking_id`/UTM (`paid→paid` é transição permitida).
- O `_tkid`/`sck`/UTMs têm que chegar no link do checkout; conferir no DOM publicado que o script de
  decoração preserva os parâmetros no clique (ver « Migração », item 3).
- **Pendência de infraestrutura:** corrigir o preset `cakto` no servidor do Trackeador é tarefa
  separada; enquanto ele estiver errado, **toda conexão Cakto nova nasce órfã** — corrigir o mapa
  na conexão à mão após criar.

### Armadilhas medidas (14/11/2026)

- **Pedidos parecem « 0 vendas »:** `GET /orders/` só devolve as vendas em USD com
  `?currency=USD`; sem o parâmetro volta só BRL e parece que não houve venda. Sempre filtrar pela
  moeda do produto antes de concluir qualquer coisa.
- **`visits`/IC da Cakto não é comprador:** o contador soma cada carregamento/reload do checkout
  (`initiate_checkout` dispara no load). QA e teste inflam o número. Julgar a campanha com
  **30–50 IC reais**, nunca pelos page loads do painel.
- **Acessar do Brasil não reproduz o comprador:** daqui o checkout abre em **inglês e USD com país
  EUA**, mesmo a oferta sendo em euro — idioma/moeda vêm do IP. Testar com IP do país-alvo
  (VPN/celular) antes de julgar, calibrar ou escalar.
- **O comprador vê a taxa separada:** o checkout exibe « Frais de service »/« Service fee » como
  linha própria. Aplicar a regra de subtração por tipo de item acima e registrar o total real;
  a subtração fixa de US$ 0,90 não equivale à taxa observada de US$ 0,99.

### Painel pelo browser: o que só se faz lá (13/11/2026)
- **Garantia:** o painel só oferece **7, 14, 21 ou 30 dias** (não existe 15). Para prometer 15 dias no banner usa-se **21** (a menor opção ≥ 15). Imagem do produto também é só no painel (`/product-info`).
- **E-mail de suporte do produto** (`/dashboard/products/resume-shell/<id>/settings`): « Alterar » → campo → « Confirmar » → « Enviar Código » → código de 6 dígitos no **e-mail novo** (cai na pasta SUPORTE do webmail) → « Verificar » → « E-mail de suporte atualizado! » (salva na hora, sem « Salvar Produto »). **Um código por produto.** O código pode ser lido por IMAP (script `cakto_codigo_email.py`, na pasta `checkout/cakto/` da oferta, com as credenciais do `<COFRE-DE-CREDENCIAIS>`).
- **Armadilhas do painel com agent-browser:** (1) `keyboard type` não escreve no campo; use `click` no campo + `key Control+a` + `fill @ref "valor"` (sem o Ctrl+A o `fill` ANEXA ao valor antigo); (2) alterar a página com edição não salva abre um diálogo `beforeunload` que **trava todos os comandos** do agent-browser: aceite por CDP (`Page.handleJavaScriptDialog`) ou feche a aba pelo `/json/close/<id>` e abra outra pelo `/json/new?<url>`; (3) clicar em refs errados liga toggles sem querer (ex.: « Solicitar Confirmação do E-mail »): sempre recarregar sem salvar se algo mudou; (4) os refs dos campos do código mudam entre aberturas do diálogo: releia o `snapshot -i` antes de preencher.

### Listar produtos (smoke test / auditoria)

```bash
curl https://api.cakto.com.br/public_api/products/ -H "Authorization: Bearer $TOKEN"
```

### Escopos de API (ao criar chave nova)

`read` · `write` · `products` · `offers` · `orders` · `subscriptions` · `webhooks` ·
`card_tokenization` · `payments` · `withdrawals_read` · `withdrawals_write` · `nfse`.
`withdrawals_write` nunca vem por herança de `write`/`payments` — tem que marcar explícito (é o
único escopo que tira dinheiro da conta).

### MCP oficial (CaktoMCP)

A Cakto tem **MCP server próprio** ("CaktoMCP"), visível no painel em Integrações → Cakto MCP,
e um conjunto de ferramentas de descoberta **sem login** (`cakto_search_docs`, `cakto_get_guide`,
`cakto_search_help`) documentadas em `docs.cakto.com.br/mcp/ferramentas-de-descoberta` — consultam
o contrato da API e a central de ajuda sem credencial. Não testado neste pane se compensa configurar
como MCP server do Overclock vs. só chamar a API via Bash/curl — pra criar produto/oferta em lote,
curl direto é mais simples e já validado. Se precisar conectar via MCP de verdade (ex. uso
conversacional direto no painel), configurar pelo botão "Configurar o CaktoMCP" dentro de Cakto API.

## Cobertura internacional

- **190+ países, 135 moedas, 100+ métodos locais de pagamento** (`cakto.com.br/cobertura`).
- Checkout detecta localização do comprador e ajusta **idioma + moeda + métodos automaticamente**
  (ex.: sem Pix pra comprador nos EUA, mas com cartão internacional/Apple Pay/Google Pay).
- Preço em moeda estrangeira **não precisa ser conversão 1:1 do BRL** — define separado por mercado
  (mesma lógica de [[preco-moeda-local-qualquer-pais]] nas outras ofertas do portfólio).
- Mesmo checkout, mesma área de membros, mesmo painel do nacional — não é produto à parte.
- Juridicamente: nacional = **Cakto Pay** (Brasil); internacional = **Cakto Commerce OÜ** (Estônia).
  Isso aparece em termos/recibos, não muda a operação no painel.
- Exemplos de cobertura por região (lista não é exaustiva, confirmar no `/cobertura` antes de prometer
  um país específico): Brasil (BRL, Pix/Visa/Mastercard), EUA (USD, Visa/Mastercard/Amex), União
  Europeia (EUR, SEPA/iDEAL/Bancontact).

## Taxas — confirmadas NO PAINEL (Menu da conta → Planos e Taxas → seletor de país), 29/10/2026

A doc pública (`cakto.com.br/pagamentos`) só dá o quadro geral BRL. **Taxa real por país só existe
no painel**, não na API — `Minha Conta` → aba `Planos E Taxas`, campo `Pais` troca o conjunto de
métodos + taxas exibido. Conferido direto na tela na conta da operação (`_memoria/contas-e-codigos.md` → Cakto):

| País | Métodos disponíveis | Taxa (todos os métodos locais, exceto PayPal) | PayPal | Recebimento |
|---|---|---|---|---|
| **Brasil (BRL)** | Cartão, Boleto, Pix, Pix Automático, PicPay | Cartão/Boleto 4,99%+R$2,49 · Pix 0%+R$2,49 · Pix Automático 8,99%+R$2,49 | — | Cartão 15d · Boleto 2d · Pix 1d · Pix Autom. 7d |
| **EUA (USD)** | Cartão, PayPal | 4,99%+US$0,70 | 6,99%+US$0,70 | 7 dias |
| **México (USD)** | Cartão crédito/débito, OXXO, SPEI, Mercado Pago, PayPal | 4,99%+US$0,70 | 6,99%+US$0,70 | 7 dias (SPEI 6d) |

**Achado principal: a taxa % é a MESMA em todo país internacional (4,99%+US$0,70 cartão/método
local, 6,99%+US$0,70 PayPal) — só o CONJUNTO DE MÉTODOS disponível muda por país**, não a taxa em
si. Isso simplifica a decisão de SKU: não precisa de tabela de taxa por país, só de tabela de
MÉTODO por país (pra saber o que vai aparecer pro comprador).

**Pendente/não confirmado:** Reino Unido, Alemanha, Colômbia — tentei checar e bati num bug do
seletor de país do painel (abaixo), os dados que saíram de lá eram resíduo do México, descartados.
Reconferir quando precisar de verdade de um desses.

**Bug do seletor de país no painel (anotar pra próxima sessão de browser):** o campo `Pais` é um
combobox com busca por texto — `keyboard type` digita **sem limpar o valor anterior**, concatenando
o texto digitado por cima do nome do país já selecionado (ex.: ficou "MéxicoColômAlemanhaColômbia...").
A seleção F-ArrowDown+Enter não necessariamente troca o país de verdade quando isso acontece — os
dados de taxa continuaram mostrando México mesmo depois de "selecionar" Colômbia/Alemanha. **Corrigir
da próxima vez:** limpar o campo antes de digitar (`Control+a` + `Delete`, ou usar `fill` em vez de
`keyboard type` se o CLI suportar nesse combobox), e **conferir que o texto do combobox bateu com
o país pedido antes de ler a taxa** — nunca confiar que Enter funcionou sem essa checagem.

- **Sem mensalidade, sem adesão** em nenhuma moeda. Cobrança só por venda aprovada.
- Saque BRL: R$ 4,59. Saque USD: Payoneer (taxa não conferida ainda).
- Taxa efetiva pesa mais em produto barato (ticket R$27 → ~14% efetivo no cartão BR; ticket R$997 →
  ~5,2%) — mesma lógica vale em dólar: ticket $4,90-5,90 (padrão Mentor,
  `metodo-Mentor-Mentor`) tem taxa % efetiva bem mais alta que ticket $29,90+.

## Próximos passos se for usar de verdade

1. Primeira venda real: criar produto de teste pela API, conferir checkout no ar, rodar o
   [gate de eventos](../../CLAUDE.md) (PageView/IC) igual qualquer checkout novo do portfólio.
2. Webhook: a chave de API criada tem escopo `webhooks` liberado mas o cadastro do endpoint de
   webhook em si não foi testado neste pane — seguir `docs.cakto.com.br` seção Webhooks quando a
   oferta real entrar em produção, e registrar nos dois webhooks de praxe
   (área de membros + Trackeador, regra 16/10/2026).
3. Conta, perfis e credenciais estão em `_memoria/contas-e-codigos.md` → Cakto; a cada oferta real
   cadastrada aqui, registrar produtos/ofertas/ids na mesma seção.

## Caso real: régua de teste US (29/10/2026)

Primeiro uso de verdade desta skill. Criado via API (produto em USD, correto na 2ª tentativa depois
do erro de moeda documentado acima). IDs fictícios — o registro real fica em
`_memoria/contas-e-codigos.md` → Cakto, seção « teste na Cakto (29/10/2026) »:

- **Produto:** `abc1234` — "Basic — Cognitive Stimulation Kit", USD, type `unique`.
- **Oferta entrada ($5,90):** `abc1234` (oferta padrão, nasceu junto do produto) →
  `pay.cakto.com.br/abc1234`
- **Oferta upgrade/downgrade ($7,90):** `abc1234` → `pay.cakto.com.br/abc1234`
- **Oferta combo/completo ($12,90):** `abc1234` → `pay.cakto.com.br/abc1234`
- **Oferta saída/exit popup ($4,90):** `abc1234` → `pay.cakto.com.br/abc1234`

Régua decidida com a pessoa usando o método `metodo-Mentor-Mentor` (ticket de validação, mais barato
que o ticket de escala já no ar no checkout principal). **Os 3 order bumps da oferta
($4,90/$5,90/$6,90) ainda não foram criados aqui** — pelo modelo real (seção acima), cada um precisa
virar produto próprio + vínculo via `bumps/`, não uma oferta do produto principal. Próximo passo
quando for migrar de vez: criar os 3 produtos-bump em USD e linkar ao produto principal.

**Status:** testes criados pra servir de referência de ticket/estrutura — a oferta ao vivo continua
no checkout principal (`OFERTAS/<slug>/`) até decisão de migrar o checkout de verdade.


## Padrão de checkout da casa (regra de 20/11/2026) — vale neste gateway
> **PADRÃO DA CAKTO (regra de 20/11/2026):** só **banner (o de sempre) → formulário**, **sem timer/contador**. Sem título de texto, sem cartões de selo/vantagem e sem lista de confiança no construtor da Cakto: o banner já traz garantia, acesso imediato e vitalício. O item « Confiança » NÃO se aplica na Cakto. Como aplicar/limpar pela API: seção « Layout do checkout pela API ».
- **Timer/contador: NÃO entra por padrão (regra 20/11/2026).** Todo checkout novo nasce **sem** componente `countdown`. Só ligar se a pessoa pedir explicitamente para aquela oferta; nesse caso, 10 min regressivo que reinicia em 10:00 a cada entrada/recarga (sem memória) e textos no idioma do mercado.
- [ ] Checklist Cakto: `config.desktop` **e** `config.mobile` sem `countdown` · banner → formulário na ordem · preço/ofertas iguais · provado no checkout público em desktop e celular.
- **Garantia sempre igual ao produto:** Brasil 7 dias · internacional 15 dias. Conferir no produto, no checkout e no selo.
- **Entrega:** "Acesso imediato por e-mail".
- **Banner:** gerado por `banner-checkout-gpt` (seta pequena pra baixo no rodapé da imagem, título, garantia, acesso imediato por e-mail, vitalício).
- **Confiança:** ícone preto + texto (Privacidade · Compra segura · Conteúdo aprovado) quando o gateway permitir bloco/HTML na página; o estilo azul com cards é só do Hotmart; visual-base em `modelos/checkout-base/index.html`.
