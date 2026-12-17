# CHECKLIST — PRODUTO NOVO PONTA A PONTA (fonte única)

**Criado:** 23/11/2026, por ordem. **Vale para qualquer agente** (Claude, Codex, DeepSeek, pane, worker)
que (a) comece um produto novo **ou** (b) complete um produto que já existe e está faltando peça.
**Objetivo:** acertar de primeira. Um passo só está feito com a **PROVA** dele; sem prova, o passo não existe.
**Regra de dado:** aqui só há lógica, passo e ponteiro. Marca, domínio, e-mail, ID de produto/oferta/checkout,
conta, pixel e **preço real** moram em `_memoria/` e na pasta da oferta — nunca neste arquivo.
**Convenção:** `F` = fato com fonte · `I` = inferência · `{{...}}` = placeholder.

**Peças que este checklist cobre:** produto principal · order bump · upgrade de tier · upsell · downsell ·
oferta final · app/assinatura (microSaaS) · bônus (não é produto no checkout, mas entra na área).

**Filhas donas do detalhe (não copiar daqui):** `low-referencia` · `low-modelador` · `low-validar` ·
`low-ficha-oferta` · `low-pagina` · `low-entregavel` · `imagens-pagina-low` · `area-membros-netflix` ·
`low-funil` · `low-upsell-app` · `low-checkout` + skill do gateway · `low-gates-no-ar` · `low-ticket-salvar`.

---

> **Portugal (e casos iguais):** produto novo nasce híbrido, cada preço no nosso checkout **e** na Hotmart, com webhooks e área para os dois. Ver `low-checkout` › «Caso: checkout próprio + Hotmart ao mesmo tempo».

## 0 · Como usar

- **Produto novo:** rode os 9 passos na ordem. Cada ✅ é a prova do passo anterior.
- **Produto que já existe e falta peça:** rode o mesmo checklist só nos passos da peça que falta, e use-o como
  **lista do que falta** na auditoria (`auditar-entregaveis-oferta`). Item novo (bump, upsell, assinatura,
  oferta final) **sempre** refaz os passos 2 (preço), 4 (gateway + membro), 5 (servidor), 6 (área) e 9 (registro).
- **Quem delega** cita este arquivo no prompt do worker, junto com a ordem de abrir a skill `low-ticket`.
  Worker trabalha em **branch própria desde o primeiro commit** (regra, 23/11/2026).

---

## 1 · Escolher a peça (o que ela vende)

- **Pesquisa de mercado comprador ANTES de escolher** (prova de compra > busca):
  `low-ticket/references/PESQUISA-MERCADO-COMPRADOR.md` (nossos compradores, Etsy, Play/App Store, Biblioteca
  de Anúncios 30+ dias, Amazon do país).
- **Papel de cada nó e teste das 3 perguntas:** `low-upsell-app/references/PLAYBOOK-FUNIL-ESCADA.md` §1–2
  (U1 = acelerador do front · U2 = passo seguinte, sem sobreposição · downsell = versão menor do U1 ·
  oferta final = peça pequena de escopo novo · app = fora do grafo).
- **Preferir webapp a PDF simples** quando a peça é consultada/atualizada toda semana (`PLAYBOOK` §2.3):
  webapp (PWA) entrega mais valor, vende melhor e pode virar assinatura. PDF só quando PDF resolve — e aí é
  PDF em imagem (passo 3).
- **Produto que a pessoa já tem pronto = CLONAR/reproduzir o dela, nunca trocar por outro sem perguntar.**
  Pedir o arquivo/material literal e usar como fonte; divergência de produto só com OK explícito dela.
  (Erro real: um agente trocou o produto clone por outro « parecido » e a entrega não era a vendida.)
- **PROVA:** relatório da pesquisa salvo em `pesquisa/` da oferta + decisão de cada nó escrita (com fonte)
  no `FUNIL.md` (ou `CASO-FUNIL-ESCADA.md`) e aprovada pela pessoa.

## 2 · Preço pela escada (fonte única)

- **`low-ticket/references/ESCADA-DE-PRECO.md`** — não existe outro lugar que defina degrau, piso ou membro.
  - Moeda forte: piso **2,90**; degraus `2,90 → 3,90 → 4,90 → 5,90 → 7,90 → 9,90 → 12,90`.
  - BR: tabela BR fixa (`CONSTRUCAO.md` › PREÇO PADRÃO BR), piso de membro **R$ 9,90**.
  - Moeda local (ARS/MXN/COP…): degrau local **derivado do que o gateway cobra de verdade**, nunca de câmbio.
