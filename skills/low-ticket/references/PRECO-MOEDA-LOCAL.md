# Preço em página internacional: valor na moeda da oferta + aviso de conversão

> **Degrau, piso e oferta de membro: `ESCADA-DE-PRECO.md` (fonte única).** Este arquivo trata só de **como o
> preço aparece na página** (moeda da oferta + aviso cinza). Piso internacional (2,90), degraus ,90, equivalência
> BR→internacional e a regra da oferta de membro (1 degrau abaixo do menor preço) ficam lá — não repetir número aqui.


## 🔒 LÓGICA POR CASO: o que a página, o checkout e o link têm de ser (regra de 08/12/2026)
**Regra de ouro (regra de 08/12/2026): todo país LATAM aparece na MOEDA LOCAL, em todo lugar da página (faixa, cartões, riscados, botões de Upgrade/Saída/roleta, modais).** US$ só onde o país usa US$ (caso C). Nunca «aproximado» e nunca US$ solto em país de moeda local. **Erro que não se repete:** supor que o Trackeador «não cota» uma moeda porque o CLI não a lista. `cg ofertas … listar --todas-moedas` **não lista** CRC, DOP, GTQ, HNL, NIO (só aparecem se editadas), mas o checkout os cobra em moeda local; **a verdade é o checkout público** (`https://pay…/<produto>/<oferta>?pais=XX`, campo `price`/`currency`). Antes de dizer que um país fica em US$, abrir o checkout dele.

**Primeiro classifique o país** (um país = um caso). O caso decide TUDO de uma vez: valor na página, riscado, modais, roleta, link, aviso e teste. Nunca montar «um pedaço» (só o preço, só o link) sem o resto do caso.

| Caso | O que é | Valor na página | Checkout e link | Aviso «aproximado»/US$ |
|---|---|---|---|---|
| **A · Valor TRAVADO** | país com preço da casa fixado no checkout (`--fixar`, ex.: Argentina, tabela em `ESCADA-DE-PRECO.md` §4d) | só o valor local travado, em tudo | checkout do Trackeador; **todo link leva `?pais=XX`** | **nenhum**: sem aviso, sem US$ |
| **B · Cotado pelo checkout** | **TODA a LATAM** que o Trackeador cobra em moeda local: MXN, COP, CLP, PEN, UYU, BOB, PYG, **CRC, DOP, GTQ, HNL, NIO** (+ EUR na zona euro). Tabela `HM` | só o valor local da `HM` (exato: o checkout cobra isso), em tudo | checkout do Trackeador; **todo link leva `?pais=XX`** | **nenhum** |
| **C · País que já usa US$** | Panamá, Equador, El Salvador, Porto Rico, EUA | **US$** (é a moeda deles; o checkout cobra US$) | link sem `?pais` | **sem** aviso «se convierte» (esconde) |
| **D · Checkout DIFERENTE** | o país usa outro gateway/produto/oferta (Hotmart, Mercado Pago próprio, link de oferta própria do país…) | o valor **que ESSE checkout cobra**, lido dele (nunca a tabela do Trackeador nem conversão) | o **link próprio daquele checkout**, sem `?pais` do Trackeador; o link vem do cadastro da oferta daquele país | aviso só se o valor da página for aproximado; valor lido do checkout = sem aviso |

