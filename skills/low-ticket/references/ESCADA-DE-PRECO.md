# ESCADA DE PREÇO — fonte única (internacional e Brasil)

> **VIGENTE × OBSOLETO (regra de 08/12/2026) — leia antes de qualquer preço.** Só valem as tabelas **§4b (bumps), §4c (saída por nível) e §4d (planos)**: moeda forte = escada **barata** (5,90 · 8,90 · 14,90 · 4,90) ou **cara** (7,90 · 12,90 · 19,90 · 6,90); Argentina = plano **mais barato** (7.900 · 12.900 · 16.900 · saída 6.900), **intermediário** ou **mais caro**. **OBSOLETOS, não usar em nada novo nem em ajuste:** o padrão de teste de 08/11/2026 (Básico 5,90 · Completo 12,90 · Popup 7,90 · Saída 4,90); em ARS o antigo 7.900 · 14.900 · 10.900 · 4.900 com bumps 3.900 e combo 5.900; e qualquer tabela de preço copiada de `OFERTA.md`/`FUNIL.md` de oferta antiga. Preço de ARS vem **sempre** daqui, nunca de oferta anterior nem de memória. Qual plano/escada a oferta usa é decisão da pessoa: sem ela, perguntar.


**Criado em:** 23/11/2026, por ordem. **Esta é a única fonte** de preço de degrau, piso e oferta de
membro. Onde outra skill citar preço de piso/degrau, ela aponta pra cá — não repete número.
**Regra de dado:** aqui só há preço genérico e a lógica. Valor real de oferta mora na pasta da oferta
(`OFERTAS/<slug>/` + `_memoria/`). Nada de marca, domínio, e-mail ou ID de gateway neste arquivo.

> **Palavras da pessoa (23/11/2026):** os valores de referência da casa são do Brasil; precisamos de uma
> **equivalência internacional lógica**. No gateway internacional ainda pagamos IVA/VAT e taxa, então o
> **piso é 2,90** (na moeda forte: €/US$/£). A escada sobe **2,90 → 3,90 → 4,90 → 5,90 → 7,90 → 9,90 → 12,90…**
> **Correção da pessoa (23/11/2026, v2 — substitui a regra de desconto por percentual):** a oferta de membro é
> **1 degrau abaixo do MENOR preço do item no funil, nunca abaixo de 2,90**, e **nunca se sobe** uma oferta de
> membro que já existe. Regra completa e exemplos em §5.

---

## 1 · Os degraus (moeda forte)

Os degraus são fixos e terminam sempre em **,90**. Não se inventa degrau fora da lista.

| # | Degrau (EUR / USD / GBP) |
|---|---|
| 1 | **2,90** ← piso internacional |
| 2 | **3,90** |
| 3 | **4,90** |
| 4 | **5,90** |
| 5 | **7,90** |
| 6 | **9,90** |
| 7 | **12,90** |
| 8 | 14,90 · 19,90 · 24,90 · 29,90… (mesma lógica, só quando o ticket subir) |

**Degraus extras de plano e de bump (regra de 06/12/2026):** **6,90** e **8,90** existem para preço de plano (Saída, Popup completo) e para order bump de checkout caro. Eles **não entram na conta da oferta de membro** (§5, que segue a escada acima): preço fora da escada de membro conta como o maior degrau da escada que fica abaixo dele (6,90 → 5,90; 8,90 → 7,90).

- **Piso internacional = 2,90.** Abaixo disso o IVA/VAT + a taxa do gateway comem a ponta e a peça deixa de
  pagar a mídia. Nenhuma peça, oferta de membro ou downsell internacional sai abaixo de 2,90.
- **Brasil não usa esta escada em moeda forte:** continua a tabela BR (`CONSTRUCAO.md` › PREÇO PADRÃO BR —
  básico/completo/saída/bumps/upsell/downsell, piso de membro **R$ 9,90**). Quando a oferta for vendida em R$,
  vale a tabela BR; quando for em moeda forte, vale esta escada.

## 2 · Moeda local (ARS, MXN, COP, CLP…): como DERIVAR (não inventar câmbio)

Não se converte por cotação de mercado. A moeda local herda **a posição do degrau**, medida no que o gateway
**cobra de verdade**:

1. **Âncora = o preço local do front, medido no checkout real** (não na cotação do dia). Abrir o checkout no
   país e ler o valor cobrado. É esse número que manda.
2. **Degraus locais = os valores da convenção local mais próximos da âncora**, mantendo a mesma proporção entre
   degraus da tabela de moeda forte. Convenção de final por moeda: ARS/CLP terminam em **900** (7.900, 14.900…);
   MXN/COP em **90/900**. Nunca usar valor "quebrado" tipo 7.837.
3. **Piso local = o degrau local equivalente a 2,90** (o primeiro degrau acima do custo de IVA + taxa).
4. **Oferta de membro local = 1 degrau local abaixo do MENOR preço do item no funil, nunca abaixo do piso local,
   e nunca sobe se já existe.** Ex.: referência local 4.900 → degrau local abaixo = 3.900.
5. Preço na página continua na **moeda da oferta + aviso cinza** de conversão no checkout
   (`PRECO-MOEDA-LOCAL.md`). Não existe conversor automático na página.

> Em dúvida sobre o valor local, medir no checkout do gateway do país — nunca estimar por câmbio.

### Argentina (ARS) — escada explícita das peças do funil (regra de 23/11/2026)

Para ARS a escada das **peças do funil** (order bump, upsell, downsell, oferta final e oferta de membro) é
fixa, não derivada da âncora:

| # | Degrau (ARS) |
|---|---|
| 1 | **2.900** ← piso ARS |
| 2 | **3.900** ← alvo das peças do funil |
| 3 | **4.900** |
| 4 | **5.900** ← teto das peças do funil |

- **Piso ARS = 2.900.** Nada abaixo disso numa peça de funil ou oferta de membro (fica barato demais e não
  paga a mídia).
- **Peças do funil AR: alvo 3.900, teto 5.900, piso 2.900.** As peças ficam em torno de 3.900 e não passam de
  4.900–5.900.
- **Oferta de membro AR:** mesma lógica da escada em euro — **1 degrau ARS abaixo do MENOR preço do item no
  funil, piso 2.900**; cálculo e regra de « nunca subir » em §5.
- **Planos AR novos (06/12/2026):** os fronts dos 3 planos da §4d passam de 5.900, mas **o teto 5.900 vale para todo bump AR** (§4b); o piso 2.900 continua valendo.
- **Front/oferta principal AR não muda:** continua o preço local medido no checkout (§2.1). A escada acima vale
  só para as peças do funil; acima de 5.900 a convenção local segue terminando em 900 (7.900, 9.900, 14.900…).

## 3 · Equivalência Brasil → internacional (por POSIÇÃO na escada, não por câmbio)

A troca é por **poder de compra + posição na escada**, não por câmbio direto. Por isso R$ 19,90 vira 4,90–5,90,
e não o número que a cotação daria.

| Preço BR (referência da casa) | Degrau internacional (EUR/USD/GBP) |
|---|---|
| R$ 9,90 – 10,00 | **2,90 – 3,90** |
| R$ 17,90 – 19,90 | **4,90 – 5,90** |
| R$ 27,00 – 37,00 | **7,90** |
| R$ 47,00 | **9,90 – 12,90** |

- **Por que o piso é 2,90 e não mais baixo:** no Brasil o R$ 9,90 é o degrau de entrada; fora, o mesmo degrau de
  entrada é **2,90**, porque IVA/VAT (Europa) e a taxa do gateway são descontados da ponta de baixo. Um front de
  2,90 fora equivale a ~R$ 9,90 no Brasil em esforço de compra.
- **Nunca converter linha a linha por cotação.** A coluna da direita é faixa de degrau; escolhe-se o degrau que
  preserva a posição da peça na escada da oferta.

## 4 · Papel de cada peça na escada

