---
name: low-checkout
description: Etapa E8 do sistema LOW-TICKET — cadastra a oferta e as peças do funil no gateway, com banner, capa, PDF de entrega, webhooks nos 2 destinos e registro do código. Use para "cria o checkout", "cadastra na Wiven/Mundpay", "banner do checkout", "webhook", "link de checkout", "checkout no Trackeador", "Checkout Global".
---

<!-- gate-anti-vazamento -->
> **🔒 GATE ANTI-VAZAMENTO (obrigatório, vale antes de qualquer passo desta skill).** Esta skill é **modelo** reutilizável e compartilhável: nada de oferta real entra nela nem sai dela para um pacote público. Isso inclui **imagem** (capa, mockup, story, print de página ou de checkout, foto de produto, depoimento, rosto de pessoa real, print de anúncio ou de vídeo de terceiros), **nome** (oferta, produto, marca, expert, mentor, concorrente, cliente), **preço, copy, domínio, conta e ID**. Em exemplo, use `Oferta Exemplo`, `nicho`, `Mentor`.
> **Onde esta skill pedir uma imagem de REFERÊNCIA:** use só (1) a que a **pessoa anexar nesta sessão** (fica na pasta da oferta dela, nunca em `skills/`), (2) uma **imagem gerada nova**, sem marca, sem nome e sem rosto real, ou (3) a **descrição escrita** em `low-ticket/references/REFERENCIAS-VISUAIS.md`: descreva à pessoa o que ela precisa trazer e **pergunte**, em vez de inventar ou de buscar em outra oferta. Se um passo citar um arquivo de imagem que não existe aqui, ele pertence a uma oferta real e foi retirado de propósito.
> Regra completa e checklist de saída: `low-ticket/references/GATE-ANTI-VAZAMENTO.md`.

# low-checkout — E8, checkout

> **Vocabulário e plataforma (regra de 10/12/2026):** pop-up/saída com «Completo mais barato» = **upgrade**, não upsell/downsell; App = bump, nunca upsell; checkout redirecionado (ex.: Hotmart) exige o MESMO funil nos dois lados, e os botões da área de membros seguem o checkout do mercado (Portugal = Hotmart; outros = Trackeador; trocou o checkout, troca os links). Fonte: `low-ticket/references/GLOSSARIO-FUNIL-E-PLATAFORMAS.md`.


**Entrada:** página (E3) · `FUNIL.md` (E7) · `OFERTA.md` (preços, mercado).
**Saída:** produto + ofertas no gateway · link de checkout nos botões · linha em `_memoria/contas-e-codigos.md`.

## Antes de tudo
- **Produto novo = rodar `low-ticket/references/CHECKLIST-PRODUTO-NOVO.md`** (passo a passo com prova de cada peça:
  escolha, preço, entregável, gateway + membro, servidor, área, funil, publicar, registrar). Este arquivo é o
  detalhe do passo 4 (gateway); ele não substitui o checklist.
- **Preço/deg e oferta de membro:** `low-ticket/references/ESCADA-DE-PRECO.md` (fonte única; piso internacional 2,90,
  degraus ,90, membro 1 degrau abaixo do menor preço do item no funil, nunca sobe se já existe). Não inventar degrau nem piso.
- **Fatos:** `_memoria/contas-e-codigos.md` (gateway, conta, código, perfil de browser). Nunca de cabeça.
- **Gateway pelo mercado:** **Portugal → híbrido (nosso checkout + Hotmart), ver «Caso: checkout próprio + Hotmart»** · BR → `wiven-checkout` (conta em `_memoria/contas-e-codigos.md`) ·
  EUR/USD → `mundpay` · global → `cooud-checkout` · LATAM → `zenith-gateway` · 250 Atividades → `ggcheckout-produto` ·
  Mercado Pago (Argentina/LATAM pelo nosso `checkout-premium`) → `mercadopago-checkout` · Leona Pay (MB WAY/Portugal, OXXO/SPEI, PSE/Nequi, pagamento local LATAM) → `leonapay-checkout` ·
  Hotmart (quando a pessoa escolher) → `hotmart-produto-playwright`, seção "Rastreamento com o AdsTrackeador" obrigatória.
- **Checkout é o do Trackeador (Checkout Global, `trackeador cg …`)?** Siga a seção «Caso: checkout próprio no Trackeador» abaixo. O CLI muda rápido: rode `trackeador update` antes de concluir que uma opção «não existe» (o pop-up de saída e a conexão Stripe de teste só apareceram em versões novas).
- **Trackeador na organização certa (incidente 04-06/11/2026, oferta piloto):** a oferta foi criada na organização errada, e o funil ficou sem medir.
  Antes de `trackeador init/checkout create/dashboard create`, confirme com a pessoa **de qual organização é a oferta**. Passe sempre `--org <org>` e `--dashboard <oferta>`.
  Nunca crie dashboard só para destravar um comando. Relate tudo o que criou (dashboard, conexão, pixel, host).
- **Gateway novo ou primeira vez nele? Leia a documentação OFICIAL antes de ligar** (regra de 06/11/2026). A Hotmart quebrou
  porque o preset foi escrito sem a doc. Confirmar: onde vai o token (header/corpo), qual parâmetro do link volta no webhook
  com o id da visita (e o limite de tamanho), os eventos e o comportamento do botão "testar". Divergiu do preset do
  Trackeador → corrigir o preset (skill `trackeador`, § "Antes de ligar gateway/checkout"), nunca remendar só a oferta.
- **Uma oferta = um dashboard + uma conexão + um CADASTRO de pixel próprios.** Não aponte a oferta para o cadastro de pixel de outra oferta. O dataset do Meta só é o mesmo de outra oferta quando a pessoa decidir assim (ex.: mesmo produto em outro idioma); aí vale um cadastro por dashboard, e o script da página leva o `?pixel=<uuid>` do cadastro DESTE dashboard (`low-gates-no-ar` › Gate 0c).
- **Um perfil de browser por pane**, sempre headed.