**Regras que valem em A, B e D (valor local exato):**
1. **Nada em dólar sobra** em toda a página: faixa, cartões, riscado dos bônus, total riscado, botões e preços de TODOS os modais (Upgrade, Saída, roleta). Sem «US$» solto e sem «Valor aproximado…». O texto «* El precio se convierte…» some.
2. **Riscado que não existe na tabela** (bônus «valor de», total) = derivado pela razão do Completo, final 900 (ARS), 990 (milhares) ou ,90; avisar a pessoa de que é âncora derivada.
3. **Roleta/popup de saída:** o selo diz um percentual (ex.: -67%) e a conta fecha: riscado = preço local da saída ÷ (1 − selo). Nunca o «valor de» em US$ convertido (caso AR: 16.900 → 6.900 = -59% com selo -67%).
4. **Modal de Upgrade, «Todo esto por solo X más»:** X = **diferença real** local (preço do Upgrade − preço do Básico), nunca o «US$ 2» convertido (AR: 5.000, não 1.900).
5. **Link do checkout fixo no país** (A e B): `?pais=XX` em todo `a[href*="pay."]` (botões, modais, roleta, saída, `retour.html`), reaplicado no `pointerdown`/`click` (o loader do Trackeador reescreve o href) e guardado em `sessionStorage` (`cm_pais`) para o `retour.html`. Assim o checkout cobra a moeda do país mesmo com VPN ou detecção por IP falhando.
6. **O que a página mostra tem de ser igual ao que o checkout cobra:** mudou preço no gateway → rodar `gerar-hm-track.py` (lê a API) e republicar a página, senão um mostra X e o outro cobra Y.

**Como montar um país novo (ordem):** (1) classificar A/B/C/D → (2) A: `--fixar MOEDA=valor` em TODA oferta do produto (front, saída, upgrade, oferta especial) e nos bumps (limite dos bumps na skill `trackeador`); D: ler preço e link do checkout daquele país e cadastrar em `OFERTA.md` → (3) `gerar-hm-track.py` (A/B) → (4) página: moeda entra em `FIJA` (A e B = toda moeda de `HM`; D = tabela própria lida do checkout) → (5) republicar → (6) teste.

**Teste obrigatório antes de dar por pronto** (headless, `?pais=XX` e `loc=XX` simulado, celular e desktop): zero «US$», zero «aproximado», zero «<small»; roleta aberta e girada com a conta do selo fechando; modal Upgrade com a diferença real; botão do modal = valor do checkout público (`…/<oferta>?pais=XX`); todos os links com `pais=XX` (A e B) ou o link próprio (D); país C continua em US$ e sem `?pais`. **Implementação de referência:** `_skills/low-pagina/scripts/precio-latam-fixo.js` (funções `FIJA`, `localizarTextos`, `fijarLinks`, `redond`; a tabela `HM` é regravada por `gerar-hm-track.py`).

## 🔒 PERGUNTA FIXA ANTES DE MONTAR O PREÇO DE PÁGINA INTERNACIONAL (regra de 07/12/2026): «qual dos dois modelos?»
Em toda página de oferta internacional (nova, clonada, adaptada ou quando ela pedir mexer no preço da página), **o agente PERGUNTA qual modelo ela quer, explicando os dois por extenso, e espera a resposta** (🛑). Nunca escolher sozinho, nunca assumir o último que ela usou. Texto da pergunta (adaptar só o exemplo):

> **Como o preço aparece para quem vem de outro país?**
> **Modelo 1 — só dólar + aviso (padrão de 09/11):** a página mostra o preço em US$ no tamanho normal e, logo embaixo, um aviso pequeno e cinza: «o valor é convertido para a sua moeda local no checkout». Sem script, sem cotação. Vantagem: nunca mostra número errado. Desvantagem: a pessoa só vê o valor em moeda dela no checkout.
> **Modelo 2 — moeda local em cima (modo moeda local):** um script detecta o país (LATAM e zona euro) e mostra o preço **na moeda da pessoa em cima** (ex.: 118 MXN), uma orientação de «valor aproximado» no meio e o **US$ embaixo**. Os valores vêm da leitura do checkout da Hotmart (imposto incluso), com cotação do dia só onde a leitura faltar. Vantagem: a pessoa já vê um valor na moeda dela. Desvantagem: é aproximado e dá trabalho de manter (tabela por oferta); se a Hotmart mudar o preço, a tabela precisa ser relida.
> Qual você quer: 1 ou 2?