- **Oferta de membro = 1 degrau abaixo do MENOR preço do item no funil (bump incluso), nunca abaixo do piso.**
  **Nunca empata** com o preço do funil (regra d) e **nunca sobe** se a oferta de membro já existe — se a conta
  der número maior que o membro atual, **mantém** o atual. Se o menor preço já é o piso, **não se cria** oferta
  de membro mais barata (a peça fica sem; nunca empatando).
- Cada peça no seu degrau: bump ~40–60 % do front · U1 abaixo do front · downsell 1 degrau abaixo do U1 ·
  U2 acima do U1 · oferta final no piso · app/assinatura fora do grafo.
- **PROVA:** tabela de preço da oferta preenchida com o **cálculo explícito** (`menor preço no funil → degrau
  abaixo → membro`, respeitando piso e « nunca sobe ») e conferida contra `ESCADA-DE-PRECO.md` §6.
  Piso errado (ex.: peça internacional a 3,90) reprova o passo.

## 3 · Entregável (todo em imagem)

- **`low-entregavel`** — ordem obrigatória: **TEXTO primeiro** (`produto/texto/`, com `ESPECIALISTA.md` →
  `FONTES.md` → texto → `REVISAO-TECNICA.md` por outro pane) e **depois TODA página vira imagem A4** no GPT,
  com a referência visual da página original.
- **Nunca HTML, SVG, Pillow, código ou PDF cru de texto.** Item de fazer/imprimir = **página própria**, depois
  da explicação. Fundo de tela = imagem de celular 1080×1920, nunca PDF.
- App/webapp: `low-upsell-app` (PWA, mesmo login da área, push + e-mail, 1 SKU próprio).
- **PROVA:** `produto/MANIFESTO-ENTREGAVEIS.md` + `produto/texto/` revisado + imagens em `produto/ENTREGA/` +
  contact sheet conferido (legível impressa, acento certo, nada cortado). Entrega em HTML de texto reprova.

## 4 · Gateway — produto + funil + **oferta de membro no mesmo ato**

**O que criar, tudo na MESMA sessão de cadastro** (skill do gateway + `low-checkout`):

1. **Produto** da peça (pagamento único; app = assinatura separada).
2. **Oferta(s) de funil** da peça (a que a página/checkout usa: preço do nó, planos, bump, upsell, downsell).
3. **Oferta de membro SEPARADA** — **nunca reaproveitar a oferta do funil como « membro »**. Produto/oferta
   próprios, nome `<item> - Área de Membros`, redirect `<site>/painel`, preço do passo 2.
4. **Formas de pagamento** do país (só o que cai na hora; sem boleto/voucher/parcelado/recorrência agendada).
5. **Página de obrigado** → `<site>/painel` (área externa nossa, nunca a do gateway).
6. **Produto nos 2 webhooks:** **entrega** (`<site>/painel/api/webhooks/<gateway>`) e **medição**
   (Trackeador, todos os eventos). Produto criado depois do webhook **não entra sozinho**.
7. **Link público de CADA oferta testado** — inclusive o de membro. Hotmart: `?checkoutMode=10&off=<código>`
   (sem `checkoutMode=10` cai o checkout padrão, sem banner/bump). Sem contador por padrão.
8. **Hotmart: funil ATIVO em TODAS as ofertas de entrada** (básico/essencial, completo, upgrade, saída e qualquer
   outro checkout que o cliente possa comprar) — cada oferta tem o **seu** funil; esquecer uma = quem compra por
   ela **pula** o pós-compra (caso real 23/11: funil do Completo Inativo). Mesma regra para a recuperação de
   vendas/carrinho abandonado. Depois de ativar, **listar todos os funis** e conferir um por oferta de entrada,
   todos « Ativo » (regra de 23/11/2026). Como fazer: `hotmart-produto-playwright`.
9. **Preço de oferta existente abaixo do preço base** — a Hotmart recusa editar (« Valor não pode ser menor que … »).
   Criar oferta **NOVA** (novo código), atualizar site/área para o código novo e só **depois** desativar a antiga
   (regra de 23/11/2026). Vale para oferta de membro mais barata que o preço base.

**Registrar no arquivo da oferta** (ex.: `OFERTAS/<slug>/OFERTAS-GATEWAY.md`), tabela:

| peça | produto | oferta funil | oferta membro | checkout (URL pública) | preço (funil / membro) |
|---|---|---|---|---|---|
| {{peça}} | {{id/nome}} | {{id/código}} | {{id/código}} | {{URL}} | {{preço}} / {{preço}} |

- **Mexeu em funil existente? Backup/print ANTES** (grafo do funil, ofertas, bumps, webhooks) e guardar com data.
- **PROVA:** tabela preenchida com os IDs reais (só na pasta da oferta) + print de cada oferta criada + cada
  link aberto no ar mostrando nome e preço certos + **lista de funis com um por oferta de entrada, todos
  « Ativo »**. Peça nova sem a linha « oferta membro » preenchida reprova.

> **🔒 PRODUTO NOVO, CLONADO OU DE TESTE DE PREÇO (`cg produtos clonar`, `t790`, `-teste`, página `/offre`…) NASCE FORA DOS FILTROS DOS WEBHOOKS (regra de 12/12/2026). Os webhooks de SAÍDA do Trackeador (entrega/painel e medição) filtram por produto (`product_ids` = `checkout.id` de `cg links <slug> --json`); clone não entra sozinho, vende e NÃO libera acesso (caso FR `/offre`, produtos `cal-mag-fr-t790-*`: vendia sem entregar e sem upsell). No MESMO ato de criar/clonar: (1) `trackeador webhooks editar <id> --produtos <ids antigos + novos>` em TODOS os webhooks de entrega e de medição da oferta; (2) `cg funil <slug> ligar --upsell … --downsell …` igual ao produto de origem; (3) conferir `cg produtos status <slug> --entrega webhook` = «Compra aprovada… sim» + linha «Webhooks:»; (4) rodar `_skills/low-checkout/scripts/gate-pt-hotmart.py` (G8 = entrega, G6 = funil; `--sem-hotmart` para oferta só no Trackeador, ex. FR). Produto sem esses 4 itens não pode receber tráfego nem link de página.**

> **SIGLA DO CHECKOUT NO FIM DO NOME DE TODO UPSELL E DOWNSELL (regra de 12/12/2026).** Nome de upsell/downsell termina em ` - <SIGLA>` do checkout onde ele vive: **Hotmart = `HOT`**, **Cakto = `CKT`**, **Trackeador = `TRACK`** (demais: 3 letras do gateway, registrar aqui). Ex.: `Upsell App 5,90 - HOT`, `Downsell App 3,90 - HOT`, `App Oferta Exemplo E — última chance - TRACK`. Vale para: item da Biblioteca do Trackeador, oferta/etapa/funil na Hotmart (etapa do funil, nome da oferta), oferta na Cakto, arquivo de página (`oferta-app-hot/`) e linha de tabela de funil. Serve para nunca confundir o mesmo upsell em dois checkouts (Portugal tem Trackeador + Hotmart). Peça nova nasce com a sigla; peça antiga ganha a sigla quando for mexida.

> **Portugal / híbrido Hotmart (12/12/2026):** ao fechar este passo 4, rodar `_skills/low-checkout/scripts/gate-pt-hotmart.py` (combos sem FALTA, escada de saída em oferta visível `sortie`, valor Hotmart = oferta + bumps do Trackeador, códigos no `offers.mjs`, funil). Saída ≠ 0 = passo 4 não está feito. Preço mudou depois? Roda de novo.

## 5 · Servidor/site — o que faz a peça existir por trás

- **SKU novo nas configs** do servidor/`painel` (mapa de ofertas, `OFFERS`/`COMPLETO_OFFERS`/equivalentes).
- **Código de checkout e de oferta nas variáveis do servidor de PRODUÇÃO** — inclusive o de **assinatura**.
  Env ausente = card « pagamento em breve » no ar (erro real 23/11). Sem segredo/ID em HTML, skill ou chat.
- **Pasta/rota nova no Dockerfile/build** (`COPY`/`ADD`) — pasta nova fora do Dockerfile = **404** no ar
  (erro real 23/11). Deploy verde ≠ página no ar.
- **Rota de download testada por SKU novo**, sem 500 (erro real: `module-pdf` deu 500 em SKU novo). Com o SKU =
  200 + arquivo real · sem o SKU = 403 · inexistente = 404.
- **PROVA:** trecho do Dockerfile com a pasta nova + deploy concluído + cada URL nova aberta no domínio
  público (200) + download 200/403/404 por SKU, colados no `STATUS.md`.

## 6 · Área de membros — card, preço e link ligados