## 🔒 Cadastro de oferta no Trackeador = TUDO LIGADO antes de vender (Lua, 14/12/2026)
Toda oferta cadastrada no Trackeador sai com os 5 itens abaixo LIGADOS e conferidos por comando; «configurado» sem a prova não vale. A pessoa mandou: «sempre no cadastro do Trackeador isso aí tudo tem que ser ligado» (caso: Oferta Exemplo B ES nasceu com e-mail de compra e recuperação por e-mail DESLIGADOS; o WhatsApp e o webhook estavam ligados).
1. **Webhook de saída de entrega** ativo cobrindo TODOS os produtos da oferta (`trackeador webhooks list`; `cg produtos status <slug> --entrega webhook` = «Compra aprovada… sim»; gate `low-checkout/scripts/gate-pt-hotmart.py` sem «webhook de entrega cobre o produto» faltando).
2. **E-mail de compra realizada:** `trackeador email compra "<oferta>" on` (confere com `trackeador email --dashboard "<oferta>"` → «Compra realizada: ligado»).
3. **Recuperação por e-mail (3 passos):** antes, `trackeador email saida "<oferta>" --checkout <link da saída> --de <preço> --por <preço> --moeda <moeda>` e `trackeador email recuperacao oferta --url <link da saída> --de … --por … --dashboard "<oferta>"`; depois `trackeador email teste --idioma <idioma> --dashboard "<oferta>" --tipo compra`, `trackeador email recuperacao testar --idioma <idioma> --dashboard "<oferta>"` e `trackeador email recuperacao "<oferta>" on` (confere: «ligado (passos 1+2+3) · testado · oferta de saída ok»). `trackeador email status "<oferta>"` tem de listar tudo ✓.
4. **WhatsApp de recuperação** ligado na oferta (`trackeador whatsapp status --dashboard "<oferta>"`: 3 mensagens, modelos aprovados no idioma da oferta; enviar o teste `trackeador whatsapp teste "<oferta>" carrinho_abandonado`).
5. **WhatsApp de compra / acesso liberado** (`trackeador whatsapp acesso status`: a oferta aparece com o idioma «aprovado»).
Prova (saída dos comandos) vai colada no `STATUS.md` da oferta; os 5 itens entram no gate da oferta (`low-gates-no-ar`) e no passo 12 (E8) da skill `low-ticket`. Quem liga é o agente quando a pessoa manda; sem ordem, o agente prepara tudo e pede o «liga».

## Caso: checkout próprio + Hotmart ao mesmo tempo (híbrido, pessoa, 30/11/2026)
> **★ PADRÃO PARA PRODUTO NOVO DE PORTUGAL e casos iguais (regra de 30/11/2026):** não perguntar se é híbrido; todo
> produto novo PT já nasce assim (nosso checkout + MB WAY/Multibanco na Hotmart). « Casos iguais » = outro mercado
> em que a pessoa mandar um método local pela Hotmart. Onde esta seção disser o contrário do «Gateway pelo mercado»
> abaixo, **vale esta seção**. Já no passo 1 (produto + peças + membro), criar cada preço nos dois lados.
A página vende pelo **nosso checkout**; no(s) método(s) que a pessoa mandar (ex.: MB WAY e Multibanco em Portugal) o
nosso checkout **redireciona para um link da Hotmart**. Cada preço precisa existir **nos dois lados**.
1. **Na Hotmart:** uma oferta para **cada** produto/preço do nosso checkout que for redirecionar: front, saída, upsell
   **e as ofertas de membro**. Peça sem oferta na Hotmart não tem para onde redirecionar. Mesmo valor dos dois lados.
2. **No nosso checkout:** ligar o link em cada produto (painel: Produto → Pagamento; é lá também que se desliga).
   Conferir no checkout no ar, sem pagar: aviso da Hotmart aparece, o total continua certo.
   **Order bump no híbrido (regra de 02/12/2026):** a Hotmart não leva bump com MB WAY e não dá para « pausar » o pedido para
   o cliente escolher depois. Solução: o bump é escolhido no **nosso checkout (checkout do Trackeador)** e, no clique em
   pagar, o redirecionamento cai na **oferta da Hotmart que casa com a combinação marcada**. Por isso criar na Hotmart,
   no produto da entrada, **uma oferta por combinação**: básico · básico + bump 1 · básico + bump 2 · básico + bump 1 + 2 ·
   (e o mesmo para Completo/Saída/Upgrade quando existirem). Preço da oferta = soma exata dos dois lados; nome da oferta
   traz a combinação (ex.: « Essencial + nicho + Kit Manuais »); tabela `combinação · oferta Hotmart · checkout próprio`
   gravada no `STATUS.md`. O bump marcado tem de liberar na área exatamente o que a combinação inclui (passo 4) e
   a conexão Trackeador tem de registrar front e bump em linhas separadas. Testar cada combinação sem pagar antes do tráfego.
   **Reforço (regra de 06/12/2026):** é por isso que o redirecionamento já abre na Hotmart **com o valor cheio da combinação** (produto + variação + bumps marcados): a Hotmart não vê order bump em Portugal, então nenhuma combinação pode depender de bump escolhido lá. Crie as ofertas por **variação de produto** (Básico/Completo/Saída/Upgrade) × **combinação de bump** antes de ligar o redirecionamento. **A confirmar com a pessoa:** para cartão, o comprador pode ir à Hotmart direto (sem passar pelo nosso checkout)? Até ela confirmar, cartão segue pelo nosso checkout como os outros métodos.
   **Peças de upsell não viram combinação de entrada:** o produto de upsell (ex.: nicho, Egípcio, combo) não é
   criado como grupo de entrada; fica como produto/oferta própria para o funil de upsell e para a oferta de membro.
3. **Webhooks (4 caminhos):** entrega e medição para o nosso checkout **e** para a Hotmart. Ligar o botão antes do
   webhook = venda sem acesso e sem registro. Conexão Hotmart no Trackeador: todos os eventos + hottok como segredo.
4. **Área de membros:** a área que o comprador usa precisa **liberar pelos dois gateways**, cada peça com sua chave
   (código de oferta/produto → item). Comprar o Completo não libera peça vendida à parte. Com mais de uma área
   (clone, área externa), conferir para onde cada gateway entrega **antes** de pôr link de oferta no card bloqueado.
   **Oferta Exemplo (regra de 02/12/2026):** a área de membros é a **da <SÓCIO>**, `https://<Oferta Exemplo>-pt.pages.dev/panel`,
   e não a `<subdominio>.<seu-dominio>` usada antes; a Hotmart é a **da <SÓCIO>** (perfil `hotmart-<SÓCIO>`), nunca a do Sócio.
   Webhooks de entrega e links de card apontam para esta área.
