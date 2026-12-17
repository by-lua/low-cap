---
name: hotmart-produto-playwright
description: Cadastra produto, precificação, checkout e webhook na Hotmart pelo browser, usando o perfil persistente `hotmart`. Use sempre que o usuário pedir para criar produto na Hotmart, configurar checkout, ativar/desativar forma de pagamento, pegar link de checkout, ou cadastrar webhook/HOTTOK da Hotmart.
---

> **REGRA FIXA (10/11/2026; preço e membro atualizados 23/11/2026), vale em TODO checkout:** (1) order bump **"Upgrade Básico → Completo"** obrigatório no checkout do Básico (1º bump, produto próprio, libera o Completo); (2) **ofertas de membro** criadas neste gateway **no mesmo ato do cadastro**, para tudo que a pessoa ainda não tem, como **oferta SEPARADA da oferta do funil** (nunca reaproveitar a oferta do funil como « membro »), nome `<item> - Área de Membros`, redirect `/painel`, preço pela **`low-ticket/references/ESCADA-DE-PRECO.md` §5** (1 degrau abaixo do MENOR preço do item no funil, bump incluso; **piso internacional 2,90**; **nunca empata** e **nunca sobe** se já existe); Brasil = tabela BR fixa, piso de membro R$ 9,90; (3) upsell/app no topo da área de membros (internacional: 1 degrau abaixo do upsell pós-compra + 2 dias grátis; Brasil: preço de sempre) (Stripe; sem Stripe, este mesmo checkout). Tudo nos 2 webhooks (entrega + Trackeador). **Passo a passo com prova: `low-ticket/references/CHECKLIST-PRODUTO-NOVO.md` (passo 4).** Regra completa: `area-membros-netflix` › REGRA FIXA 10/11/2026.

# hotmart-produto-playwright

Automação de browser pra cadastro e configuração de produto na Hotmart (`app.hotmart.com`), usando o perfil persistente do sistema (não o Chromium empacotado do agent-browser, que trava no Cloudflare).

> **REGRA FIXA (04/11/2026) — ÁREA DE MEMBROS SEMPRE EXTERNA E PRÓPRIA (`/painel`), EM QUALQUER CHECKOUT.** O padrão de todo produto/oferta é entregar pela área externa da oferta (`https://<oferta>/painel`), nunca pelo Hotmart Club nem pela área nativa do gateway. Hotmart Club só se a pessoa pedir **explicitamente** ("quero no Club"). Configure a área externa **desde o cadastro**; produto que nasce no Club é exceção, não default. A área externa é vinculada pelo fluxo abaixo e a URL de acesso é a mesma nos produtos principal, bumps, combos, upsells e upgrades.
>
> **REGRA FIXA (16/10/2026) — TODO produto/oferta criado entra nos DOIS webhooks NO MESMO DIA.** Vale pra toda peça: principal · **order bump** · combo · upsell/downsell · **upgrade Essencial → Completo** · produto irmão/cross · oferta de membro. Cada produto novo, na MESMA sessão do cadastro, marcado em (1) **webhook de ENTREGA** (`<site>/painel/api/webhooks/hotmart`) e (2) **webhook de MEDIÇÃO** (Trackeador, `{{URL_TRACKEADOR}}/api/webhooks/sale/c/<conexão>` (endereço real em `_memoria/empresa.md`/`_memoria/contas-e-codigos.md`)) — "todos os produtos" OFF. Produto fora do webhook = a venda some do Trackeador/atribuição e/ou o comprador fica sem acesso, **sem erro em lugar nenhum**. Padrão/incidente (order bump de uma oferta, 16/10): `wiven-checkout` §6.

> **REGRA FIXA (09/11/2026) — TODOS OS EVENTOS NO WEBHOOK DE MEDIÇÃO, EM QUALQUER CHECKOUT.** Webhook do Trackeador (`{{URL_TRACKEADOR}}/api/webhooks/sale/c/<conexão>`) sai com **"Todos"** marcado na lista "Eventos para enviar" (topo da lista). Nunca só "Compra aprovada": sem os outros a Hotmart não manda recusa, expirada, boleto, atrasada nem abandono, e o Trackeador perde as tentativas (o CLI avisa "conexão só recebe venda aprovada"). Nomes na Hotmart: **recusada** chega como "Compra cancelada"; **boleto impresso** = "Aguardando pagamento". Ao editar webhook antigo, conferir e completar. Webhook de **entrega** (`/painel`): aprovada + cancelada/reembolsada/chargeback; **se tiver produto de assinatura (app), também Cancelamento de Assinatura, Compra atrasada e Compra expirada**, senão quem cancela ou para de pagar fica com acesso pra sempre (caso da oferta piloto, 09/11). Primeiro caso: oferta piloto.

## Layout padrão do checkout — regra (20/11/2026)

- **Todo checkout Hotmart nasce SEM contador/temporizador.** O bloco « Contagem Regressiva / Temporizador » **não** entra no layout: fica **BANNER DO PRODUTO → FORMULÁRIO/RESUMO DE COMPRA**. Substitui as regras de 04/11 e 10/11 (que mandavam usar o timer nativo de 15 min). Só volte a pôr timer se a pessoa pedir **explicitamente** para aquela oferta.
- **Checkout antigo que ainda tenha timer: desligar = REMOVER o bloco** (o lápis não apaga — o texto ativo não aceita campo vazio, o botão « Inserir » não avança). Caminho: `custom-checkout.hotmart.com/<produto>` → card **« Publicado »** → **« Editar aparência »** → selecionar o bloco do timer → excluir (lixeira/Delete) → repetir na versão **Celular** e na **Monitor** (layouts separados; « Copiar celular » sobrescreve uma na outra) → **« Salvar e atualizar »**. Página já publicada propaga no checkout **em até 5 minutos**. Excluir o timer **não** mexe no banner nem nos order bumps.
- **Ordem: BANNER DO PRODUTO → FORMULÁRIO/RESUMO DE COMPRA**, sem bloco acima do banner. O banner vem em faixa própria, **sem sobrepor nem cobrir a arte**. Pedido literal da correção: *“Mano, the timer is on top of the banner. And this thing here is not to appear.”*
- **Não exibir o título genérico “Finalisez votre commande”** (“Finalize seu pedido”) nem o bloco equivalente do template em outro idioma. Remover o componente no builder; não deixar espaço vazio no lugar.
- No builder, banner e timer (quando houver, por pedido da pessoa) ficam na mesma linha (row) e a ordem dos componentes dentro dela é o que manda.
- **Se a pessoa pedir timer:** no celular, texto longo estoura a faixa (o contador é fixo em ~195 px): use o texto do timer da casa curto traduzido e algo curto como **“Offre expirée”** no texto zerado.
- Conferir no checkout **público**, em desktop e emulação de celular, depois de salvar/publicar: **sem contador**, sem « Offre expirée/expirée », banner certo e formulário. Prévia do builder sozinha não comprova o resultado. Alterações no builder publicado propagam **em até 5 minutos** — não concluir que falhou antes disso.

## Recuperação por e-mail e parcelamento — regra (17/11/2026)