| Peça | Preço | Quem vê / onde |
|---|---|---|
| **Front** | âncora da escada (o preço de entrada) | todos, no checkout de entrada |
| **Order bump** | **na escada, ~40–60 % do front**; pode repetir ou encostar num degrau | no checkout, desmarcado |
| **Upgrade (Essencial → Completo)** | **1º order bump**, só nas ofertas básicas/saída; na escada, abaixo do Completo cheio | no checkout do básico |
| **Upsell 1 (U1)** | **ABAIXO do front** (o mais barato da escada pós-compra). Testar subindo degrau a degrau: **3,90 → 5,90 → 7,90** | quem pagou o front |
| **Downsell do U1** | **1 degrau abaixo do U1** (nunca abaixo de 2,90) | quem recusou o U1 |
| **Upsell 2 (U2)** | **acima do U1** (passo seguinte) | quem comprou o U1 |
| **Oferta final** | **no piso (2,90)**, diferenciada por **escopo** | todos que recusaram algo |
| **App / assinatura** | **fora do grafo** da escada; preço próprio na moeda, validado organicamente | área de membros + orgânico |
| **Oferta de membro** | **1 degrau abaixo do MENOR preço do item no funil, piso 2,90; nunca sobe se já existe** (§5) | área de membros, pra quem já comprou |

Regras que acompanham a escada:
- **U1 no piso = sem espaço pro downsell.** Começar o U1 um degrau acima do piso.
- **Piso e oferta final podem empatar em preço**; o que diferencia é **escopo**, nunca desconto.
- **App/assinatura não é degrau:** não ocupa U1 nem U2 (regra Escada, `PECAS-DO-FUNIL.md` §0.3).

## 4b · Preços de order bump (regra de 27/11/2026; refeito em 06/12/2026 sobre as escadas da §4d)

**Regra (06/12/2026):** o checkout **Upgrade e o Completo levam os MESMOS bumps** (a mesma coluna), em todas as escadas e planos. O bump de **Upgrade para o Completo** fica no piso (**2,90** em moeda forte, **2.900** em ARS), só no Básico e na Saída. A coluna Básico/Saída segue o ticket do Básico (≈ 45–65 % do front); a coluna Upgrade = Completo segue ≈ 33–55 % do front do Upgrade.

**€ e US$ levam o MESMO número em cada escada** (só muda o símbolo).

**Teto AR (regra de 06/12/2026): nenhum bump em ARS passa de 5.900**, em qualquer plano (os fronts dos planos podem passar; o bump não).

**Escada barata — € ou US$** (fronts 5,90 · 8,90 · 14,90; saída 4,90)

| Order bump | Básico e Saída | Checkout Upgrade | Completo |
|---|---:|---:|---:|
| Upgrade para o Completo | **2,90** | — | — |
| Individual | 2,90 | 2,90 | 2,90 |
| Kit | 2,90 | 3,90 | 3,90 |
| App vitalício | 3,90 | 4,90 | 4,90 |

**Escada cara — € ou US$** (fronts 7,90 · 12,90 · 19,90; saída 6,90) *(tabela da pessoa, 06/12/2026)*

| Order bump | Básico e Saída | Checkout Upgrade | Completo |
|---|---:|---:|---:|
| Upgrade para o Completo | **2,90** | — | — |
| Individual | 3,90 | 4,90 | 4,90 |
| Kit | 3,90 | 5,90 | 5,90 |
| App vitalício | 4,90 | 6,90 | 6,90 |

**Argentina — 3 planos (regra de 06/12/2026):** o mais barato de todos, o intermediário (segue a escada de 5,90) e o mais caro (segue a escada de 7,90).

**AR mais barata — ARS** (fronts 7.900 · 12.900 · 16.900; saída 6.900)

| Order bump | Básico e Saída | Checkout Upgrade | Completo |
|---|---:|---:|---:|
| Upgrade para o Completo | **2.900** | — | — |
| Individual | 3.900 | 4.900 | 4.900 |
| Kit | 3.900 | 5.900 | 5.900 |
| App vitalício | 4.900 | 5.900 | 5.900 |

**AR intermediária (segue 5,90) — ARS** (fronts 10.900 · 13.900 · 19.900; saída 8.900)

| Order bump | Básico e Saída | Checkout Upgrade | Completo |
|---|---:|---:|---:|
| Upgrade para o Completo | **2.900** | — | — |
| Individual | 4.900 | 4.900 | 4.900 |
| Kit | 4.900 | 5.900 | 5.900 |
| App vitalício | 5.900 | 5.900 | 5.900 |