5. **Cards bloqueados da área:** botão = link da oferta de membro no nosso checkout (preço pela `ESCADA-DE-PRECO.md` §5).
6. **Venda sem webhook** (já ocorrida): registrar uma única vez com o ID de transação da Hotmart, para o aviso
   atrasado atualizar a mesma venda; envio ao Meta só com ordem.
7. **Prova:** por gateway, um evento real 2xx na entrega e na medição e o item abrindo na área. Nunca simular venda
   paga em conexão com envio ao Meta ligado.

### Checklist: o que CRIAR na Hotmart quando a oferta é de Portugal e o checkout é o nosso (regra de 06/12/2026)
Vale para toda oferta PT em modo híbrido. A Hotmart serve só de destino do MB WAY/Multibanco; quem vende é o nosso checkout.
1. **UM produto** (eBook, EUR, país principal Portugal, idioma Português (Portugal), reembolso 15 dias, pagamento à vista,
   «incluir impostos no preço» ligado) com o nome público da oferta. Todas as ofertas moram **dentro dele**; não criar um produto por bump.
2. **Ofertas = «Novo preço»** do produto (`/products/manage/<id>/offers` → Novo preço: nome, descrição da página de pagamento,
   moeda Euro, pagamento à vista, valor). Criar **uma por combinação**: cada variação de entrada (Básico, Completo, Upgrade, Saída) ×
   cada subconjunto dos bumps elegíveis dela, incluindo «sem bump». O preço-base do produto já é a primeira (variação sem bump).
   Preço = soma exata (entrada + bumps marcados), IVA incluído; nome traz a combinação («Básico + Oferta Exemplo I + App»).
   Contagem = soma de 2^(bumps elegíveis) por variação (ex.: 16 + 16 + 8 + 8 = 48). Gerar a lista por script, nunca à mão.
3. **Peças de upsell e de membro = ofertas avulsas** (produto próprio, uma oferta por degrau da `ESCADA-DE-PRECO.md`), **não** combinação de
   entrada e **não** funil one-click na Hotmart. Membro = 1 degrau abaixo, piso 2,90.
4. **NÃO criar na Hotmart:** order bump, contador/cronómetro, funil de vendas, upsell one-click, PDF/arquivo de conteúdo (a entrega é a
   **área de membros externa**, não o produto da Hotmart).
5. **Formas de pagamento** (`/products/manage/<id>/tools/checkout/settings`, config por produto; salvar e reabrir para conferir):
   ligar MB WAY, **Multibanco = toggle «Boleto bancário» (e «Boleto bancário (dispositivo móvel)») — em PT ele é o Multibanco, fica LIGADO**,
   cartão, PayPal, Apple Pay, Google Pay, débito bancário (SEPA), Klarna Pay Now/SOFORT, Pay by Bank. Desligar Pix automático,
   Mercado Pago, Servipag, Klarna «Buy now, Pay later», Kueski. Telefone do comprador desligado.
6. **Webhooks na conta (Ferramentas → Webhook):** um de **entrega** (URL da área de membros da oferta) e um de **medição** (Trackeador),
   versão 2.0.0, **todos os eventos (16)**, produto = o da oferta, caixa de conformidade marcada. A URL de entrega é a da área da oferta;
   sem área no ar, anotar a pendência em vez de inventar. Conexão do Trackeador da oferta tem de existir antes (org e dashboard da oferta).
7. **Link de cada oferta:** `https://pay.hotmart.com/<checkout do produto>?checkoutMode=10&off=<código>` (o checkout está em
   Links de divulgação → Página de pagamento). Produto em **rascunho** devolve «Produto indisponível»: os links só abrem depois de
   «Finalizar cadastro»/aprovação. Gravar `combinação · off · preço · link` em `trabalho/COMBOS-HOTMART-<PAIS>-<data>.md` (+ `.json`) e no `STATUS.md`.
8. **Antes de Finalizar cadastro:** as 4 etapas verdes (básicas, preços, página de vendas, dados pessoais) e «Conteúdo do Produto» exigido
   pela Hotmart; entrega = área externa (ver skill `hotmart-produto-playwright` § Área de membros externa). Enviar para aprovação só com ordem.
9. **Automação (lições):** dropdowns da Hotmart só respondem a clique de mouse real (`agent-browser mouse move/down/up` em coordenada lida
   do DOM) ou a `click @ref` seguido de clique no `hot-select-option`; formulário «Novo preço» demora até ~20 s para renderizar; a tabela de
   ofertas pagina de 10 em 10 (ler todas as páginas antes de contar); cerca de 30 s por oferta. Script de referência:
   `LOW-<ORGANIZAÇÃO>-NOVA/Oferta Exemplo E/trabalho/gerar-combos-hotmart-pt.py` (gera) e `trabalho/hotmart-tmp/criar-precos.py` (cria pela UI, pula as que já existem).

### Oferta PT híbrida: criar TUDO de uma vez, na ordem (regra de 06/12/2026: «quando criar as ofertas, cria logo tudo; não pode faltar»)
Falhou no Oferta Exemplo E: Hotmart e Trackeador foram montados em momentos diferentes e sobraram lacunas (bumps do Completo com
preço diferente nos dois lados, oferta de saída do Completo sem combinações, links sem cadastrar). Daqui em diante, ao criar a oferta PT,
um agente só fecha estas etapas **na mesma sessão** (ou delega todas juntas), e só dá a oferta por criada com a prova do passo 9:
1. **Uma tabela-mãe antes de tudo** (`trabalho/TABELA-PRECOS-<PAIS>.md`): cada produto do Trackeador × cada oferta (front, saída/pop-up,
   upgrade) × preço × **preço de cada bump NAQUELE produto** (o mesmo bump pode custar valores diferentes por produto). Hotmart e Trackeador
   saem **desta** tabela por script; nunca digitar valor duas vezes. Conferir com a pessoa só se algum valor não estiver nela.
