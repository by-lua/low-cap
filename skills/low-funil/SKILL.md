---
name: low-funil
description: Regras do funil (usadas na E2, quando o FUNIL.md é desenhado junto da ficha) e Etapa E7 do sistema LOW-TICKET — produz as peças do funil (bônus, order bump, upsell, downsell, upgrade Essencial→Completo, combo, ofertas de membro, ferramenta/microSaaS) a partir da ficha da oferta. Use para "monta o funil", "order bump", "upsell", "combo", "upgrade".
---

<!-- gate-anti-vazamento -->
> **🔒 GATE ANTI-VAZAMENTO (obrigatório, vale antes de qualquer passo desta skill).** Esta skill é **modelo** reutilizável e compartilhável: nada de oferta real entra nela nem sai dela para um pacote público. Isso inclui **imagem** (capa, mockup, story, print de página ou de checkout, foto de produto, depoimento, rosto de pessoa real, print de anúncio ou de vídeo de terceiros), **nome** (oferta, produto, marca, expert, mentor, concorrente, cliente), **preço, copy, domínio, conta e ID**. Em exemplo, use `Oferta Exemplo`, `nicho`, `Mentor`.
> **Onde esta skill pedir uma imagem de REFERÊNCIA:** use só (1) a que a **pessoa anexar nesta sessão** (fica na pasta da oferta dela, nunca em `skills/`), (2) uma **imagem gerada nova**, sem marca, sem nome e sem rosto real, ou (3) a **descrição escrita** em `low-ticket/references/REFERENCIAS-VISUAIS.md`: descreva à pessoa o que ela precisa trazer e **pergunte**, em vez de inventar ou de buscar em outra oferta. Se um passo citar um arquivo de imagem que não existe aqui, ele pertence a uma oferta real e foi retirado de propósito.
> Regra completa e checklist de saída: `low-ticket/references/GATE-ANTI-VAZAMENTO.md`.

# low-funil — regras do funil (E2) e produção das peças (E7)

> **Vocabulário obrigatório (regra de 10/12/2026):** bump ≠ upsell ≠ downsell ≠ upgrade/oferta de saída; App é bump + oferta de membro, nunca upsell/downsell; a peça mora na plataforma onde a pessoa paga (e a área de membros segue o mercado). Ler `low-ticket/references/GLOSSARIO-FUNIL-E-PLATAFORMAS.md` antes de criar ou ligar qualquer peça.


**O desenho do funil NÃO é aqui:** o `FUNIL.md` nasce na E2 (`low-ficha-oferta`), antes da página, usando as regras abaixo.
**Entrada (E7):** `FUNIL.md` aprovado · entregável principal pronto.
**Saída (E7):** entregável de cada peça + card no `/painel` + peça pronta pro checkout.
**Checklist do produto inteiro (fonte única, com prova por passo):** `low-ticket/references/CHECKLIST-PRODUTO-NOVO.md` — peça nova (bump/upsell/downsell/final/app) refaz os passos 2, 4, 5, 6 e 9 dele.

> **🔒 PRODUTO NOVO, CLONADO OU DE TESTE DE PREÇO (`cg produtos clonar`, `t790`, `-teste`, página `/offre`…) NASCE FORA DOS FILTROS DOS WEBHOOKS (regra de 12/12/2026). Os webhooks de SAÍDA do Trackeador (entrega/painel e medição) filtram por produto (`product_ids` = `checkout.id` de `cg links <slug> --json`); clone não entra sozinho, vende e NÃO libera acesso (caso FR `/offre`, produtos `cal-mag-fr-t790-*`: vendia sem entregar e sem upsell). No MESMO ato de criar/clonar: (1) `trackeador webhooks editar <id> --produtos <ids antigos + novos>` em TODOS os webhooks de entrega e de medição da oferta; (2) `cg funil <slug> ligar --upsell … --downsell …` igual ao produto de origem; (3) conferir `cg produtos status <slug> --entrega webhook` = «Compra aprovada… sim» + linha «Webhooks:»; (4) rodar `_skills/low-checkout/scripts/gate-pt-hotmart.py` (G8 = entrega, G6 = funil; `--sem-hotmart` para oferta só no Trackeador, ex. FR). Produto sem esses 4 itens não pode receber tráfego nem link de página.**

