# Preço em página internacional: valor na moeda da oferta + aviso de conversão

> **Degrau, piso e oferta de membro: `ESCADA-DE-PRECO.md` (fonte única).** Este arquivo trata só de **como o
> preço aparece na página** (moeda da oferta + aviso cinza). Piso internacional (2,90), degraus ,90, equivalência
> BR→internacional e a regra da oferta de membro (1 degrau abaixo do menor preço) ficam lá — não repetir número aqui.


## 🔒 País com valor local EXATO no checkout = página só em moeda local, certinha (regra de 08/12/2026)
Vale para **todo país em que o checkout cobra um valor local definido**: preço **fixado** por nós (`--fixar`, ex.: Argentina, `ESCADA-DE-PRECO.md` §4d) **ou** cotado pelo Trackeador (MXN, COP, CLP, PEN, UYU, BOB, PYG, EUR: a tabela `HM`, lida da API, é o que o checkout cobra). Nesses países a página mostra **só o valor local**, em TODA a página, e nunca «aproximado»:
- **Sem** o aviso «Valor aproximado en tu moneda…», **sem** o US$ embaixo, **sem** nenhum «US$» solto: riscado dos bônus, total riscado, botões e preços dos modais (Upgrade, Saída, roleta), faixa do topo.
- **Sem** o texto «* El precio se convierte a tu moneda local al momento del pago» (some em toda a página).
- **Roleta/popup:** o selo diz um percentual (ex.: -67%) e a conta tem de fechar. O riscado vem do preço local da saída ÷ (1 − desconto do selo), arredondado ao final da moeda; nunca do «valor de» em US$ convertido, senão o selo mente (caso AR: 16.900 → 6.900 = -59% com selo -67%).
- Riscado que não existe na tabela (bônus «valor de», total) é **derivado** pela razão do Completo, terminando em 900 (ARS), 990 (milhares) ou ,90; avisar a pessoa de que é âncora derivada.
- **Fica em US$ só** o país que o Trackeador não cota (CRC, DOP, GTQ, HNL, NIO, PAB): lá o checkout cobra em US$, então a página em US$ está certa, e o aviso «convierte» vale.
- No script `precio-latam.js`: `FIJA` = toda moeda de `HM`; `localizarTextos()` troca os «US$ x» (cria `span`, nunca grava HTML como texto), recalcula o riscado da roleta e esconde o aviso.
- **Teste obrigatório antes de dar por pronto** (headless, `?pais=XX` + `loc=XX` simulado, desktop e celular): zero «US$», zero «aproximado», zero «<small», roleta aberta e girada com a conta do selo fechando, botão do modal igual ao valor do checkout público (`…/<oferta>?pais=XX`). País novo com valor fixo = `--fixar` no gateway + `gerar-hm-track.py` + republicar + este teste.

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