2. **Contar as ofertas Hotmart a partir da tabela, incluindo a oferta de saída de CADA produto** (a de saída herda os bumps do produto onde mora:
   o `saida-upgrade` do Completo tem os bumps do Completo, não os do Upgrade, e precisa das próprias 2^n combinações). Contagem = Σ por
   (produto × oferta) de 2^(bumps desse produto). Não reaproveitar link de outra oferta «por ter o mesmo preço-base».
3. **Hotmart:** criar as ofertas todas (checklist acima) e gravar `COMBOS-HOTMART-<PAIS>-<data>.json` com `produto-trackeador · oferta · bumps · off · valor · link`.
4. **Trackeador, estrutura:** dashboard próprio (mercado PT), produtos, ofertas, Biblioteca (bump/upsell), `cg bumps <produto> add --oferta`,
   pop-up de saída de cada produto (`--popup-saida <código>`), entrega (`--link-entrega`), idioma pt-PT, imagens (capa, banners).
   Item de Biblioteca com bump E upsell de mesmo título: `cg ofertas-de-bump criar` cai no grupo do **upsell** e nasce como upsell; para
   um preço novo de bump, crie o item novo com `cg biblioteca criar --tipo bump` e ligue pelo **id**. Trocar a oferta de um bump no produto =
   `cg bumps <produto> remove` + `add` (não há «trocar»; mudar a oferta troca o id e **apaga os combos Hotmart já gravados** daquele produto).
   Portanto: fechar preços de bump ANTES de cadastrar os combos.
5. **Trackeador, links Hotmart:** primeiro o link base de cada oferta (`cg hotmart-externo --checkout <slug> --oferta <código> --url …`; o
   produto precisa do link base **sem** `--oferta` antes de qualquer combo), depois cada combinação com
   `cg hotmart-combos definir <slug> --oferta <código> --bumps <n,n> --url …` (**CLI 1.73: o subcomando vem ANTES do produto**; o `--help` mostra errado).
   Script: `trackeador-hotmart-combos.py` da oferta PT de referência. Conferir `cg hotmart-combos <slug>` = **0 combinações «FALTA»** em todos os produtos e
   o valor «oferta na Hotmart» igual ao da tabela-mãe.
   **Saída automática e pop-up também (12/12/2026, buraco do PT):** TODA oferta que o comprador pode alcançar (front, `saida-upgrade`, `sortie`, upgrade) precisa
   do link base e de **um combo por combinação de bumps**; o preço do bump é do PRODUTO (Completo pode ter bump mais caro que o Essencial), então cada produto tem a sua tabela.
   **A oferta oculta `saida-auto` NÃO aceita combos** (`cg hotmart-combos definir` responde «oferta não está ativa neste produto») e a escada de saída/voltar cai nela quando existe.
   Receita: criar a `sortie` VISÍVEL (4,90, `--papel upgrade`, `--de <preço da oferta de cima>`) em cada produto, gravar os combos nela, `cg ofertas <produto> remover saida-auto --yes`
   (a escada passa a usar a `sortie`) e gravar o link base de saída com `cg hotmart-externo --checkout <slug> --oferta saida-auto --url <link do 4,90>` (é a chave que `cg saida … ver` lê).
   Cada oferta Hotmart nova entra também em `site/server/offers.mjs` (Saída = plano Básico + bumps) antes de publicar o painel. Caso real: PT, carrinho de 19,60 € sem oferta na Hotmart.
   **Valor mudou na página/Trackeador ⇒ muda na Hotmart** (e vice-versa): a oferta da Hotmart tem de cobrar EXATAMENTE oferta + bumps do Trackeador; o gate abaixo prova.
6. **E-mail e recuperação** (a pessoa liga; o agente deixa pronto): idioma pt-PT (`email idioma pt-PT --dashboard`), modelo de compra em PT-PT
   (`email modelos editar pt-PT`, tratamento por «tu» como o PDF), entrega (`email entrega <dashboard> --url <painel>`), oferta de saída
   (`email saida` e `email recuperacao oferta` com o link da oferta de saída, preço «de/por»). `email status <dashboard>` sem pendência exceto o teste.
7. **Entrega:** PDF de entrega (modelo Wiven) com o link do painel, servidor/painel no ar e webhooks (passos 3 e 4 do caso híbrido) antes de ligar.
8. **Não ligar** produto, CAPI nem pixel de produção sem ordem; ela liga compra/recuperação e envia o teste de e-mail.
   **Pixel do dashboard (regra de 07/12/2026):** o agente PODE cadastrar o pixel da oferta (`trackeador --org <org> pixel create … --dashboard <oferta>`), mas só depois do "sim" explícito da pessoa a um resumo (organização, dashboard, nome, dataset). É etapa obrigatória, feita junto da pergunta de cadastrar a conexão e de LIGAR o envio (CAPI); ligar o envio é confirmação própria, nunca automática. Token do pixel nunca no chat: a pessoa cola em Config → Pixels ou vem de variável de ambiente já configurada. Passo a passo: `low-gates-no-ar` › Gate 0c.