> **FUNIL DA HOTMART SE MONTA POR SCRIPT, NÃO À MÃO (12/12/2026).** Cada oferta de entrada tem o seu funil (Início → Upsell → Downsell → Obrigado, aceitar e recusar do downsell vão ao Obrigado). Receita: criar as ofertas de upsell/downsell no produto (`criar-precos.py`), gerar as páginas com o widget oficial (`<div id="hotmart-sales-funnel">` + `checkout.hotmart.com/lib/hotmart-checkout-elements.js`, link de checkout só como reserva), publicar, e rodar `_skills/low-checkout/scripts/hotmart-funil-upsell.py` (API da própria tela via `agent-browser eval`; idempotente; `--pular-bump <produto>` não cria funil para quem já levou o produto do upsell no bump). O `eval` do CDP morre em ~30 s: rodar em blocos de 3 ofertas (`--so a,b,c`). Funil nasce INATIVO; ligar só com o OK da pessoa, depois do gate G9 (`gate-pt-hotmart.py --funis-hotmart "<prefixo>" --combos-json <json>`, `--exigir-funil-ativo` no dia do tráfego).

> **SIGLA DO CHECKOUT NO FIM DO NOME DE TODO UPSELL E DOWNSELL (regra de 12/12/2026).** Nome de upsell/downsell termina em ` - <SIGLA>` do checkout onde ele vive: **Hotmart = `HOT`**, **Cakto = `CKT`**, **Trackeador = `TRACK`** (demais: 3 letras do gateway, registrar aqui). Ex.: `Upsell App 5,90 - HOT`, `Downsell App 3,90 - HOT`, `App Oferta Exemplo E — última chance - TRACK`. Vale para: item da Biblioteca do Trackeador, oferta/etapa/funil na Hotmart (etapa do funil, nome da oferta), oferta na Cakto, arquivo de página (`oferta-app-hot/`) e linha de tabela de funil. Serve para nunca confundir o mesmo upsell em dois checkouts (Portugal tem Trackeador + Hotmart). Peça nova nasce com a sigla; peça antiga ganha a sigla quando for mexida.

> **Funil de Portugal (regra de 12/12/2026):** (1) toda oferta alcançável pelo comprador (front, upgrade, `saida-upgrade`, `sortie`) tem link e combo Hotmart por combinação de bumps, com o preço de bump DO PRODUTO; a oferta oculta `saida-auto` não aceita combos, então a saída/voltar usa a `sortie` visível; (2) o funil nasce com upsell + downsell LIGADOS (`cg funil <slug> ligar --upsell <id> --downsell <id>`), no mínimo o do App (upsell 5,90 + downsell 3,90 na escada da casa) e, se a oferta espelho tiver mais, equivalente decidido pela pessoa; «sem upsell ativo» é pendência, não detalhe; (3) prova: `_skills/low-checkout/scripts/gate-pt-hotmart.py` em 0.