**AR mais cara (segue 7,90) — ARS** (fronts 14.900 · 19.900 · 26.900; saída 12.900) *(proposta de 06/12/2026, derivada pela razão entre as escadas €; a pessoa não mandou estes valores: confirmar)*

| Order bump | Básico e Saída | Checkout Upgrade | Completo |
|---|---:|---:|---:|
| Upgrade para o Completo | **2.900** | — | — |
| Individual | 4.900 | 4.900 | 4.900 |
| Kit | 5.900 | 5.900 | 5.900 |
| App vitalício | 5.900 | 5.900 | 5.900 |

- **GBP e outras moedas fortes:** sem tabela própria da pessoa; usam o mesmo nominal da escada escolhida. Demais moedas locais: degraus equivalentes pela posição, como na §2–3.
- O bump de upgrade aparece somente no Básico e na Saída que entrega o Básico. Ele fica primeiro e desmarcado. Checkouts que já entregam o Completo ficam sem esse bump. Nunca o inclua no Completo por engano. Confira cada checkout e cada versão publicada (desktop e celular): Básico, Saída, Upgrade e Completo. Confirme que o Completo não contém o bump de Upgrade e que preços e ordem batem com a coluna correspondente.
- Exiba os bumps elegíveis do menor ao maior preço, conforme a coluna do checkout.
- Valores novos são **padrão de teste**: ajustar pelo resultado. Ofertas já no ar não são reprecificadas sem pedido da pessoa.
- Preço-âncora e descrição seguem a skill `low-funil`.

## 4c · Oferta de saída POR NÍVEL DE CHECKOUT (regra de 03/12/2026)

Vale para QUALQUER saída, seja **popup do checkout externo ou do nosso**, **oferta de saída**, **roleta** e **back-redirect** (`retour.html`): a saída **baixa um nível a partir do checkout em que a pessoa está**.

| Checkout em que a pessoa está | Para onde a saída leva | € = US$ barata | € = US$ cara | AR mais barata | AR intermediária | AR mais cara |
|---|---|---:|---:|---:|---:|---:|
| **Completo** | oferta de **Upgrade** (= Popup completo) | **8,90** | **12,90** | **12.900** | **13.900** | **19.900** |
| **Upgrade** | oferta de **saída do Básico** | **4,90** | **6,90** | **6.900** | **8.900** | **12.900** |
| **Básico** | oferta de **saída do Básico** | **4,90** | **6,90** | **6.900** | **8.900** | **12.900** |

- A regra é a mesma na **roleta/popup de saída** e no **back-redirect**: as duas levam ao mesmo destino do nível do checkout.
- Os valores vêm dos planos da §4d (Popup completo e Saída). Antes de 06/12/2026 eram 7,90 (Upgrade) e 4,90 (Saída) em moeda forte. Outras moedas locais: derivar pela §2; Brasil: equivalente por posição na escada (§3), nunca por câmbio.
- Oferta de saída é **oferta própria no gateway** (nunca reaproveitar a do funil), criada antes de publicar; o link do `retour.html` e da roleta aponta para ela.
- Palavras da pessoa: «a nível de checkout, seja popup do checkout externo ou do nosso, a oferta de saída ou da roleta: no Completo vai pra de upgrade, que seria 7,90; no Upgrade vai pra de 4,90, a de saída do Básico; e no Básico vai pra 4,90; todas, em caso de back redirect e essa de saída, assim baixa a nível de checkout».
- **A confirmar com a pessoa:** como isso convive com oferta de plano único (ex.: Oferta Exemplo D, R$ 37,90 com saída R$ 19,90 por roleta, onde não há Básico/Upgrade): plano único segue a decisão da própria oferta.

## 4d · Preços dos planos (regra de 06/12/2026): 2 escadas em moeda forte e 3 planos na Argentina

**Moeda forte: 2 escadas, barata e cara.** Em cada uma, **€ e US$ levam o mesmo número** (só troca o símbolo). Elas substituem o padrão de teste de 08/11/2026 (Básico 5,90 · Completo 12,90 · Popup 7,90 · Saída 4,90) **para ofertas novas**. Ofertas já no ar mantêm o preço até a pessoa pedir. "Popup completo" é o Completo oferecido no clique do Básico (checkout Upgrade).