9. **Prova de fechamento (obrigatória no STATUS):** `cg produtos status` de cada produto, `cg hotmart-combos` de cada produto (0 FALTA), `cg bumps
   <produto> listar` com os preços da tabela-mãe, `email status` e a contagem Hotmart = contagem da tabela-mãe. Qualquer «falta/depois» vira
   pendência escrita com dono e motivo, nunca omitida.
   **🔒 UPSELL/DOWNSELL = UM FUNIL POR GATEWAY, CADA UM COM A SUA PÁGINA E O SEU CÓDIGO (regra de 12/12/2026).** Checkout híbrido (ex.: Portugal = Trackeador + Hotmart MB WAY/Multibanco) tem DOIS caminhos de compra e cada um precisa do seu funil completo: (1) quem paga no **Trackeador** (cartão, débito, Google Pay, Apple Pay, PayPal) segue o funil do Trackeador (`cg funil <slug> ligar --upsell <id> --downsell <id>`, itens da Biblioteca, códigos/ofertas do Trackeador); (2) quem é mandado para a **Hotmart** segue o funil da Hotmart: PÁGINA de upsell/downsell própria no site (modelo `site/offre-app/` da FR: `court.html`, `court-derniere.html`, `journal*.html`, `guide-nicho*.html`…), com o CÓDIGO da oferta da Hotmart dentro, oferta de upsell e de downsell criadas na Hotmart, Funil de Vendas da Hotmart (entrada → upsell → downsell → Obrigado `/painel`) ATIVO, e os códigos novos no `offers.mjs`/webhook do painel. Uma oferta nunca depende do funil do outro gateway. Cada upsell que existe num lado tem o equivalente no outro, com o mesmo conteúdo e o preço da escada. Ao construir a oferta, a ficha lista os upsells/downsells e, para CADA gateway em uso, o par «página + código + passo do funil»; sem isso o funil não está pronto. A oferta espelho (ex.: FR com 3 upsells + downsell) define a quantidade: cobrir todos ou registrar a decisão da pessoa.
   **Paridade do funil com a oferta espelho (12/12/2026):** `cg funil <slug> ver` de cada produto com os upsell/downsell LIGADOS como na oferta de
   origem (ou equivalente decidido pela pessoa). «sem upsell ativo» em oferta que a origem tem upsell = pendência aberta, não «depois». Item de
   Biblioteca solto (upsell sem produto ligado) também é buraco. Comparar lado a lado com a origem: `cg funil`, `cg bumps`, `cg saida produto … ver`
   (preços de bump por produto, upsell, downsell, saída) e `cg checkout eventos <conexão>` (webhook de medição com todos os eventos).
   **GATE DE PORTUGAL (regra de 12/12/2026) — obrigatório em TODA oferta PT híbrida (Hotmart + Trackeador), antes de ligar, antes de tráfego e a cada mudança de preço, bump ou oferta:**
   `python3 _skills/low-checkout/scripts/gate-pt-hotmart.py --org <org> --produtos <slug1,slug2,…> --hotmart-tsv <códigos.tsv> --offers <site/server/offers.mjs> --pagina <site/index.html> [--ao-vivo --hotmart-produto <id> --sessao hotmart-<SÓCIO>]`.
   Falha (exit 1) se: combo «FALTA» · link sem `off=` · escada de saída/voltar levando a oferta sem combos · saída sem oferta na Hotmart · **valor da Hotmart ≠ oferta + bumps do Trackeador** (ou sem prova de valor) · código fora do `offers.mjs` · preço do Trackeador ausente da página · funil sem upsell/downsell.
   **🔒 PRODUTO NOVO, CLONADO OU DE TESTE DE PREÇO (`cg produtos clonar`, `t790`, `-teste`, página `/offre`…) NASCE FORA DOS FILTROS DOS WEBHOOKS (regra de 12/12/2026). Os webhooks de SAÍDA do Trackeador (entrega/painel e medição) filtram por produto (`product_ids` = `checkout.id` de `cg links <slug> --json`); clone não entra sozinho, vende e NÃO libera acesso (caso FR `/offre`, produtos `cal-mag-fr-t790-*`: vendia sem entregar e sem upsell). No MESMO ato de criar/clonar: (1) `trackeador webhooks editar <id> --produtos <ids antigos + novos>` em TODOS os webhooks de entrega e de medição da oferta; (2) `cg funil <slug> ligar --upsell … --downsell …` igual ao produto de origem; (3) conferir `cg produtos status <slug> --entrega webhook` = «Compra aprovada… sim» + linha «Webhooks:»; (4) rodar `_skills/low-checkout/scripts/gate-pt-hotmart.py` (G8 = entrega, G6 = funil; `--sem-hotmart` para oferta só no Trackeador, ex. FR). Produto sem esses 4 itens não pode receber tráfego nem link de página.**
   **FUNIL DA HOTMART SE MONTA POR SCRIPT, NÃO À MÃO (12/12/2026).** Cada oferta de entrada tem o seu funil (Início → Upsell → Downsell → Obrigado, aceitar e recusar do downsell vão ao Obrigado). Receita: criar as ofertas de upsell/downsell no produto (`criar-precos.py`), gerar as páginas com o widget oficial (`<div id="hotmart-sales-funnel">` + `checkout.hotmart.com/lib/hotmart-checkout-elements.js`, link de checkout só como reserva), publicar, e rodar `_skills/low-checkout/scripts/hotmart-funil-upsell.py` (API da própria tela via `agent-browser eval`; idempotente; `--pular-bump <produto>` não cria funil para quem já levou o produto do upsell no bump). O `eval` do CDP morre em ~30 s: rodar em blocos de 3 ofertas (`--so a,b,c`). Funil nasce INATIVO; ligar só com o OK da pessoa, depois do gate G9 (`gate-pt-hotmart.py --funis-hotmart "<prefixo>" --combos-json <json>`, `--exigir-funil-ativo` no dia do tráfego). **Ativar (depois do OK da pessoa):** `--ativar` no mesmo script, ou `PUT https://api-vlc.hotmart.com/funnel/rest/v1/funnel/activate/<id>` (endpoint que a tela usa; sem corpo). Conferir com `--exigir-funil-ativo` = 0 falhas e `GET funnel/<id>` com `active:true`; checar também 4 etapas, página do upsell no site do checkout e formas do funil (cartão/PayPal/Apple Pay ligados, Pix/boleto desligados).
   **SIGLA DO CHECKOUT NO FIM DO NOME DE TODO UPSELL E DOWNSELL (regra de 12/12/2026).** Nome de upsell/downsell termina em ` - <SIGLA>` do checkout onde ele vive: **Hotmart = `HOT`**, **Cakto = `CKT`**, **Trackeador = `TRACK`** (demais: 3 letras do gateway, registrar aqui). Ex.: `Upsell App 5,90 - HOT`, `Downsell App 3,90 - HOT`, `App Oferta Exemplo E — última chance - TRACK`. Vale para: item da Biblioteca do Trackeador, oferta/etapa/funil na Hotmart (etapa do funil, nome da oferta), oferta na Cakto, arquivo de página (`oferta-app-hot/`) e linha de tabela de funil. Serve para nunca confundir o mesmo upsell em dois checkouts (Portugal tem Trackeador + Hotmart). Peça nova nasce com a sigla; peça antiga ganha a sigla quando for mexida.
   **MAPA DO CHECKOUT VIVO EM TODA OFERTA COM CHECKOUT (regra de 12/12/2026).** A oferta tem `MAPA-CHECKOUT.md` na raiz com: o link final de cada plano e de cada gateway (com a sigla), os valores de plano, bump, upsell e downsell, os SKUs e o que cada um libera, a organização (org, dashboard, produtos, conexão, webhooks, pixel), as páginas de funil com o código de cada checkout, as contas e o e-mail, os scripts/automações em uso (`roadbugs`) e as pendências. Regerado depois de qualquer mudança de preço, oferta, bump, funil, link, página ou webhook; nunca um mapa solto escrito à mão. O gate é a prova; o mapa é o retrato que evita buraco e confusão entre gateways. Modelo gerado por script: `trabalho/mapa-<data>/gerar-mapa.py` (lê Trackeador `--json`, combos, TSV, `offers.mjs`, páginas).
   **Produto novo/clonado (`t790`, teste de preço, `cg produtos clonar`) entra no filtro dos webhooks de ENTREGA e de medição no mesmo dia** (`trackeador webhooks editar <id> --produtos <ids dos checkouts>`; o id vem de `cg links <slug> --json` → `checkout.id`): o filtro é por produto, clone nasce fora e vende sem liberar acesso. O gate confere (G8).
   Saída 0 = pode ligar. Colar o resultado no `STATUS.md`. Preço mudou na página? Mude no Trackeador, mude a oferta na Hotmart, regrave o TSV/`--ao-vivo` e rode o gate de novo.