> **🔒 UPSELL/DOWNSELL = UM FUNIL POR GATEWAY, CADA UM COM A SUA PÁGINA E O SEU CÓDIGO (regra de 12/12/2026).** Checkout híbrido (ex.: Portugal = Trackeador + Hotmart MB WAY/Multibanco) tem DOIS caminhos de compra e cada um precisa do seu funil completo: (1) quem paga no **Trackeador** (cartão, débito, Google Pay, Apple Pay, PayPal) segue o funil do Trackeador (`cg funil <slug> ligar --upsell <id> --downsell <id>`, itens da Biblioteca, códigos/ofertas do Trackeador); (2) quem é mandado para a **Hotmart** segue o funil da Hotmart: PÁGINA de upsell/downsell própria no site (modelo `site/offre-app/` da FR: `court.html`, `court-derniere.html`, `journal*.html`, `guide-nicho*.html`…), com o CÓDIGO da oferta da Hotmart dentro, oferta de upsell e de downsell criadas na Hotmart, Funil de Vendas da Hotmart (entrada → upsell → downsell → Obrigado `/painel`) ATIVO, e os códigos novos no `offers.mjs`/webhook do painel. Uma oferta nunca depende do funil do outro gateway. Cada upsell que existe num lado tem o equivalente no outro, com o mesmo conteúdo e o preço da escada. Ao construir a oferta, a ficha lista os upsells/downsells e, para CADA gateway em uso, o par «página + código + passo do funil»; sem isso o funil não está pronto. A oferta espelho (ex.: FR com 3 upsells + downsell) define a quantidade: cobrir todos ou registrar a decisão da pessoa.
>
> **🔒 Pasta da página = checkout (regra de 13/12/2026):** o caminho público das páginas leva o sufixo do gateway — `offer-app-track/` (Trackeador), `offer-app-hot/` (Hotmart; só se a oferta tem Hotmart), `-ckt` (Cakto). Sem sufixo = erro; o link interno, as imagens, o `--pagina` da Biblioteca e o script de deploy usam o caminho completo. O modelo das páginas é sempre o `site/offre-app/` da FR (journal, journal-derniere, guide-nicho*, nicho, retour). Receita e o código que a página do Trackeador leva: `references/PAGINAS-UPSELL-DOWNSELL-POR-CHECKOUT.md`. Páginas modelo prontas (FR e EN, sem dados da marca): `(referência não incluída no pacote público)/` e `(referência não incluída no pacote público)/`.

## Regras
- **Escada pós-compra = regra Escada (regra de 22/11/2026):** U1 **abaixo do front** → U2 (só quem comprou o
  U1) → oferta final; downsell **só** para quem recusa o U1 (quem recusa o U2 vai direto à oferta final);
  teto **2 upsells + 1 downsell + 1 oferta final**; app/assinatura fica **fora do grafo**. Detalhe:
  `low-ticket/references/PECAS-DO-FUNIL.md` §0.
- **Montar upsell/downsell/oferta final: seguir o playbook** `_skills/low-upsell-app/references/PLAYBOOK-FUNIL-ESCADA.md` (escolha do produto, preço relativo, 4 modelos de página em `low-upsell-app/modelos/modelo-funil-escada/`, oferta de membro, gateway, medição).
- **Próxima dor:** cada peça resolve a dor que o principal NÃO resolve. Sem sobreposição entre peças.
- **Bônus nunca vira produto no checkout** (bônus mora dentro do principal/plano).
- **Bônus mata objeção, não é brinde solto:** antes de fechar a lista de bônus no `FUNIL.md`, lista as objeções
  que travam a compra desse avatar (preço alto pro que entrega? vai dar trabalho aplicar? serve pro meu caso
  específico? e se eu não conseguir usar?) e liga cada bônus a UMA objeção que ele mata. Bônus sem objeção
  clara atrás = corta ou funde com outro antes de aprovar o funil. Isso já sai pronto pra E3 (badge/card usam
  o nome oficial e a contagem real direto do `FUNIL.md` — ver `low-pagina` § sincronia de bônus).
- **Funil no gateway: ativar em TODAS as ofertas de entrada** — básico, completo, upgrade, saída e qualquer
  checkout comprável; **cada oferta tem o seu funil** e esquecer uma = comprador pula o pós-compra. Depois de
  ativar, listar os funis: um por oferta de entrada, todos Ativos (regra de 23/11/2026). **Oferta de membro abaixo
  do preço base:** o gateway pode recusar editar a existente — criar oferta nova (novo código), trocar site/área
  e só depois desativar a antiga. Como fazer: `hotmart-produto-playwright`.