| Etapa | Escada barata (€ = US$) | Escada cara (€ = US$) |
|---|---:|---:|
| Básico | 5,90 | 7,90 |
| Popup completo | 8,90 | 12,90 |
| Completo | 14,90 | 19,90 |
| Saída | 4,90 | 6,90 |

**Argentina: 3 planos em ARS.** O mais barato de todos; o intermediário, que segue a escada de 5,90; e o mais caro, que segue a escada de 7,90.

| Etapa | AR mais barata | AR intermediária (segue 5,90) | AR mais cara (segue 7,90) |
|---|---:|---:|---:|
| Básico | 7.900 | 10.900 | 14.900 * |
| Popup completo | 12.900 | 13.900 | 19.900 * |
| Completo | 16.900 | 19.900 | 26.900 * |
| Saída | 6.900 | 8.900 | 12.900 * |

\* **Proposta, a confirmar com a pessoa:** a coluna "mais cara" não veio pronta. Derivei da intermediária pela razão entre as escadas € (7,90/5,90 no Básico, 12,90/8,90 no Popup, 19,90/14,90 no Completo, 6,90/4,90 na Saída), arredondando ao final 900. Os valores da barata e da intermediária são os que a pessoa mandou.

- **Qual escada cada oferta usa (registro, 06/12/2026):** Oferta Exemplo E **PT (EUR) e ES (USD) = escada BARATA** (5,90 · 8,90 · 14,90 · 4,90; produtos `cal-mag-pt-*` e `cal-mag-es-*` no Trackeador). **Erro que não se repete:** eu li as duas tabelas (EUR e USD) como se fossem moedas diferentes e apliquei a escada CARA em USD na ES sem a pessoa escolher. **Regra: € e US$ são a MESMA escada, só muda o símbolo; a escolha barata/cara é da pessoa por oferta; sem escolha dela, perguntar antes de criar qualquer plano, bump ou saída.**
- **Preço aparece em DOIS lugares e os dois mudam juntos (06/12/2026):** (1) o plano no Trackeador e (2) a PÁGINA DE VENDAS, que tem o preço escrito à mão (faixa, pílulas, cartões Básico/Completo, modal do popup e `data-tk-value`). Ao clonar uma página de outra oferta, o HTML traz os preços da origem: rodar `grep -n -E '[0-9]+[,.][0-9]{2}'` no `index.html` e conferir contra a escada escolhida antes de publicar. Foi assim que a ES e a PT foram ao ar com Completo 12,90 e popup 7,90 em vez de 14,90 e 8,90. **€ e US$ levam sempre o MESMO número: nunca converter.**
- **Ao clonar de outra oferta** (`cg produtos clonar`): os bumps/upsell vêm com o NOME e o PREÇO da origem (moeda e idioma da origem). Trocar nome, idioma e moeda (mesmo número) antes de ligar.
- Os degraus 6,90 e 8,90 são extras (§1). A pessoa escolhe a escada (e o plano AR) de cada oferta nova; sem escolha dela, perguntar qual.
- Order bump de cada plano: §4b. Oferta de saída por nível de checkout: §4c.
- Preço local fora da Argentina: continua derivado pela §2 (medir no checkout), com o aviso cinza de `PRECO-MOEDA-LOCAL.md`.

## 5 · Oferta de membro — a regra do degrau abaixo, o teto e o « nunca subir »

**Cálculo:** `membro = 1 degrau abaixo do MENOR preço a que o MESMO item é vendido no funil`, na escada
**2,90 → 3,90 → 4,90 → 5,90 → 7,90 → 9,90 → 12,90**; **nunca abaixo de 2,90**. Ex.: item a 4,90 → membro **3,90**;
item a 3,90 → membro **2,90**. (Substitui a regra de desconto por percentual — vale desde 23/11/2026, v2.)

**"Preço de referência" = o MENOR preço a que o MESMO item é vendido em qualquer lugar do funil** (front, bump,
upgrade, upsell, downsell, oferta final). Se o item aparece em mais de um lugar, usa-se o mais barato.