## Caso: checkout próprio no Trackeador (Checkout Global) — procedimento (30/11/2026)
Vale quando o checkout da oferta é o `pay.adstrackeador.com/<produto>/<oferta>` (ou domínio próprio). Skill do produto:
`trackeador` (comandos `cg …`). Sem dado da empresa aqui: org, conta, ids e segredos moram em `_memoria/` e na pasta da oferta.
0. **Perguntar, nunca assumir:** organização, dashboard (a oferta), conta de recebimento (`cg conta listar`), produtos e
   preços, e **qual conta PayPal recebe** (a cada oferta). Conferir a conta antes de criar qualquer coisa.
1. **Estrutura = uma tela de checkout por conjunto de bumps.** Produto do Básico (a oferta de **saída** é uma oferta
   dele, `--papel upgrade`, com preço «de»: usa os mesmos bumps), produto do Completo, produto do Upgrade avulso.
   `cg produtos criar --name … --titulo … --dashboard … --conta … --slug … --moeda EUR --modo-moeda tabela
   --status rascunho --ambiente sandbox --modelo estilo_cakto --cartao na-pagina` e
   `cg ofertas <produto> criar --code … --name … --preco … --de … --papel front|upgrade`.
2. **Modelo:** estilo Cakto, cartão na própria página (Stripe Elements). No Checkout Global **nada abre sozinho**
   (regra de 26/11, mais nova que o item 5b abaixo): a pessoa clica na forma e os campos aparecem. Sem temporizador.
3. **Imagens no tamanho do slot, dentro da pasta da oferta** (`cg imagens` mostra a tabela): banner desktop 1600×900,
   celular 1080×1350 (4:5; arte quadrada sobe com aviso, gerar a 4:5), capa 600×600, bump 400×400; JPG ≤ 400/200/150 KB.
   **A imagem só carrega com o produto em status `ativo`** (rascunho dá 404 até no painel): pôr `ativo` mantendo
   Sandbox e desligado; ele continua sem vender.
4. **Order bumps:** cada bump nasce UMA vez na Biblioteca, com imagem (`cg biblioteca criar --tipo bump --dashboard …
   --de …`). Preço diferente por tela = oferta do bump (`cg ofertas-de-bump criar --item … --tipo checkout --nome …
   --preco … --de …`); ligar com `cg bumps <produto> add "<bump>" --oferta "<nome>" --ordem N`. Ordem do menor ao maior
   preço, upgrade primeiro no empate. Fechar com `cg verificar-bumps`. Preços: matriz da oferta + `ESCADA-DE-PRECO.md`.
5. **Pagamento (a armadilha):** o padrão da organização pode trazer contas de OUTRAS ofertas na frente da cadeia.
   **Sempre definir a cadeia no produto:** `cg pagamento definir '*' card|apple_pay|google_pay --cadeia "<conta da
   oferta>" --produto <p>`, PayPal só com a conta que a pessoa confirmou, cripto desligado, e provar com
   `cg pagamento simular <p> --pais <país> --valor <v>`. Formas locais de outros países vindas do padrão: perguntar se
   desliga. Conferir na Stripe (CLI/MCP, **só leitura**) que cartão, Apple Pay e Google Pay estão ligados; PayPal não
   existe na Stripe de conta brasileira (vem da conta PayPal separada). Detalhe: `stripe-checkout`.
6. **Sandbox nunca cobra com conta real.** Compra e conta de teste são opcionais (CLI ≥ 1.26.2). PayPal de teste:
   `cg gateway criar paypal` + `cg gateway credencial … --mode sandbox` (webhook sandbox com a URL do app, não o endereço
   que o CLI imprimir se vier `0.0.0.0`). Stripe de teste exige chave de teste no servidor da instância (administrador).
7. **Pop-up de saída:** a oferta de saída vale o MESMO valor na página de vendas e no checkout. No checkout:
   `cg produtos editar <p> --popup-saida <oferta> --popup-texto "…"` (CLI ≥ 1.26.0). No site, o botão do pop-up aponta
   para o link dessa oferta.
8. **Entrega do acesso (o Trackeador não entrega sozinho):** a área de membros precisa de uma rota que receba o
   webhook de SAÍDA: `POST <área>/painel/api/webhooks/trackeador`, header `X-Trackeador-Signature: t=<unix>,v1=<hex>`
   com HMAC-SHA256 de `t.<corpo cru>` (tolerância 5 min), segredo na variável `TRACKEADOR_WEBHOOK_SECRET` (sem ela,
   503); ignora `test:true`; lê `event_type`, `transaction_id`, `buyer_email` e `data.items[{code,name}]`; um
   `purchase.approved` já traz bumps e upsell; reembolso/chargeback/cancelamento revogam só o que aquela transação
   acrescentou; idempotente por transação. Depois: `trackeador webhooks criar … --url … --eventos … --produtos …
   --desligado`, guardar o segredo (aparece uma vez) em arquivo `chmod 600` fora do projeto, colocar na variável do
   servidor (quem administra), ligar o webhook, `trackeador webhooks testar` (200 «ignorado: teste») e
   `cg produtos status <p> --entrega webhook`. Código de referência: o servidor de uma oferta que já tem o receptor
   (`server/trackeador-webhook.mjs` + testes).