- **Recuperação de carrinho por e-mail SEMPRE ATIVA em todo produto principal Hotmart.** Onde fica: menu **E-mail marketing** (Hotmart Send, `send.hotmart.com`) → Automações → modelo **"Recuperação de carrinho simples"** → produto → público (tag "Carrinho abandonado", sem "Compra aprovada"; NÃO marcar "enviar para todos já associados") → conteúdo no idioma do país (nome do remetente = nome da oferta; botão/link para a NOSSA página `#oferta` com UTM de recuperação, nunca `go.hotmart.com`) → envio 1 h depois → **Publicar automação**. Plano grátis: até 3 automações (1 por produto). O editor é Quill: `document.querySelector('.ql-container').__quill.clipboard.dangerouslyPasteHTML(0, html)`; inputs por setter nativo. "Automações" em Ferramentas é WhatsApp (pede aceite de termos), não é e-mail. "Recuperador automático de vendas" = parcelar compra recusada (só BRL), não é e-mail.
- Antes de ligar, conferir se o Trackeador já manda a recuperação daquela oferta (`trackeador email status <oferta>`); os dois ligados = e-mail duplicado.
- **Parcelamento: só ativar se a pessoa recebe tudo de uma vez.** Parcelado no cartão (banco repassa o valor integral; "com taxas para o cliente" = comissão cheia) só existe em preço BRL/CLP/COP/MXN/PEN. Em EUR/USD as opções são só "à vista" ou "parcelado customizado" (a Hotmart cobra mês a mês e repassa mês a mês) → **não ativar**. A forma de pagamento é escolhida ao criar o PREÇO e não muda depois (precisa de preço novo). Fonte: help.hotmart.com artigo 216440337.

## Pós-cadastro: recuperação de carrinho (padrão em todo produto)

Todo produto principal cadastrado aqui só é dado por pronto com a automação de recuperação de carrinho **publicada**. Público, editor (Quill) e armadilhas: seção acima.

1. `send.hotmart.com` (Hotmart Send) → **Automações** → modelo **« Recuperação de carrinho simples »** → **Criar/Usar modelo** e escolher o produto.
2. **Gatilho:** abandono de checkout (`PURCHASE_OUT_OF_SHOPPING_CART`). **Envio: 1 e-mail, 1 hora depois.** Quem compra sai da lista sozinho — não criar regra de saída manual.
3. **Idioma do e-mail = idioma da oferta** (oferta em francês → e-mail em francês). Remetente com o nome da oferta; link para a nossa página, nunca `go.hotmart.com`.
4. **Reply-To = e-mail de suporte da oferta, NUNCA no-reply.** O endereço mora em `_memoria/empresa.md` → « Recuperação de carrinho na Hotmart — Reply-To » (dado da empresa não vai em skill); o remetente pode seguir no-reply do domínio verificado, mas quem responde precisa cair no suporte.
5. **Publicar a automação** e conferir no painel que ela saiu de rascunho. Plano grátis: até 3 automações (1 por produto).

**Checklist de conferência** (os três juntos, senão não está pronto):
- [ ] Automação **publicada** (não em rascunho/pausada).
- [ ] **Produto certo** selecionado — só o principal; bumps não entram.
- [ ] **Reply-To** no e-mail de suporte (não no-reply) e conteúdo no idioma da oferta.

**Limitação:** cobre **só o produto principal**. Order bump, upsell, downsell, upgrade e combo **não** são recuperados por esta automação — não prometer recuperação deles à pessoa.

## Imposto — regra (06/11/2026)

- **Por padrão o comprador NÃO vê imposto na hora da venda: a pessoa absorve.** Em todo produto/oferta novo, no cadastro de precificação/checkout, deixar a cobrança/exibição de imposto ao comprador **DESLIGADA** (nada de imposto somado ao preço no checkout). O preço que o comprador vê é o preço final.
- **Onde fica:** `Precificação e ofertas → ⋮ → Editar` do **preço base** → checkbox **"Incluir impostos no preço"** (LIGADO = imposto embutido, comprador paga só o valor do produto). Ofertas secundárias (bumps/upgrade/saída do mesmo produto) não têm o checkbox: herdam do preço base. "Coleta de impostos" é regra fiscal (quem coleta), não mexer. Checkbox pode demorar ~14 s pra renderizar na edição.
- Produto já criado com imposto ativo ao comprador: abrir Precificação/checkout, desligar e conferir no checkout **público** que o total não mudou. Só ligar se a pessoa pedir explicitamente.
- Pedido literal: *“por padrão eu não quero que o cliente veja o imposto na hora da venda, eu absorvo ele”*. Primeiro caso: oferta piloto.

## Perfil

Perfil `hotmart` registrado em `~/.agent-profiles/registry.conf`, porta fixa. Se não existir:

```bash
echo "hotmart <porta_livre> https://app-vlc.hotmart.com/login" >> ~/.agent-profiles/registry.conf
~/.claude/bin/browsers.sh hotmart
```

Credenciais em `<COFRE-DE-CREDENCIAIS>` (`HOTMART_ACCOUNT`, `HOTMART_URL`, `HOTMART_EMAIL`, `HOTMART_PASSWORD`, `HOTMART_HOTTOK`). Login pede 2FA por email — o humano digita o código na janela, você só confirma que a sessão avançou.

```bash
agent-browser --session hotmart snapshot -i -c   # confere se logou
```

## Regra geral de clique — a Hotmart usa web components custom

Muitos elementos da Hotmart são custom elements (`hot-select-option`, switches Radix-like) que **não respondem a `agent-browser click @ref`** nem a `.click()` simples. Padrão que funciona sempre: pegar o elemento por `elementFromPoint` ou busca de texto, e disparar a sequência completa de eventos de mouse:

```js
(()=>{
  const el = document.elementFromPoint(x, y); // ou busca por texto
  const r = el.getBoundingClientRect();
  const o = {bubbles:true,cancelable:true,view:window,clientX:r.left+r.width/2,clientY:r.top+r.height/2,pointerId:1,isPrimary:true,button:0};
  ['pointerover','mouseover','pointermove'].forEach(t=>el.dispatchEvent(new (t.startsWith('pointer')?PointerEvent:MouseEvent)(t,o)));
  el.dispatchEvent(new PointerEvent('pointerdown',o)); el.dispatchEvent(new MouseEvent('mousedown',o));
  el.dispatchEvent(new PointerEvent('pointerup',o)); el.dispatchEvent(new MouseEvent('mouseup',o));
  el.dispatchEvent(new MouseEvent('click',o));
})()
```

Tire screenshot (`agent-browser --session hotmart screenshot /tmp/x.png` + Read) sempre que o snapshot de acessibilidade não mostrar a lista de opções — muitos dropdowns/listas só aparecem no DOM visual, não no `snapshot -i -c`.

### Toggle "desligado" pode estar ligado e travado

Um `<button role="switch">` pode ter `disabled` (visual cinza, parece off) mas `aria-checked="true"` — significa **ligado e obrigatório**, não desligado. Antes de clicar de novo achando que está off, confira via DOM:

```js
document.querySelector('button[role="switch"]').getAttribute('aria-checked')
```

Aconteceu com "Cartão de crédito" no checkout: sempre trava ligado (não dá pra desligar), o cinza é só o estilo `disabled`.

### Fechar modal (X) — clique no botão, não no ícone svg filho