Registrar a resposta no `OFERTA.md`/`FUNIL.md` (linha «Preço na página: modelo 1/2») para não perguntar de novo na mesma oferta; mudou de ideia = pergunta de novo.

### MODO MOEDA LOCAL = Modelo 2 (aplicar só depois do «2» dela; se ela já pediu explicitamente «mostra na moeda local», vale como resposta e não precisa repetir a pergunta)
```
118,00 MXN        ← EM CIMA: o preço da moeda da pessoa, no mesmo design/tamanho do preço de sempre
Valor aproximado en tu moneda. El valor final se confirma en el checkout.   ← orientação de aproximado (pequena, cinza)
US$ 5,90          ← EMBAIXO: o dólar (moeda da oferta)
```
1. **Script modelo:** `_skills/low-pagina/scripts/precio-moeda-local.js` (copiar para `site/js/`, `<script src="js/precio-moeda-local.js" defer>`). Cada preço da página leva `<div class="price-note" data-usd="5.90">` logo depois (pprice, mdl-price, price-pill); o script troca o preço de cima, converte o riscado e reescreve o aviso (texto por idioma em `TXT`: es/pt/fr/en, pelo `lang` do `<html>`).
2. **Países:** todos os da LATAM que têm moeda própria (MX, CO, AR, PE, CL, UY, BO, PY, CR, DO, GT, HN, NI) **e a zona euro**. País que usa dólar (EC, PA, SV) ou não reconhecido: a página fica só em US$. Teste local: `?pais=MX`.
3. **Valores = os da Hotmart, não câmbio solto:** antes de publicar, levar para a tabela `HM` do script o valor que o checkout PÚBLICO da Hotmart mostra para cada oferta (cada preço em US$) e cada moeda, lidos com o **imposto já incluso** (item 4). Moeda sem leitura: cai na cotação do dia (open.er-api, cache 12 h) e a ficha diz quais ficaram assim. Registrar a leitura em `trabalho/HOTMART-VALORES-MOEDA-<data>.md` da oferta (oferta · USD · moeda · valor · data/hora).
4. **Imposto incluso na Hotmart, sempre:** nos produtos da oferta, `Precificação e ofertas → ⋮ → Editar` do preço base → «Incluir impostos no preço» MARCADO (skill `hotmart-produto-playwright` › Imposto). Conferir o checkbox antes de ler os valores. Atenção: mesmo com imposto incluso a Hotmart cobra acima do câmbio (spread + arredondamento para cima: caso 07/12/2026, 5,90 US$ = 7,00 € e 14,90 US$ = 15,00 € com o imposto já marcado), por isso a página usa a tabela lida no checkout e não a cotação.
5. **Gate:** abrir celular e desktop com `?pais=MX` e `?pais=ES`; todo preço visível tem a moeda local em cima, o aviso e o US$ embaixo; pixel (`data-tk-value`/`currency`) continua em US$.

**Regra (09/11/2026, SUBSTITUI a conversão automática de 05/10 e 07/11):** em toda página de vendas de
oferta vendida para vários países (Hotmart no mundo todo, francês estilo Mentor, espanhol/LATAM, qualquer gateway
multi-moeda), **o preço aparece na moeda da oferta (US$, €...), no tamanho normal, e logo embaixo vai um aviso
pequeno e cinza** dizendo que o valor é convertido pra moeda local no checkout. **Não existe mais script de conversão
na página**: nada de câmbio, API de cotação, `/painel/api/fx`, `fx-geo.json`, `data-eur`.

Motivo: nenhuma cotação que a página estimasse batia com o checkout (a Hotmart cobra até 30% a mais que o câmbio de
mercado: spread por moeda + arredondamento pra cima em número inteiro; 5,90 € = 7 CHF, 10 CAD, R$ 39,84; a página
mostrava 5,39 CHF). Mostrar só o valor da moeda da oferta + aviso é sempre verdadeiro.