9. **Subir produção:** `cg produtos status <p> --entrega webhook|link` sem pendência; produção só com
   `--ambiente producao --confirmo` + `--ligar`, e só com a ordem. Trocar os botões do site **só do domínio que
   ela indicar** e manter a Hotmart até ela aprovar. Rollback: `--desligar` e `pages-proxy`.
10. **Registrar no mesmo dia** (`_memoria/contas-e-codigos.md` + doc da oferta): produtos, links, webhook de saída (id,
    nunca o segredo), pendências.

## Passos
1. Produto principal + ofertas (planos) + cada peça do funil (bump, upsell, downsell, upgrade, combo).
   **Toda peça nasce com a oferta de membro SEPARADA no mesmo ato** (nunca a oferta do funil como « membro »),
   preço pela `ESCADA-DE-PRECO.md` §5, nome `<item> - Área de Membros`, redirect `/painel`. Registrar a tabela
   `peça | produto | oferta funil | oferta membro | checkout | preço` num arquivo da oferta (passo 4 do checklist).
   **REGRA FIXA (14/12/2026): imagem de order bump NUNCA com fundo preto** — creme claro (`251,244,232`); se vier preto, `banner-checkout-gpt/scripts/fundo-creme-bump.py` antes de subir.
   **REGRA FIXA (14/11/2026): todo order bump sai SEMPRE com imagem do produto** (capa ou mockup que já
   existe na pasta da oferta; sem ele, gerar no GPT no visual do produto e no idioma do mercado).
   Nunca bump só de texto — sem imagem ele some na lista do checkout.
2. **Banner** desktop + mobile e **imagem do produto** (mockup 3D do entregável): `banner-checkout-gpt`. **Capa de bônus/bump e mockup do kit completo = padrão PREMIUM (regra de 13/12/2026): receita em `banner-checkout-gpt/references/CAPA-PRODUTO-UPGRADE-COMBO.md` § «CAPA DE BÔNUS / BUMP e MOCKUP DO KIT COMPLETO».**
   Leves: banner ≤ ~400 KB, foto ≤ ~250 KB (redimensionar + JPEG).
3. **PDF de entrega** (Wiven: Entregas → Arquivos, só no principal): nome = nome do produto, tudo clicável
   (botão + endereço + e-mail) — gerador em `MODELOS/PDF-DE-ENTREGA/`.
4. **Os 2 webhooks, todo produto** (principal, bump, upsell, downsell, upgrade, combo, membro):
   área de membros (`<site>/painel/api/webhooks/<gateway>`) **e** Trackeador (webhook de venda da conexão da
   oferta — endereço em `_memoria/contas-e-codigos.md`), "todos os produtos" OFF. **E no servidor** o offer
   code entra no mapeamento (`OFFERS`/`COMPLETO_OFFERS`/`MUNDPAY_NAME_SKUS`) — fora dele o comprador fica sem
   acesso com HTTP 200. Produto criado depois do webhook não entra sozinho.
   Nunca disparar venda de teste no webhook de produção do Trackeador (manda Purchase real pro Meta): usar o
   modo teste oficial ("Simular venda").
   **Webhook de medição = TODOS os eventos do gateway, sempre (regra de 09/11 e 12/11/2026):** inclui recusa, expirada, pendente/boleto, atrasada, abandono, reembolso e chargeback. Conferir com `trackeador checkout eventos <conexão>`: « faltam N » = checkout não está pronto.
   **Segredo do webhook igual nos 2 destinos e lido de onde o gateway manda.** Na Hotmart é o hottok, no HEADER
   `X-Hotmart-Hottok`. Servidor da área de membros que lê o token do corpo devolve 401 (oferta piloto, 06/11/2026).
   Prova obrigatória: um evento real com resposta 2xx nos dois destinos. No Trackeador: último aviso OK, sem
   `secret_invalido`. Sem essa prova, o checkout NÃO está pronto.
   **Link de checkout leva a sessão:** o botão sai com `utm_*` e o id da visita no campo que o gateway devolve
   (Hotmart: `sck`, até 30 caracteres, sem `_`; Wiven: `utm_medium`; Mundpay: `_tkid`). Confira no navegador.
4b. **Bump e upsell separados no tracker (regra de 19/11/2026):** conferir na matriz de `low-ticket/references/CHECKOUT-BUMP-UPSELL.md` como ESTE gateway entrega bump e upsell (mesmo pagamento com itens, ou pagamento separado com pai) e se o preset do Trackeador lê isso. Gateway com lacuna na matriz (Mercado Pago, premium internacional, Mundpay, Kirvano, Cooud): avisar a pessoa antes de subir tráfego. Prova: compra de teste com bump e upsell, e `trackeador --org <org> bumps --dashboard "<oferta>"` mostrando front, bump e upsell com valores próprios.
5. **Pedido só no clique em comprar:** a cobrança/pedido no gateway ou API é criado UMA vez, no botão de compra; escolher forma de pagamento ou marcar bump não cria nada. Detalhe em `checkout-premium`. Modelo: `modelos/checkout-base/index.html`.
5b. **Padrão do checkout próprio (regra de 26/11/2026) — vale em todo preset nosso** (premium nacional, estilo Cakto,
   Hotmart internacional e qualquer modelo novo; não se aplica ao checkout hospedado de terceiro): (1) seletor de
   país com **bandeiras + busca**, igual no celular e no PC; (2) formas de pagamento em **blocos lado a lado**, com o
   **cartão aberto embaixo** nos presets Cakto e Hotmart, sempre no **elemento seguro do gateway** (nunca input
   nosso de número/validade/CVV); (3) **forma padrão do país já marcada** ao carregar, com os campos dela abertos;
   (4) **nome, e-mail e telefone no começo**, telefone com **bandeira + DDI** acompanhando o país; (5) formas de pagamento
   e textos mudam com o país. Regras, código e **checklist de QA celular/desktop**: `checkout-premium/references/PADRAO-CG-APROVADO.md`.