O X de fechar é um `<button>` com `<svg>` dentro. Clicar direto na coordenada do ícone às vezes pega o svg (sem handler). Ache o botão pela posição (`top<160 && left>790` tipicamente) em vez do ícone.

### Scroll dentro de modal

`element.scrollTop = element.scrollHeight` às vezes não dispara re-render. Use `scrollBy(0, N)` em vez de setar `scrollTop` direto, e sempre re-screenshot pra confirmar.

## Fluxo: criar produto

1. `Produtos → Meus produtos → Criar produto` (ou link "Criar produto" se não tiver nenhum ainda)
2. Escolher tipo (Curso Online é o padrão seguro pra produto digital com entrega/redirect externo, mesmo se a área de membros real for fora da Hotmart)
3. **Informações básicas**: nome, descrição (mínimo 200 caracteres — a Hotmart valida e mostra erro embaixo do textarea), idioma (dropdown custom, ver truque de clique acima), **país principal para vendas** — é single-select **sem filtro por digitação**, lista alfabética fixa, tem que rolar/scrollIntoView até achar o país. Não existe opção "todos os países" — o campo é só o país âncora do catálogo, não trava quem pode comprar.
4. **Categoria do produto** (chips clicáveis)
5. **Precificação**: moeda (USD converte automático pra moeda local do comprador no checkout — não calcule conversão própria na sua página, vai descasar com o câmbio que a Hotmart usa), prazo de reembolso, forma de pagamento (à vista / parcelado — trava depois de criado), valor.

## Fluxo: configurar checkout (formas de pagamento)

Em `Precificação e ofertas → Configurar checkout → Editar manualmente` (evite "Tudo pronto em 1 clique", não dá controle fino):

1. Tela "dados essenciais" — Nome+Email obrigatório, ligar "Número do celular" se quiser recuperação de venda
2. Tela "formas de pagamento" — dois cards editáveis por lápis: **Principais formas de pagamento** (Hotmart, cartão, débito, Pix, Apple Pay, etc) e **Formas de pagamento parceiras** (PayPal, Mercado Pago, Nequi, Bancolombia, MACH, MB Way, Servipag, Yape, Pay By Bank...). Cada um abre modal com lista scrollável de toggles.
   - Se o pedido for "sem boleto/dinheiro físico, só o que recebe na hora": desligar **Boleto bancário** e **Boleto bancário (Dispositivo Móvel)** nas principais, e qualquer rede de pagamento físico tipo **Servipag** nas parceiras — o resto (Pix, cartão, débito, wallets como Nequi/MACH/MB Way/Yape) é instantâneo, mantém ligado.
   - Cuidado: clicar no ícone de lápis (editar) em vez do toggle abre uma sub-config (ex: dias de vencimento do boleto) em vez de ligar/desligar — sempre mire a coordenada do toggle, não do lápis.
3. Telas seguintes (ferramentas extras, suporte, dados pós-venda) são opcionais — pode clicar Continuar direto se não houver pedido específico.
4. **"Escolha onde seu cliente irá finalizar a compra"** — aqui fica a página de obrigado. Se a entrega é uma área de membros **externa** (fora da Hotmart Club), clique **"Adicionar página externa"** e preencha "URL para compras aprovadas" com a URL de obrigado do seu domínio.
5. Tela final de revisão → **Concluir e fechar**.

## Pegar o link de checkout

`Links de divulgação` (menu lateral do produto) → aba "Links principais":
- **Página de Vendas** (`go.hotmart.com/...`) — landing page da própria Hotmart, não é o link direto de compra.
- **Página de pagamento** (`pay.hotmart.com/...`) — **esse é o link de checkout direto**, o que embeda no seu site/anúncio.

Ambos aparecem só depois de um `sleep 2` (carregam via skeleton assíncrono).

> **REGRA FIXA (12/11/2026) — "ABANDONO DE CARRINHO" É OBRIGATÓRIO NO WEBHOOK DO TRACKEADOR.** Evento `PURCHASE_OUT_OF_SHOPPING_CART` (no painel: **"Abandono de carrinho"**). Sem ele o Trackeador não sabe quem abandonou e **não manda o e-mail de recuperação de carrinho** — a venda some sem erro em lugar nenhum. "Todos" já inclui; ao montar a lista à mão ou editar webhook antigo, confira que ele está marcado. Prova: em Config → Rastreamento → conexão, "Abandono de carrinho" com "recebido em …" (não "nunca recebido") em até 1 dia de tráfego. Caso que motivou: a oferta piloto — o evento só foi marcado em 10/11 ~18h30 (Brasília); os ~16 abandonos de 08–10/11 que a Hotmart lista nunca chegaram ao Trackeador e não têm como ser recuperados.

### Conferir/editar eventos de um webhook já criado (testado 12/11/2026)

Só o gateway Hotmart tem esse webhook: oferta que vende por outro gateway (ex.: Mercado Pago) não tem "abandono de carrinho" da Hotmart. Confirme o gateway da oferta antes (STATUS/ATIVOS dela).

1. Login: se cair em `sso.hotmart.com`, `agent-browser fill` com `$HOTMART_EMAIL`/`$HOTMART_PASSWORD` de `<COFRE-DE-CREDENCIAIS>` e clicar "Entrar" (12/11 entrou sem 2FA). Abrir `https://app.hotmart.com/tools/webhook`.
2. **Janela estreita esconde a coluna "Ações".** Rodar `agent-browser --session hotmart set viewport 1600 1000` antes. Achar os botões da linha: `[...document.querySelectorAll('tr')][i].querySelectorAll('button')` → `aria-label` "Copiar", "Desativar", "Enviar teste", **"Editar"**; ler `getBoundingClientRect()` do "Editar".
3. Abrir o modal: `agent-browser mouse move x y` → `sleep 1` → `mouse down` → `mouse up` (clique por seletor não abre).
4. No modal, "N eventos selecionados" vem **agrupado**: Compras · Assinaturas · Club · Gestão Logística · **Outros**. **"Abandono de carrinho" mora em "Outros"** (não em Compras). Expandir o grupo pelo chevron (mesmo hover+down/up) e ler com `document.body.innerText`. Lista completa de "Todos" = 16 eventos.
5. Só leitura: sair com **Cancelar** (não Salvar). Alterou? "Salvar" e reabrir pra conferir.
6. No shell zsh, `A="agent-browser --session hotmart"; $A ...` NÃO funciona (comando com espaço); use função `ab(){ agent-browser --session hotmart "$@"; }`.

## Cadastrar Webhook e pegar HOTTOK

Webhook **não fica dentro do produto** — é ferramenta de conta, em `Ferramentas` (ícone de chave inglesa na sidebar principal) → busca "webhook" → **Webhook (API e notificações)**.

1. `Cadastrar Webhook`: nome, selecionar o produto (checkbox numa lista dropdown — não é multi-select nativo, é lista com checkbox por item), URL de envio de dados (seu endpoint, ex `https://seudominio/api/webhook/hotmart`), versão 2.0.0 (recomendado), eventos (entrega: mínimo **"Compra aprovada"**; **medição/Trackeador: "Todos"**, regra 09/11 — abrir a lista pelo chevron e clicar com mouse real `agent-browser mouse move/down/up`; **Escape fecha o modal sem salvar**, feche a lista clicando no título do modal), marcar checkbox de conformidade LGPD/dados, Salvar.
2. Depois de salvo, vai pra aba **Autenticação** da mesma tela de Webhook pra pegar o **Hottok de verificação** — é o segredo que valida a assinatura do POST recebido (equivalente a webhook secret). Fica mascarado por padrão; clique "Mostrar hottok" e extraia via DOM (não print/screenshot, é credencial):