> **REGRA DURA (d): oferta de membro NUNCA é igual ou maior que o preço do mesmo item em qualquer outro ponto
> do funil (bump incluso). Ela é SEMPRE a mais barata — nunca empata.**

**Nunca subir uma oferta de membro que já existe.** Se o membro atual já está **mais barato** que o resultado da
regra, mantém-se o atual — não se sobe o preço. Só se **baixa** quando o membro atual está mais caro que a regra.
Em conta: `novo membro = o MENOR entre o membro atual e o degrau abaixo da referência` (respeitando o piso).

Consequências:
- Item a 7,90 cujo membro hoje é 3,90 → a regra daria 5,90, mas o membro **fica 3,90** (nunca sobe).
- Item vendido a 7,90 avulso **e** a 3,90 como bump → referência = **3,90** → membro = **2,90**.
- Cálculo que cairia abaixo do piso → **vale o piso** (2,90), não volta ao preço cheio.
- Item cujo MENOR preço no funil já é o piso (2,90) → não há degrau abaixo que respeite o piso; **não se cria
  oferta de membro mais barata** (a peça fica sem oferta de membro, nunca empatando com o funil).
- Brasil: continua pela tabela BR fixa da casa (`CONSTRUCAO.md` › PREÇO PADRÃO BR), piso de membro **R$ 9,90**.

Exemplos (moeda forte):
| Menor preço do item no funil | 1 degrau abaixo | Membro pela regra |
|---|---|---|
| 3,90 | 2,90 | **2,90** |
| 4,90 | 3,90 | **3,90** |
| 5,90 | 4,90 | **4,90** |
| 7,90 | 5,90 | **5,90** |
| 9,90 | 7,90 | **7,90** |
| 12,90 | 9,90 | **9,90** |

**Aplicação com « nunca subir »** (membro atual × regra → ação):

| Menor preço no funil | Membro hoje | Regra daria | Ação |
|---|---|---|---|
| 3,90 | 2,90 | 2,90 | mantém |
| 4,90 | 2,90 | 3,90 | mantém (já está abaixo; nunca sobe) |
| 3,90 | 3,90 | 2,90 | **baixa para 2,90** |
| 7,90 | 3,90 | 5,90 | mantém (já está abaixo; nunca sobe) |
| 5,90 | 3,90 | 4,90 | mantém (já está abaixo; nunca sobe) |
| 4,90 | 3,90 | 3,90 | mantém (empata com a regra, não sobe) |

## 6 · Checklist antes de criar oferta em QUALQUER gateway

Rodar antes de cadastrar preço em Hotmart, Cakto, Stripe, GG, Wiven, Mundpay, Cooud, Zenith ou checkout próprio:

- [ ] **Moeda e piso:** a oferta é em moeda forte (piso **2,90**) ou em R$ (tabela BR, piso de membro R$ 9,90)?
- [ ] **Front na escada:** o preço de entrada está num degrau ,90 (ou no valor BR da tabela)?
- [ ] **Cada peça no seu degrau:** bump ~40–60 % do front · U1 abaixo do front · downsell 1 degrau abaixo do U1 ·
      U2 acima do U1 · oferta final no piso. Nenhum nó fora da escada.
- [ ] **Referência da oferta de membro = o MENOR preço do item no funil** (bump incluso), não o preço avulso.
- [ ] **Membro = 1 degrau abaixo do MENOR preço do item no funil, ≥ 2,90**, e **estritamente abaixo** de todo
      outro preço do mesmo item (regra d). Oferta de membro que já existe **nunca sobe**: fica no menor valor.
- [ ] **Nada abaixo do piso** em lugar nenhum (produto, bump, upsell, downsell, membro).
- [ ] **Moeda local:** derivada do que o gateway **cobra de verdade** (§2), não de câmbio de mercado.
- [ ] **Gateway primeiro, painel depois:** preço novo no checkout e conferido no ar **antes** de publicar no painel.
- [ ] **Prova no ar:** abrir o checkout público e ver o preço/deg seu; nada de preço só no papel.

> **Produto/peça nova do começo ao fim (todos os passos, com a prova de cada um):**
> `_skills/low-ticket/references/CHECKLIST-PRODUTO-NOVO.md`. Aqui é só o preço (passo 2 do checklist).