- **`area-membros-netflix`** — todo produto/bump/upsell/assinatura que entra na área **nasce com oferta de
  membro** (regra 10/11/2026).
- Card **bloqueado** para quem não tem o SKU: capa/prévia, **preço de membro** (passo 2) e **modal de compra
  com o link da oferta de membro já publicado** no passo 4. Siga «Checkout desde o início» da skill `area-membros-netflix`. Quem tem o SKU vê aberto.
- **Rastreamento** no botão (`data-tk-value`/`data-tk-currency` = preço de membro).
- Item possuído nunca aparece à venda; sem env de membro → modal honesto « em breve ».
- **PROVA:** print da conta de teste **que comprou** (card aberto) e da conta **que não comprou** (card
  bloqueado com o preço certo) + clique no link abrindo o checkout de membro com nome/preço iguais aos do card.

## 7 · Funil pós-compra (one-click)

- Grafo no gateway ligado ao produto principal e a cada entrada: `U1 → aceitou → U2 · U1 → recusou → downsell ·
  U2/downsell → oferta final · final → obrigado/área` (`PLAYBOOK` §7). Só ligar **depois** do deploy das páginas.
- **1 clique só em cartão** (carteira/PayPal podem não entrar). **« Non merci » / recusa honesta sempre visível**
  e a página abre sem JS (a recusa é link).
- **PROVA:** aceite testado com cartão abrindo o próximo nó + recusa navegando sem JS (print) + cada página do
  funil no ar (a página só manda pra URL do gateway, `noindex`).

## 8 · Publicar (só com OK da pessoa) e provar no ar

- **Publicar/deploy só com autorização explícita da pessoa.** Antes: **branch própria desde o primeiro commit**;
  worker que parou no meio deixa o trabalho **na branch dele**, nunca solto na principal (erro real: ajudante
  parou e deixou trabalho solto na principal).
- Depois do deploy, **abrir NO AR cada URL nova**: página, **cada checkout (inclusive o de membro)**, cada card
  da área e cada download (passos 4–6). Nada de « configurei » sem abrir.
- **PROVA:** lista de URLs com status 200/prints + `git log` da branch + deploy concluído. Sem isso, não é « no ar ».

## 9 · Registrar

- `STATUS.md` da oferta: peça, preço (funil/membro), IDs e links **na pasta da oferta**, webhooks, data e
  estado (« a validar — no ar desde AAAA-MM-DD » quando o funil é novo).
- `_memoria/contas-e-codigos.md`: gateway · conta · código de cada item · perfil (fatos, não em skill).
- Fecho de sessão: `low-ticket-salvar`.
- **PROVA:** linha no `STATUS.md` + registro em `_memoria/` conferidos.

---

## Erros reais que este checklist tem que impedir (23/11/2026)

| Erro real | Passo que impede |
|---|---|
| Entregável saiu em HTML de texto | 3 (texto → toda página imagem; nunca HTML) |
| Produto clone trocado por outro | 1 (produto da pessoa = clonar; divergência só com OK) |
| Piso de preço errado (peça internacional a 3,90) | 2 (piso 2,90 pela escada) |
| Oferta de membro igual ao preço do bump | 2 (nunca empata; 1 degrau abaixo do menor) |
| Oferta do funil usada como « membro » | 4.3 (oferta de membro separada) |
| Dockerfile sem a pasta nova → 404 | 5 (pasta/rota no Dockerfile + URL no ar) |
| Download 500 para SKU novo | 5 (rota por SKU: 200/403/404) |
| Env do checkout da assinatura faltando em produção → « pagamento em breve » | 5 (envs no servidor + CTA clicado no ar) |
| Ajudante parou e deixou trabalho solto na principal | 8 (branch própria desde o primeiro commit) |
| Oferta de membro esquecida num item novo | 4 (tabela com coluna membro) · 6 (card + link provados) |
| Funil ativo só numa oferta de entrada — comprador da outra pula o pós-compra | 4.8 (funil em todas, todos « Ativo ») |
| Oferta de membro abaixo do preço base recusada na edição | 4.9 (criar oferta nova e trocar o código) |

## Contradição a não repetir

Regra antiga que diga « membro com X % de desconto » (30 %/50 %) **está revogada para moeda forte**: vale a
**escada** (`ESCADA-DE-PRECO.md` §5). Se encontrar esse texto numa skill, corrija para apontar pra escada —
o percentual só sobrevive onde a tabela BR fixa ainda manda (BR).