```js
Array.from(document.querySelectorAll('input')).filter(i=>i.type==='text' && i.value.length>10).pop().value
```

**Formulário «Cadastrar Webhook» (07/12/2026):** inputs com id `field-products`, `version-select`, `events-select` (react-select). Produto: clicar fora do campo (título do modal), clicar no input, `keyboard type` parte do nome, clicar a opção com `aria-selected!=='true'`; um por vez (Enter/Esc fecham ou perdem itens; Esc fecha o modal). Nomes iguais (duas «Upgrade…») = escolher as duas. Eventos: opção «Todos» = 16. O aceite «Antes de ativar…» é `button[role=checkbox]` escondido sob o rodapé: marcar via `.click()` em JS; Salvar também por JS. Teste: botão da linha «Enviar teste» → escolher produto → «Enviar teste de configuração»; resultado na aba Histórico (status 200).

Salve em `<COFRE-DE-CREDENCIAIS>` como `HOTMART_HOTTOK` — nunca em texto solto na conversa nem em screenshot.

## Rastreamento com o AdsTrackeador — erros que já custaram venda (06/11/2026)

Caso real: oferta piloto. A primeira venda chegou órfã (sem campanha) e os avisos da Hotmart foram recusados com 401. No mesmo dia outra oferta estava com o mesmo erro de token. Não repita:

1. **O hottok é UM por conta Hotmart e vai no HEADER `X-Hotmart-Hottok`, não no corpo.** Cole exatamente esse valor como segredo de TODA conexão do Trackeador daquela conta e de todo servidor de entrega (`/painel/api/webhooks/hotmart`). Um servidor que procura o token no corpo devolve 401 e o comprador fica sem acesso. Trocar o segredo desliga a CAPI da conexão: religue de propósito.
2. **Prove que o aviso chega antes do tráfego**, sem venda de teste em conexão de produção. Qualquer evento real conta como prova, inclusive "Abandono de carrinho". Confira `trackeador doctor` / Config → Rastreamento (último aviso OK, nunca `secret_invalido:header=x-hotmart-hottok`) e o log do servidor de entrega (2xx). Se der erro, reenvie pelo histórico de webhooks da Hotmart depois de corrigir o token.
3. **A sessão viaja no link, não no `_tkid`.** A Hotmart descarta `_tkid`. Ela só devolve no webhook `data.purchase.origin.sck`, `src` e `xcod`. O link do site tem que levar o id da visita em `sck` (e `xcod`), além das `utm_*`. **Limite da Hotmart: até 30 caracteres, sem underscore**, e o id cru (UUID) tem 36: use o formato compacto que o Trackeador gera; nunca corte o id à mão. Fonte: suportehotmart.zendesk.com/hc/pt-br/articles/216441797. O comportamento padrão está sendo levado ao pixel/preset (PR fix/hotmart-sck-no-produto). Até ele entrar, confira o link no navegador (botão → `pay.hotmart.com/...&sck=...`).
4. **Nunca mapeie `sck` como `utm_campaign`** na conexão. Venda feita pela página de vendas da própria Hotmart chega com `sck=HOTMART_SITE`. Isso suja a campanha e desliga a recuperação pelo clique (caso Oferta Exemplo F, 31/10).
5. **Não ponha `sck`/`xcod` à mão no código do site.** O pixel do Trackeador (depois do PR #488) põe o id em formato curto (`tkh…`, ≤ 30 caracteres). Linha própria que faz `searchParams.set("sck", <uuid>)` SOBRESCREVE o formato curto pelo UUID de 36 caracteres; apague (a oferta piloto tem uma dessas, do remendo de 06/11). O site pode usar `src` para rótulo próprio.
6. **Antes de mudar algo de Hotmart no Trackeador, leia a doc oficial** (developers.hotmart.com e help.hotmart.com). Se ela divergir do preset, corrija o preset no repo (skill `trackeador` § "Antes de ligar gateway/checkout"), nunca só a conexão da oferta.
7. **Venda pela página da própria Hotmart não passa pelo nosso site**: sai sem rastreio. Anúncio e link de divulgação apontam para a NOSSA página, nunca para `go.hotmart.com`/página Hotmart.

## Checklist de produto pronto pra vender

- [ ] Informações básicas completas (nome, descrição 200+, idioma, país, categoria, imagem)
- [ ] Preço e forma de pagamento
- [ ] **Oferta de membro SEPARADA criada no mesmo ato** (nunca a oferta do funil como « membro »), preço pela `low-ticket/references/ESCADA-DE-PRECO.md` §5, redirect `/painel`, link público testado — passo 4 de `low-ticket/references/CHECKLIST-PRODUTO-NOVO.md`
- [ ] Checkout configurado (dados essenciais, formas de pagamento revisadas, sem boleto se pedido)
- [ ] Página de obrigado → **externa** (`<site>/painel`), nunca a nativa (regra 04/11)
- [ ] Área de membros **externa própria** (`<site>/painel`) vinculada; Club desativado salvo pedido explícito da pessoa
- [ ] Link de checkout (`pay.hotmart.com/...`) extraído e repassado pro time de código/tráfego
- [ ] **Todos os links de checkout registrados num arquivo da oferta** (peça · produto · oferta funil · **oferta membro** · checkout · preço) e os de membro **ligados na área de membros** — tabela do passo 4 de `low-ticket/references/CHECKLIST-PRODUTO-NOVO.md`
- [ ] Se a página customizada (Checkout Builder) estiver publicada, os links do site usam `?checkoutMode=10&off=<código>` — sem `checkoutMode=10` o Hotmart entrega o checkout padrão, sem banner/bumps
- [ ] **Checkout sem contador/temporizador (regra 20/11/2026):** nenhum bloco « Contagem Regressiva » nas versões **Celular** e **Monitor**; conferido no link público (desktop e emulação de celular, país do mercado) que não aparece contagem nem « Offre expirée »
- [ ] Webhook cadastrado + HOTTOK salvo em credenciais
- [ ] Webhook do Trackeador com **"Todos" os eventos** (não só aprovada) — conferir na tabela: "Eventos" mostra "+N" com todos
- [ ] **"Abandono de carrinho" marcado** no webhook do Trackeador (sem ele não há e-mail de recuperação de carrinho) — conferir "recebido em …" na conexão
- [ ] Mesmo hottok colado na conexão do Trackeador e no servidor de entrega (header `X-Hotmart-Hottok`); um evento real chegou com OK nos dois (ver "Rastreamento com o AdsTrackeador")
- [ ] Link do botão sai com `sck` (id da visita, ≤ 30 caracteres, sem `_`) + `utm_*`, conferido no navegador
- [ ] Produto ainda fica "Rascunho" até enviar pra análise (`Finalizar cadastro` no painel) — avisar o usuário antes de enviar, é passo irreversível de revisão

## Rotas reais do painel de produto (mapeadas em 2026-09-15)

Não existe `/pricing`: essa URL carrega o menu e deixa o painel direito **vazio**,
sem nem disparar request. Perde-se muito tempo achando que é bug de browser. As
rotas que abrem de fato:

| O que | Rota |
|---|---|
| Preços e ofertas | `/products/manage/{id}/offers` |
| Config. de checkout (pagamento, obrigado, dados, formas) | `/products/manage/{id}/tools/checkout/settings` |
| Área de membros / entrega | `/products/manage/{id}/content/add` |
| Ferramentas (Aparência, etc.) | `/products/manage/{id}/tools` |
| Builder do checkout | `custom-checkout.hotmart.com/{id}` → card "Publicado" → `Editar aparência` → `/builder/{pageId}` |
| Histórico de vendas | `app.hotmart.com/sales` (NÃO `/tools/sales/history`, dá 404) |

### Clique no menu do produto

Os itens do menu lateral do produto (`Precificação e ofertas`, `Área de membros`…)
são `<button>` simples. O que funciona:

```js
[...document.querySelectorAll('button')].find(e=>/^Área de membros$/.test(e.textContent.trim())).click()
```

Já as **abas** (`Pagamento` / `Página de Obrigado`) e os **lápis de editar** dentro
do modal de checkout NÃO respondem a `.click()` nem a `dispatchEvent`; tem que
pegar por índice em `querySelectorAll('button,a')` e clicar. Dumpe índice +
`getBoundingClientRect()` antes, e **nunca clique por coordenada solta**: num teste
o clique caiu em `builder-row-down` e mexeu a ordem do bloco, e outro caiu na
sidebar e jogou pra "Central de Colaboradores".

### Formas de pagamento ficam em DOIS grupos

`tools/checkout/settings` → lápis de "Formas de pagamento e cupom" → dois cards:

- **Principais formas de pagamento** — Hotmart, Cartão de crédito, Débito, Pix,
  Pix automático, Apple/Google Pay, NuPay, Boleto (móvel e normal).
- **Formas de pagamento parceiras** — PayPal, Mercado Pago, Débito virtual Caixa,
  Klarna, SOFORT, **Nequi** (CO), **Bancolombia**, **MACH** (CL), MB Way,
  **Servipag** (CL), **Yape** (PE), Pay By Bank.

Ler o estado de todos de uma vez:

```js
[...document.querySelectorAll('input[type=checkbox],[role=switch]')].map((s,i)=>{let p=s,l='';for(let k=0;k<6&&p;k++){p=p.parentElement;if(p&&p.textContent.trim().length>2&&p.textContent.trim().length<60){l=p.textContent.trim();break}}return i+':'+l+'='+(s.checked??s.getAttribute('aria-checked'))})
```

**"Pago en efectivo"** (CO/PE/CL) não tem toggle próprio — vem embutido no provedor
"Hotmart" e só sai desligando o Hotmart inteiro (o que mataria o cartão). Se a
regra do cliente é "só método com confirmação rápida", o que dá pra desligar é
Servipag e os boletos (SOFORT agora fica LIGADO, ver regra fixa 09/11/2026 abaixo).

### REGRA FIXA (09/11/2026) — formas de pagamento, TODO país, TODA oferta

Vale pra todo produto (principal, bump, upsell, popup) e todo mercado. Substitui a regra antiga "Google Pay sempre desmarcado" (07/10) e o "só cartão + Apple Pay".

**LIGAR (cai na hora, o comprador paga e o dinheiro entra):**
- Principais: Hotmart, Cartão de crédito, **Débito bancário**, Pix, Apple Pay, **Google Pay**, NuPay.
- Parceiras: **PayPal**, Débito virtual Caixa, **SOFORT / Klarna Pay Now** (transferência), Nequi, Bancolombia, MACH, MB Way, Yape, Pay By Bank.

**DESLIGAR (não cai na hora):**
- Boleto bancário e Boleto (dispositivo móvel) — pré-pago, compensa em dias.
- Servipag e qualquer dinheiro em loja/voucher (OXXO, Efecty, Rapipago, "Otros").
- Pix automático — é recorrência agendada, não serve pra venda avulsa.
- Klarna "Buy Now, Pay Later" e Kueski Pay — parcelado/crédito de terceiro.
- Mercado Pago — a carteira embute boleto e dinheiro em loja; **dúvida = desligado**.

**Lógica pra método novo que a Hotmart lançar:** liga só se (1) o comprador paga no ato e (2) a confirmação chega na hora, sem boleto, voucher, dinheiro em loja, parcelado de terceiro nem recorrência agendada. Sem certeza = desligado e registrado como "(dúvida)" no STATUS da oferta.

**Número do celular: NÃO ligar nos checkouts** (preferência, 09/11/2026). Em "Dados solicitados" o toggle "Número do celular" fica desligado. Se a tela pedir celular, remover. Nome + e-mail só.

**A config é POR PRODUTO**, não da conta: `/products/manage/<id>/tools/checkout/settings`. As ofertas (`off=`) do mesmo produto herdam. Oferta com bump = repetir nos 3 produtos (principal + cada bump) e conferir que o resumo "Formas de pagamento e cupom" subiu de "(+2)" pra "(+15)".

**Tela nova (07/12/2026): assistente «Configurações de pagamento».** A URL `tools/checkout/settings` abre um convite («Tudo pronto em 1 clique») → clicar **«Editar manualmente»** (nunca o 1 clique). Passos: (1) dados (2º switch = celular → desligar) → Continuar; (2) cards «Principais» e «Formas de pagamento parceiras», cada um com botão que abre modal de switches (`[role=switch]`, `aria-checked`; nome = 1ª linha do texto do card) → Esc fecha e mantém → Continuar até sair; os passos seguintes (ferramentas, suporte, obrigado, dados pós-venda) só Continuar. Depois a mesma URL mostra «Confira o seu checkout» com abas **Pagamento** e **Página de Obrigado**; nesta, lápis do card «Página de obrigado» → «Adicionar página externa» → 3 URLs (aprovadas / aguardando pagamento / análise de crédito) → «Salvar página» → «Salvar alterações». Resumo certo: «Hotmart • Pix • Cartão de crédito (+15)» e obrigado «Externa». Script: `LOW-<ORGANIZAÇÃO>-NOVA/Oferta Exemplo E/trabalho/hotmart-tmp/{prodpay,toggles}.sh` (liga/desliga pelo nome; nome desconhecido = «DUVIDA», não mexe). **Mercado Pago:** desligado pela regra; a pessoa liberou ligar na oferta ES (07/12/2026) — perguntar por oferta.

**Roteiro de clique que funcionou (09/11/2026, oferta piloto):**
1. Abrir a URL acima, esperar ~9 s. Abrir o card **"Formas de pagamento e cupom"** pelo lápis (localizar por texto, não por `@ref`: a ordem dos botões muda de produto pra produto e um clique errado abre "Dados solicitados" ou "Ferramentas").
2. Dois cards: **Principais** e **Parceiras**. Cada lápis abre um modal com toggles. Clicar sempre com `agent-browser mouse move/down/up` nas **coordenadas lidas do DOM naquele instante** (`getBoundingClientRect` do toggle, depois de `scrollIntoView`). A lista rola: coordenada guardada de antes erra o toggle e fecha o modal.
3. Fechar o modal pelo X (canto superior direito) e depois clicar **"Salvar alterações"**, cujo `y` **muda** conforme a janela (já foi 789 e 813): ler do DOM também. Se o botão estiver cinza, nada mudou. **Os toggles do modal só valem depois do "Salvar alterações"** da tela de trás; fechar sem salvar descarta.
4. Conferir: reabrir a URL e ler o resumo (deve dizer `(+15)`), ou reabrir o modal e listar os toggles.
5. `agent-browser open` na mesma sessão desloga às vezes; se cair em `sso.hotmart.com` com "Vamos confirmar que você é humano" + 2FA por e-mail, é a pessoa quem resolve (ver Credenciais).

## Funil de vendas, upsell e order bump por oferta de entrada (regra, 10/11/2026; reforçada 23/11/2026)
- **Todas as ofertas de entrada** (Básico, Completo, Upgrade, Saída/popup, combos) precisam de **funil próprio ATIVO** e dos **mesmos order bumps**. Oferta de **Saída também leva bump** (desmarcado).
- **Ativar em TODAS as ofertas de entrada, sempre (regra de 23/11/2026):** ao ligar qualquer funil na própria Hotmart (`Ferramentas → Funil de vendas`, e também a recuperação de vendas/carrinho abandonado), ativar em **todas** as ofertas de entrada do produto — básico/essencial, completo, upgrade, oferta de saída e qualquer outra oferta de checkout que o cliente possa comprar. **Cada oferta tem o seu funil**; esquecer uma = quem compra por ela pula o funil (caso real: funil do Completo ficou Inativo e o comprador do Completo pulou o upsell). **Depois de ativar:** listar todos os funis e conferir que existe um por oferta de entrada e todos estão **Ativos**.
- **Preço abaixo do preço base do produto = oferta NOVA (regra de 23/11/2026):** a Hotmart recusa **editar** uma oferta existente para valor menor que o **preço base** (« Valor não pode ser menor que … »); criar uma oferta **nova** com esse valor é aceito. Então oferta de membro mais barata que o preço base = criar oferta nova (novo código), atualizar site/área para o código novo e só **depois** desativar a antiga.
- **Onde conferir:** `Ferramentas → Funil de Vendas` (coluna Status) ou a API de leitura `GET https://api-vlc.hotmart.com/funnel/rest/v1/funnel/<id>` (`active`, `offerCreditCard`, `offerPaypal`, `offerApplePay`, `offerPix`, `offerBillet`) e `.../funnel/<id>/step`. Script pronto: `~/Documentos/TRAMPO/PROJETOS/WORKING/PROJETOS - INTERNOS/LOW-TICKET/_skills/low-upsell-app/scripts/conferir-funis-hotmart.js` (rodar com `agent-browser --session hotmart eval --stdin < script` na página `app.hotmart.com/tools/sales/funnel`; pega o JWT não expirado do storage).
- **SIGLA DO CHECKOUT NO FIM DO NOME DE TODO UPSELL E DOWNSELL (regra de 12/12/2026).** Nome de upsell/downsell termina em ` - <SIGLA>` do checkout onde ele vive: **Hotmart = `HOT`**, **Cakto = `CKT`**, **Trackeador = `TRACK`** (demais: 3 letras do gateway, registrar aqui). Ex.: `Upsell App 5,90 - HOT`, `Downsell App 3,90 - HOT`, `App Oferta Exemplo E — última chance - TRACK`. Vale para: item da Biblioteca do Trackeador, oferta/etapa/funil na Hotmart (etapa do funil, nome da oferta), oferta na Cakto, arquivo de página (`oferta-app-hot/`) e linha de tabela de funil. Serve para nunca confundir o mesmo upsell em dois checkouts (Portugal tem Trackeador + Hotmart). Peça nova nasce com a sigla; peça antiga ganha a sigla quando for mexida.
- **Montar funil por API (12/12/2026, vale mais que clicar):** Cada oferta de entrada tem o seu funil (Início → Upsell → Downsell → Obrigado, aceitar e recusar do downsell vão ao Obrigado). Receita: criar as ofertas de upsell/downsell no produto (`criar-precos.py`), gerar as páginas com o widget oficial (`<div id="hotmart-sales-funnel">` + `checkout.hotmart.com/lib/hotmart-checkout-elements.js`, link de checkout só como reserva), publicar, e rodar `_skills/low-checkout/scripts/hotmart-funil-upsell.py` (API da própria tela via `agent-browser eval`; idempotente; `--pular-bump <produto>` não cria funil para quem já levou o produto do upsell no bump). O `eval` do CDP morre em ~30 s: rodar em blocos de 3 ofertas (`--so a,b,c`). Funil nasce INATIVO; ligar só com o OK da pessoa, depois do gate G9 (`gate-pt-hotmart.py --funis-hotmart "<prefixo>" --combos-json <json>`, `--exigir-funil-ativo` no dia do tráfego). **Ativar (depois do OK da pessoa):** `--ativar` no mesmo script, ou `PUT https://api-vlc.hotmart.com/funnel/rest/v1/funnel/activate/<id>` (endpoint que a tela usa; sem corpo). Conferir com `--exigir-funil-ativo` = 0 falhas e `GET funnel/<id>` com `active:true`; checar também 4 etapas, página do upsell no site do checkout e formas do funil (cartão/PayPal/Apple Pay ligados, Pix/boleto desligados). Endpoints (JWT do storage, `api-vlc.hotmart.com/funnel/rest/v1/`): `POST funnel` (name ≤30 caracteres, productId, offerId numérico de `GET marketplace/rest/v1/product/<id>/offer?summary=true`, offerCreditCard/Paypal/ApplePay), `POST funnel/<id>/step` (etapa de oferta: parentId, parentLinkType ACCEPT|DENY, productId, offerId, offerUrl, acceptLabel, denyLabel; obrigado: thankYouPage true + offerUrl; ligar etapa existente: só `{id, funnelId, parentId, parentLinkType}`), `PUT api-sales-funnel.hotmart.com/v2/widget-customization/set` por etapa de oferta, `DELETE funnel/<id>` (só funil inativo seu). Funil duplicado por execução interrompida: apagar o de id maior.
- **Formas de pagamento do funil:** cartão + PayPal + Apple Pay ligados; boleto e Pix desligados; Google Pay não é campo do funil — conferir liberado no produto (`tools/checkout/settings`). O produto do app tem de ter as mesmas formas do principal (resumo « (+15) »).
- **Funil pode estar desligado sem aviso** (a Hotmart não registra quem/quando): no FR o funil do Complet estava Inativo em 10/11. Ligar = switch « Ativar » na lista de funis (confirmar com a pessoa antes) e reconferir pela API.
- **Todo order bump com PREÇO ÂNCORA + DESCRIÇÃO (regra de 12/11/2026):** regra e tabela de âncora em `low-funil` (bump até 3,90 → de 9,90; 4,90–5,90 → de 12,90; acima → ~2×, final ,90). Na Hotmart, preencher no builder do checkout (bloco do order bump) o campo de preço "de"/riscado se existir e a descrição. Sem campo de preço "de", a âncora vai no título ou no começo da descrição. Bump do app: descrição com o que o app faz e personaliza (a promessa da página de upsell). Conferir no checkout PÚBLICO de cada `off=` que o riscado e a descrição aparecem. **Testado em 12/11/2026:** o bloco do bump no builder aceita preço riscado (o checkout mostra riscado + % de desconto) e descrição; o título genérico do checkout (ex.: « Finalisez votre commande ») sai. Bump com descrição vazia ou sem riscado = refazer.
- **Banner desktop E celular (regra de 12/11/2026):** o builder TEM versão celular e versão desktop separadas (alternância de dispositivo no topo; botão « Copiar celular » copia uma na outra — cuidado, sobrescreve). Banner paisagem (1400×788) na versão desktop e quadrado (1000×1000) na versão celular, em CADA página do builder (ofertas diferentes podem usar páginas diferentes). O checkout público escolhe a versão pelo **tipo de dispositivo**, não pela largura da janela: provar com emulação de celular (ex.: iPhone), não só redimensionando. Todo banner tem a linha « Acesso imediato por e-mail » no idioma do país (skill `banner-checkout-gpt`). Publicar = « Salvar e atualizar » na página já publicada. Anotação antiga "builder sem versão por dispositivo" estava ERRADA.
- **Order bump de cada oferta:** abrir `https://pay.hotmart.com/<código do produto>?checkoutMode=10&off=<oferta>` e procurar « Aproveite e compre junto » (rolar até o bloco para o print). Tabela de planos do app: clicar « Precificação » no menu do produto (abrir a URL direto não renderiza); `publique` sem teste e `upsell-trial` com **2 dias**, preço padrão do país.
- **Montar página com bumps no builder — como funciona de verdade (07/12/2026, oferta ES em USD):**
  - O seletor de bump **só lista produtos PUBLICADOS** (produto em rascunho dá «Você ainda não cadastrou produtos»): publicar bump/upsell antes.
  - Página nova: `custom-checkout.hotmart.com/<produto>/new` → «Em Branco» → `/builder`. Lista lateral: Order Bump (150,194) → «Escolher produto» (149,453) → modal com busca → expandir o produto (cabeçalho do collapse) → radio da oferta → (às vezes abre sozinho, às vezes precisa «Selecionar») → formulário «De» (riscado) + descrição → «Inserir». Depois de cada Inserir a lateral volta para a lista.
  - **UI muito lenta e o modal desliza ~16 px ao expandir:** esperar 15 s e recalcular a posição do radio antes de clicar; conferir com `document.elementFromPoint` que o ponto cai na linha. `agent-browser click` no radio NÃO marca: usar mouse real. Escolher a oferta pelo **código** (coluna Código), nunca pelo índice.
  - O formulário vem **pré-preenchido** (riscado e descrição de uso anterior): limpar com Ctrl+A + Backspace antes de digitar o «De» (senão vira «9.909,90») e usar `fill` na descrição.
  - Banner: componente «Topo» → upload no 1º `input[type=file]` → «Cortar imagem» → Aplicar → Inserir → clicar a área pontilhada do topo.
  - Salvar: «Salvar nova Página» → «Publicar página» → «Definir como padrão» (vale para as ofertas sem página própria) ou «Definir esta página por preço» (marca a oferta) → «Atualizar publicação». Uma página por grupo de bumps (ex.: padrão = Básico+Saída; por preço = Completo; por preço = Upgrade).
  - Dois agentes no mesmo builder/perfil se atropelam (eventos duplicados, campos com valor dobrado): um só por vez.
  - Scripts prontos (oferta ES): `LOW-<ORGANIZAÇÃO>-NOVA/Oferta Exemplo E/trabalho/hotmart-tmp/{novapagina,addbump2,banner}.sh`.
- **Login:** se cair em `sso.hotmart.com` com campos vazios, `agent-browser fill` com `$HOTMART_EMAIL`/`$HOTMART_PASSWORD` de `<COFRE-DE-CREDENCIAIS>` e clicar « Entrar » (em 10/11 entrou sem 2FA).

## Cronômetro do checkout: tipo "Quantidade de tempo" é por visitante

> **Só vale se o timer for religado a pedido explícito da pessoa** — o padrão desde 20/11/2026 é checkout **sem** contador.

No builder, componente **Contagem Regressiva** tem dois tipos. `Quantidade de tempo`
(`00:HH:MM`) é **por visitante**, com texto separado pra contagem ativa e pra
contagem zerada.

**Pegadinha que já gerou diagnóstico errado:** o navegador que já visitou o
checkout vê `00 : 00 : 00` + o texto de "oferta finalizada" para sempre — a janela
é gravada por visitante. Isso NÃO significa que o cronômetro venceu pra todo mundo.
**Sempre confira num perfil de browser virgem** (`~/.claude/bin/browsers.sh <outro>`)
antes de concluir que o contador está quebrado.

## Order bump herda moeda/idioma da página do builder, não do país

O bloco "Aproveite e compre junto" é renderizado pelo builder: se a página foi
montada em PT/BRL, o bump aparece com rótulos em **português** e valor em **R$**
dentro do checkout mexicano, mesmo com o produto principal em MXN e o addon com
preço base em US$. Os textos ("Aproveite e compre junto:", "Adicionar produto",
"Cupom de desconto") saem do builder — traduza lá. Checar sempre trocando país no
seletor "Cambiar país" do checkout publicado.

## Página customizada do Checkout Builder só abre com `checkoutMode=10`

Publicar a página no builder **não** muda os links `pay.hotmart.com/...?off=<código>`:
eles continuam caindo no checkout padrão, sem banner e sem order bump. O link que
renderiza a página publicada é `https://pay.hotmart.com/<produto>?checkoutMode=10`
e ele aceita oferta: `?checkoutMode=10&off=<código>`. Confira país França (ou o
mercado) antes de validar preço/moeda e os textos do bump; o builder mostra os
rótulos no idioma da conta, mas o checkout publicado traduz pelo país do comprador.

## Área de membros: EXTERNA é o PADRÃO (regra 04/11/2026)

`/{id}/content/add` mostra a área vinculada. Se aparecer um card do Club com
`Link de acesso ao produto: https://hotmart.com/PT_BR/club/{conta}/products/{id}`,
o produto está entregando pela **Área de Membros da Hotmart**, não pela nossa.

**Não é para perguntar: troque para a área externa própria (`/painel`) em todo
produto/oferta — principal, order bump, combo, upsell/downsell, upgrade e
oferta de membro.** O Hotmart Club só fica se a pessoa pedir **explicitamente**.
O vínculo com o Club (acesso vazio, em `PT_BR`) é ruído para quem entrega pelo
nosso webhook `PURCHASE_APPROVED` → `/painel`; desvincule pelo menu `⋮` do card.

Checklist de entrega externa (obrigatório em todo produto):
- [ ] Webhook cadastrado com `PURCHASE_APPROVED` (+ cancelado/reembolso/chargeback)
- [ ] HOTTOK salvo e verificado no endpoint
- [ ] `Página de Obrigado` → `Página de obrigado externa` apontando pra `<site>/painel`
- [ ] Área de membros da Hotmart desvinculada (salvo pedido explícito do Club)
- [ ] Link de acesso externo preenchido com `<site>/painel` + aluno de teste real
- [ ] Casamento da ordem: se o checkout é link hospedado, a Hotmart não devolve
      `external_reference` — o único vínculo é o **e-mail do comprador**, e ele pode
      digitar um e-mail diferente do que deu no seu funil. Prever fallback manual.

## Trocar para área de membros externa (fluxo padrão, testado 2026-09-16)

Faça isso **por padrão** em todo produto novo (a exceção é o Club só com pedido
explícito da pessoa). Rota: `/{id}/content/add` → menu `⋮` do card (é
`querySelectorAll('button')[17]` nessa tela) → **"Trocar para área de membros
externa"** → modal de aviso → **"Usar área de membros externa"** → abre um
questionário (Memberkit/Kajabi/Astron/Cademi/Outra) que pode ser **Fechado sem
responder** → o formulário real fica atrás dele:

- `https://` → URL de login da sua área (ex.: `https://dominio/entrar`)
- `Digite um nome para aluno` + `Digite a senha do aluno` + `Reescreva a senha`
  → credencial de um **aluno de teste real** pra revisão da Hotmart

Depois `Salvar`. Confirme recarregando `/content/add`: se o `Link de acesso ao
produto: https://hotmart.com/PT_BR/club/...` desapareceu, desvinculou.

**Os inputs são React controlados.** `el.value = x` NÃO funciona (o botão Salvar
continua inerte). Use o setter nativo do protótipo:

```js
function S(el,v){const d=Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value');
  d.set.call(el,v);['input','change','blur'].forEach(t=>el.dispatchEvent(new Event(t,{bubbles:true})))}
```

Mesma regra vale pros switches (`[role=switch]`, Radix): só viram com a sequência
`pointerdown → mousedown → pointerup → mouseup → click` disparada no próprio
switch. `Salvar alterações` também.

Aluno de teste, quando a área é própria com login por e-mail/senha: criar o
usuário direto no banco com o mesmo esquema de hash do app (aqui
`scrypt$<salt hex>$<derived hex>`, 64 bytes, `password.normalize('NFKC')`) e
validar com `POST /api/session` antes de entregar a credencial pra Hotmart.


## Padrão de checkout da casa (regra de 20/11/2026) — vale neste gateway
- **Sem timer/contador (regra 20/11/2026):** o checkout nasce com **banner → formulário**, nenhum bloco « Contagem Regressiva ». Só entra timer se a pessoa pedir explicitamente; nesse caso, padrão nativo « Quantidade de tempo » de 15 min por visitante. Ver « Layout padrão do checkout ».
- **Confiança estilo Hotmart (só aqui, não no premium):** 3 cards de borda azul-clara (`#1b8fd1`), ícone azul à esquerda, título em itálico + subtítulo azul, traduzidos pro mercado: Privacidade ("Sua informação 100% segura", coroa de louros com estrela) · Compra segura ("Ambiente seguro e autenticado", escudo com check) · Conteúdo aprovado ("100% revisado e aprovado", check grande). Entram no builder (componente de imagem/HTML) abaixo do formulário, antes dos depoimentos.
- **Barra do timer Hotmart (só se a pessoa pedir timer):** vermelha full-bleed, contador grande `00:10:00` + ícone de cronômetro + "Discount available for a limited time only" traduzido.
- **Garantia sempre igual ao produto:** Brasil 7 dias · internacional 15 dias. Conferir no produto, no checkout e no selo.
- **Entrega:** "Acesso imediato por e-mail".
- **Banner:** gerado por `banner-checkout-gpt` (seta pequena pra baixo no rodapé da imagem, título, garantia, acesso imediato por e-mail, vitalício).
- **Confiança no estilo azul com cards (Privacidade · Compra segura · Conteúdo aprovado) é do Hotmart; no premium é ícone preto + texto, quando o gateway permitir bloco/HTML na página; visual-base em `modelos/checkout-base/index.html`.

## Criar ofertas (preços) em lote no produto — receita testada (07/12/2026)

Usado para criar dezenas de ofertas por combinação (PT/EUR não aceita order bump nativo: 1 oferta por combinação, preço = soma). Script pronto: **`scripts/criar-precos.py <productId> <combos.json> [moeda] [início] [fim] [prefixo]`** (usa `HOTMART_SESSION`, grava `CODIGOS-<id>.tsv` na pasta atual — rode de dentro da pasta do projeto). `combos.json` = lista de `{"name","cents"}` (centavos: 1280 = 12,80). Pula nomes que já existem (lê a tabela paginada). Rodar em segundo plano e **repetir** até fechar (ele é idempotente).

O formulário `…/products/manage/<id>/offers/add` é de web components e pegadinhas que custaram horas:
1. **Dropdown (moeda, forma): só `mousedown` no `<hot-select-option>` funciona.** `click` por ref, mouse real e `.click()` NÃO escolhem. Receita: `[...document.querySelectorAll('hot-select-option')].find(e=>e.textContent.trim()==='Euro').dispatchEvent(new MouseEvent('mousedown',{bubbles:true,composed:true}))` (as opções já estão no DOM, não precisa abrir a lista). Conferir no snapshot que o textbox ficou com o texto (`…: Euro`).
2. **Ordem:** moeda → forma («Pagamento à vista») → só então o campo Valor habilita (digita em centavos, formata sozinho) → nome e descrição por último. Forma de pagamento não muda depois de criar.
3. **Salvar fica abaixo da dobra** (seção «Conversão de moedas») e **o scroll é SUAVE**: `scrollIntoView({block:'center',behavior:'instant'})` e reler as coordenadas até **duas leituras seguidas coincidirem** (lendo no meio da animação o clique cai ~24 px fora e nada acontece, sem erro — foi isso que fez ~2/3 dos Salvar falharem). Clicar com mouse real: mover de longe → perto → ponto, `sleep 3` de hover, `down`/`up`. `.click()` por JS e clique repetido não ajudam (e arriscam duplicata).
4. **Depois do clique a Hotmart mostra «Estamos criando sua oferta…» por até ~2 min.** Esperar a URL voltar a `…/offers` (até 150 s). Navegar antes disso = não sabe se criou. Se deu timeout, **conferir a tabela antes de repetir** (duplicata).
5. Confirmar no fim: tabela «Mostrando N de M registros» + `grep` do TSV; sem nome repetido.
6. Depois de criar: preencher o link (`https://pay.hotmart.com/<checkout>?checkoutMode=10&off=<código>`), o painel de entrega (offers.mjs/equivalente) e o Trackeador (`hotmart-combos definir`), e rodar o `hotmart-combos` do Trackeador para ver que não sobrou FALTA.

## Ofertas por combinação (MB WAY/Multibanco com bump) — aprendido em 12/12/2026
- Cada combinação oferta × bumps é UMA oferta Hotmart com valor EXATO = oferta + bumps do Trackeador (o gate `_skills/low-checkout/scripts/gate-pt-hotmart.py` compara). Nome único por oferta; gravar os códigos (`off=`) em TSV nome/preço/código.
- Lote pela UI é lento e flaky (≈1–2 min por oferta, «Estamos criando» pode estourar timeout): rodar em segundo plano, conferir o log e **nunca regravar o TSV só com a releitura da tabela** (a paginação às vezes lê só parte; juntar com o TSV anterior).
- Depois de criar: gravar no Trackeador (`cg hotmart-combos definir`), no `offers.mjs` do painel e rodar o gate.