- **Preços:** degraus, piso e oferta de membro em **`low-ticket/references/ESCADA-DE-PRECO.md`** (fonte única);
  tabela BR em `low-ticket/references/PECAS-DO-FUNIL.md` §4 e `_memoria/empresa.md`. Nada de preço inventado.
- **Toda peça que entra na área de membros nasce com oferta de membro** (regra de 10/11/2026): bump, upgrade, upsell,
  downsell, oferta final, combo, app. Preço pela `ESCADA-DE-PRECO.md` §5 (sempre a mais barata do item). Card
  bloqueado + modal + checkout de membro próprio.
- **Upgrade Essencial → Completo:** produto próprio, obrigatório como 1º order bump, desmarcado, nos checkouts do Básico e da Saída que entrega o Básico. Exiba o bump apenas quando o comprador ainda precisa liberar os bônus do Completo. O checkout do Completo e qualquer checkout que já entregue esses bônus ficam sem esse bump. Vale em qualquer gateway. Em checkout próprio, use o SKU `ob-upgrade` com `soloPlanes: ['basico','saida']` (inclua planos equivalentes aplicáveis), filtre no servidor e na tela e conceda somente os bônus adicionais do Completo. Preço conforme `ESCADA-DE-PRECO.md` §4b. Ofertas de membro e upsell no topo da área: `area-membros-netflix` › REGRA FIXA 10/11/2026. **Capa de upgrade/combo
  é regerada no GPT** com o título integrado (nunca colar texto em mockup pronto) — `banner-checkout-gpt`
- **Todo order bump tem PREÇO ÂNCORA + DESCRIÇÃO (regra de 12/11/2026), em qualquer gateway.** Bump sem os dois = checkout incompleto.
  - **Âncora (preço "de", riscado):** bump até 3,90 → **de 9,90**; bump 4,90–5,90 → **de 12,90**; bump acima de 5,90 → ~2× o preço, terminando em ,90. Mesma moeda do checkout. Se o gateway não tiver campo de preço "de", a âncora vai escrita no título ou no início da descrição (« De 12,90 € par 5,90 € », no idioma do checkout).
  - **Descrição:** 1–2 frases no idioma do checkout dizendo O QUE A PESSOA RECEBE (conteúdo concreto, não só o nome). **Bump do app/microSaaS:** a descrição traz o que a página de upsell promete — o que o app faz e o que ele personaliza para a pessoa (ex.: avisos com o nome/data dela, lembretes no celular, o que muda no dia a dia). Copiar a promessa da página de upsell da oferta, não inventar.
  `references/CAPA-PRODUTO-UPGRADE-COMBO.md`.
- Ferramenta/microSaaS como peça: `PECAS-DO-FUNIL.md` §3.
- **Antes de escolher upsell/bump/downsell:** rodar a pesquisa de mercado comprador (prova de compra) e só então o teste das 3 perguntas: `low-ticket/references/PESQUISA-MERCADO-COMPRADOR.md`.
- **Upsell = web app de assinatura (PWA, push+e-mail, trial, 1 clique):** skill `low-upsell-app` (caso da oferta piloto).
- Entregável de cada peça segue a `low-entregavel` (imagem A4, página separada pra imprimir).

## Passos
1. Conferir o `FUNIL.md` aprovado na E2 (mudou algo? pessoa aprova de novo). Upsell/downsell/final: executar o `PLAYBOOK-FUNIL-ESCADA.md`.
2. Entregável de cada peça (`low-entregavel`), card no `/painel` (`area-membros-netflix`).
3. Cadastro no gateway e webhooks → `low-checkout`.

Detalhe completo: `low-ticket/references/PECAS-DO-FUNIL.md` e skill `mvt-funil` (mecânica de funil, ativa).