6. **Sem temporizador por padrão (regra, 20/11/2026):** todo checkout novo nasce **sem contador/timer**, em qualquer gateway (Hotmart, Cakto, Wiven, Mundpay, Cooud, premium). Não inserir bloco de contagem; se o gateway/template já vier com ele, remover e provar no checkout público (desktop e celular). Só ligar se a pessoa pedir **explicitamente** para aquela oferta — e aí é regressivo e **sem memória** (10:00 → 00:00, reinicia a cada entrada/recarga), nunca prazo fixo/absoluto. Caminho por gateway: `hotmart-produto-playwright` › Layout padrão do checkout · `cakto-checkout` › Layout do checkout pela API.
6b. **Popup de saída em TODO checkout (regra de 14/11/2026):** todo gateway que tenha popup de saída
   no checkout sai com o popup **ATIVO** — Cakto, Wiven, Mundpay, Cooud, Hotmart ou qualquer outro.
   Regra: **30% de desconto sobre o produto principal**, sem order bump, urgência («oferta válida só
   agora») e textos no idioma do mercado. A arte tem que mostrar o preço riscado e o novo preço; o
   texto do popup (título/descrição/botão) vai no config do gateway, no idioma — nunca deixar o
   placeholder em português. Prova obrigatória: abrir o checkout no ar, simular a saída e printar.
   Como fazer na Cakto: `cakto-checkout` › Popup de saída pela API.
7. Suporte no checkout: e-mail e WhatsApp de `_memoria/empresa.md`; reembolso = menor prazo do gateway.
8. **Pós-cadastro Hotmart:** recuperação de carrinho: ver skill `hotmart-produto-playwright` › «Pós-cadastro: recuperação de carrinho (padrão em todo produto)» (Reply-To de suporte em `_memoria/empresa.md`). Vale para todo produto Hotmart, não só esta oferta.
8. Links de checkout nos botões da página e do popup (preço igual ao botão).
9. **Registrar no mesmo dia** em `_memoria/contas-e-codigos.md`: gateway · conta · código de cada item · perfil.

**Visual "estilo Cakto" (16/11/2026):** modelo `modelos/checkout-estilo-cakto/` (bumps sempre na prévia; tiles de pagamento) — detalhe em `checkout-premium`.

Prova (preço, banner, sem contador, webhooks): `low-gates-no-ar`.

## Saída DO CHECKOUT (roleta / oferta direta / botão voltar) — Checkout Global do Trackeador (regra de 03/12/2026)
A saída da página de vendas (roleta + `retour.html`, skill `low-pagina`) é uma coisa; a saída **dentro do checkout** é outra e se liga por CLI. Obrigatório em oferta nova no CG, junto com a da página.
- Ver: `trackeador --org <org> cg saida` (lista por produto: herdada do dashboard, da organização ou própria) · `cg saida produto <slug> ver`.
- Ligar no **dashboard da oferta** (vale para os produtos dele): `trackeador --org <org> cg saida dashboard "<DASHBOARD>" definir --modo roleta|oferta-direta|desligado --preco "BRL=19,90" --voltar-oferta sim`. Precedência: produto > dashboard > organização > desligado. Produto próprio: `cg produtos editar <slug> --roleta ...`; voltar a herdar: `cg saida produto <slug> herdar`.
- **Preço por NÍVEL de checkout** (`low-ticket/references/ESCADA-DE-PRECO.md` § 4c): Completo → oferta de Upgrade · Upgrade → saída do Básico · Básico → saída do Básico (valores por oferta em `ESCADA-DE-PRECO.md` § 4c, planos novos de 06/12/2026); plano único = a oferta de saída da própria oferta (ex.: R$ 19,90). A oferta de saída precisa existir antes (`cg ofertas <slug> criar --code saida ... --de <preço cheio>`).
- Conferir no navegador, não só no CLI: abrir o checkout público, disparar a saída (mouse sai pelo topo) e ver a roleta; «não, obrigado»/voltar leva à oferta de saída.
- **Limite conhecido:** a roleta do CHECKOUT sorteia fatias de % do próprio Trackeador (viu −34% a −83%); a regra da casa para a PÁGINA é mín. −65% e sempre parar no preço de saída. Pedir ao Trackeador que aceite a mesma regra (fatias ≥ 65 %, parada fixa) é pendência registrada.
- Oferta Oferta Exemplo D (03/12/2026): dashboard `Oferta Exemplo D` com roleta, `BRL 19,90`, voltar → oferta final.

## Gate: espelhar o funil da Hotmart no checkout do Trackeador (06/12/2026)
- Ao levar uma oferta pro Checkout Global, **comparar item a item com o funil da plataforma de origem** (order bumps, upsell, downsell, saída/roleta) e criar o que faltar: oferta que vende na Hotmart com upsell tem que ter upsell no Trackeador (caso <Oferta Exemplo> FR: 3 produtos ligados em produção sem upsell).
- Nada nasce ligado: `cg biblioteca criar --dashboard <d> --tipo upsell|downsell --titulo … --preco …` e depois `cg funil <produto> ligar --upsell <id> [--downsell <id>]`. Usar o **id** (nome repetido na biblioteca dá ambiguidade). Conferir com `cg funil <produto> ver`.
- Org certa: `trackeador --org <ORGANIZAÇÃO> …` (a ativa pode ser outra).
- Entrega: o item precisa cair num SKU do receptor da oferta (ex.: FR reconhece «App … accès à vie» → `app`). Sem isso o cliente paga e não recebe.
- Limite: o Trackeador não tem assinatura com teste grátis; downsell recorrente da Hotmart (2 dias grátis → mensal) não tem equivalente — registrar a diferença na `STATUS.md`.

## Imagens do produto no idioma dele (regra de 11/12/2026)
Todo produto novo no checkout do Trackeador leva **banner desktop 1600×900, banner celular 1080×1350, capa 600×600 e imagem de cada bump/upsell no idioma do produto**. Nunca reaproveitar arte de outro idioma, nem quando o produto vem de `cg produtos clonar` (o clone copia as imagens da origem: trocar as 4 peças antes de ligar). Regra completa em `low-ticket` › «Produto no nosso checkout = imagens NO IDIOMA do produto».