## Como fica
```
12,90 €                                    ← preço no tamanho/design de sempre, moeda da oferta
* Le prix est converti dans votre devise locale lors du paiement.    ← aviso: ~11px, peso 400, cinza, logo abaixo
```
- **Todo lugar em que o preço aparece:** pílula/selo do hero, card de cada plano, popups (upgrade, saída), downsell,
  qualquer bloco de preço. Preço riscado ("de") e preço dentro de botão não levam aviso próprio: o aviso vai no bloco
  do preço principal (ou logo abaixo do botão, se o botão for o único lugar com preço).
- **Alinhado com o preço:** preço à esquerda (card de plano) → aviso à esquerda; preço centralizado (hero, popup) →
  aviso centralizado. Desalinhado a pessoa reprova.
- **Tamanho conforme a seção:** sempre menor que o preço; em pílula/popup apertado pode ir a ~10px; em card de plano 11–12px.
  Cinza um pouco mais escuro (regra de 09/11/2026; <Oferta Exemplo>: `#7a6c6f`). Quebra de linha livre.
- **NÃO mexer no design nem no layout.** Pílula continua pílula, preço dentro de botão continua dentro do botão.
- **Texto no idioma da página** (começa com `*`):
  - FR: `* Le prix est converti dans votre devise locale lors du paiement.` (PT: o preço é convertido para a sua moeda local no pagamento)
  - ES: `* El precio se convierte a tu moneda local en el checkout.`
  - PT: `* O preço é convertido para a sua moeda local no checkout.`
  - EN: `* The price is converted to your local currency at checkout.`
  Texto em francês/espanhol mostrado à pessoa sempre com a tradução em PT ao lado.
- **Oferta de UM país só, na moeda dele** (Brasil em R$, Argentina em ARS, Portugal em €): sem aviso, o preço já é a moeda da pessoa.
- O pixel não muda: `value`/`currency` do ViewContent e do `data-tk-value`/`data-tk-currency` ficam na moeda do cadastro.

## Implementação
- HTML: `<div class="price-note">TEXTO</div>` logo depois do elemento de preço (no hero, depois da `.price-pill`).
- CSS (já no Modelo Padrão): `.price-note{font-family:var(--font-body);font-weight:400;font-size:11px;line-height:1.35;color:#7a6c6f;text-align:center;margin:3px 0 0}.pcard .price-note{text-align:left}`.
- Referência viva: `low-pagina/modelos/modelo-padrao/index.html` e `OFERTAS/<slug-da-oferta>/site/index.html`.
- Gate: abrir a página (celular 430px e desktop) e conferir que **todo** preço visível tem o aviso embaixo, no idioma certo,
  sem script de conversão no `<head>`/`<body>` e sem `data-eur`.

## Fora de uso (não copiar pra oferta nova)
- O conversor antigo (`/painel/api/fx`, `getFxRates`, `fx-geo.json`, `data-eur`/`data-usd`) segue só em páginas antigas
  (ex.: Oferta Exemplo) até a pessoa mandar trocar.
- A API `hotmart-fx-api` (repo repo e URL em `_memoria/empresa.md`, código local `_servicos/fx-hotmart/`)
  mede o preço que o checkout da Hotmart cobra por país. Está no ar mas **parada, sem uso** (decisão da pessoa 09/11/2026:
  "deixa em segundo plano"). Só religar com ordem.

## Página de obrigado de produto vendido em vários mercados
Quando um produto do gateway atende mais de um mercado, ele tem uma URL de agradecimento só. Não
editar o produto (na Mundpay a edição pode voltar pra análise). Fazer a URL cadastrada cair numa
página `/obrigado` que manda direto pro painel do idioma certo (fuso/idioma; `?lang=es|pt` para
testar), com os botões de cada painel como fallback. Referência: `site/obrigado.html` + 302 em
`server/index.mjs` (commit 821de03).
