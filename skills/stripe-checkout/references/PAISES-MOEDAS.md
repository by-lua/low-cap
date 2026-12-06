# Stripe: países e moedas (referência oficial)

Consulta feita em **06/12/2026**, só em docs.stripe.com / stripe.com / support.stripe.com.
Nada aqui foi completado de memória: o que a doc não diz está marcado **"não encontrado na doc"**.
Doc da Stripe muda: antes de abrir oferta em país novo, reconfira a URL da tabela que você vai usar.

Convenção de fonte: **[doc]** = li a página inteira ou a tabela embutida; **[busca]** = a página de suporte
só renderiza por JavaScript, então li o trecho que o buscador devolveu (cite, mas reconfira no navegador).

Duas coisas valem para tudo abaixo:

- Os valores **dependem do país da CONTA Stripe**, não do país do comprador. Depois de ativada, a conta
  **não troca de país**; para outro país é conta nova ([doc] https://docs.stripe.com/get-started/account/set-up).
- Algumas páginas da doc mostram conteúdo diferente conforme o país de quem abre (a consulta foi feita de IP
  brasileiro, então a página de preços aparece sempre a do Brasil). Onde isso atrapalhou, está dito.

---

## 1. Países onde dá para ABRIR conta Stripe

Fonte: https://stripe.com/global (consulta 06/12/2026).

**Disponíveis (44):** Alemanha, Austrália, Áustria, Bélgica, **Brasil**, Bulgária, Canadá, Chipre, Croácia,
Dinamarca, Emirados Árabes Unidos, Eslováquia, Eslovênia, Espanha, **Estados Unidos**, **Estônia**, Finlândia,
França, Gibraltar, Grécia, Hong Kong, Hungria, Irlanda, Itália, Japão, Letônia, Liechtenstein, Lituânia,
Luxemburgo, Malásia, Malta, **México**, Noruega, Nova Zelândia, Países Baixos, Polônia, **Portugal**, Reino Unido,
República Tcheca, Romênia, Singapura, Suécia, Suíça, Tailândia.

**Prévia (convite):** Índia, Indonésia.
**"Rede estendida":** Costa do Marfim, Gana, Quênia, Nigéria, África do Sul. A página não explica o que
isso inclui: **não encontrado na doc** (não conte com Payments completo).

**América Latina: só Brasil e México.** Argentina, Chile, Colômbia, Peru, Equador, Uruguai e demais **não
estão na lista**. A doc de repasses (https://docs.stripe.com/payouts) diz que esses países aparecem apenas como
destino de conta bancária de "repasses internacionais do Connect", ou seja, recebem dinheiro de plataforma,
não abrem conta para cobrar.

A página ainda diz: "Quando a Stripe passar a operar no seu país, você poderá vender para clientes em qualquer
lugar do mundo". Quem está fora da lista: "O Payments ainda não é compatível" (só Treasury com stablecoin).

### Os quatro que importam

| País | Abre conta? | O que a doc diz |
|---|---|---|
| **Brasil** | **Sim**, com limites pesados | Ver quadro abaixo. |
| **Portugal** | Sim | Liquida em EUR. Conta tem as mesmas ~134 moedas de cobrança. |
| **Estônia** | Sim | Idem Portugal (EUR). |
| **EUA** | Sim | Liquida em USD. Aceita liquidar em mais moedas (seção 4). |

Para abrir conta em país que não é o seu: exige empresa registrada naquele país, ID fiscal, endereço físico
(sem caixa postal), telefone, documento com foto de qualquer país, site no ar e conta bancária física no país
na moeda suportada (exceção: Canadá aceita conta em USD; a maior parte da Europa aceita conta em EUR de banco
de qualquer país europeu). [busca] https://support.stripe.com/questions/requirements-to-open-a-stripe-account-in-another-country

### Brasil: pode abrir, mas é uma conta restrita

- **Dá para abrir conta Stripe BR** ([doc] stripe.com/global lista o Brasil). Aceita pessoa física (CPF; CNPJ é
  opcional para empresário individual) e pessoa jurídica. Exige responsável com 18+, endereço no Brasil, CPF
  regular na Receita, documento com foto + selfie e faixa de renda mensal (regra do Banco Central).
  [busca] https://support.stripe.com/questions/brazil-specific-information-to-open-a-stripe-account e
  https://support.stripe.com/questions/2026-updates-to-brazil-verification-requirements
- **Liquida só em BRL**, em conta bancária brasileira em BRL, no mesmo CPF/CNPJ da conta; repasses sempre
  automáticos e diários. [doc] https://docs.stripe.com/payouts (seção Brasil) + [busca]
  https://support.stripe.com/questions/supported-bank-accounts-in-brazil
- **Sem liquidação em várias moedas**: a doc de liquidação multimoeda lista só AE, AU, CH, UE, GB, HK, LI, NO,
  SG, US. Brasil e México **não** estão. [doc] https://docs.stripe.com/payouts/multi-currency-settlement
- **Câmbio e operação internacional restritos**: "pagamentos que envolvem fluxos internacionais ou conversão
  de moeda são recusados"; **exceção: cartões Visa e Mastercard emitidos fora do Brasil**. [busca]
  https://support.stripe.com/questions/transaction-declined-stripe-brazil-accounts
- **Bandeiras**: a página de moedas, ao ser lida do Brasil, diz "Em Brasil, você pode aceitar: Visa,
  Mastercard." [doc] https://docs.stripe.com/currencies. A tabela da mesma página marca o Brasil como país
  **sem American Express**.
- Preço de referência no Brasil (página de preços, 06/12/2026): cartão nacional 3,99% + R$ 0,39; +2% para cartão
  internacional; Pix 1,19%; boleto R$ 3,45. https://stripe.com/br/pricing
- Conclusão prática: conta BR serve para vender em **BRL a brasileiro**. Para cobrar em USD/EUR/moeda local de
  comprador de fora, a doc aponta para conta em outro país (PT, EE ou US).

---

## 2. Países de onde o COMPRADOR pode pagar

- **Cartão: global.** A página de preços diz "suporte ao titular do cartão em mais de 195 países"
  (https://stripe.com/br/pricing, 06/12/2026). A tabela de formas de pagamento marca "Cards" como "Most
  locations" (https://docs.stripe.com/payments/payment-methods/payment-method-support).
- **Restrições conhecidas:**
  - Jurisdições sancionadas: Cuba, Irã, Coreia do Norte, Síria e regiões da Crimeia, Donetsk e Luhansk.
    A Stripe proíbe negócios com pessoas ou produtos dessas jurisdições. [busca]
    https://stripe.com/legal/restricted-businesses
  - Não encontrei na doc uma lista única "compradores recusados por país" para cartão. A lista longa que
    achei (China, Cuba, Irã, Kosovo, Coreia do Norte, Rússia, Síria etc.) é do produto **Managed Payments**,
    não vale para Payments normal. [busca] https://docs.stripe.com/payments/managed-payments/eligibility
  - **American Express**: não funciona nas moedas marcadas com asterisco na doc (inclui ARS, BRL, CLP, COP,
    PEN, UYU, BOB, PYG, CRC, GTQ, HNL, NIO, PAB e outras) e os dados da página marcam as contas AE, BR, MY e TH
    como sem Amex. [doc] https://docs.stripe.com/currencies
  - **Cartão brasileiro pagando empresa de fora** em Pix: limite US$ 3.000/dia e US$ 10.000/mês por cliente
    e empresa; câmbio paga IOF (3,5% segundo a doc). [doc] https://docs.stripe.com/payments/pix
  - Cada forma de pagamento local tem país do comprador fixo (seção 5).
- Cobrança num cartão de moeda diferente da cobrada: o banco do cliente pode cobrar tarifa de câmbio
  (por conta do cliente, não da Stripe). [doc] https://docs.stripe.com/currencies

---

## 3. Moedas de cobrança (presentment)

Fonte: https://docs.stripe.com/currencies (consulta 06/12/2026; a lista é tabela embutida na página, extraída
do dado da própria doc). "Mais de 135 moedas" segundo o texto da página.

**A lista é a mesma (134 moedas) para as 45 contas listadas na doc, incluindo BR, PT, EE, US e MX.**
Única diferença: conta **AE** tem 139 (as 134 + BHD, JOD, KWD, OMR, TND, que são as de **3 casas decimais**).
Detalhe do que a conta consegue de fato depende também da forma de pagamento (seção 5) e, no Brasil, da
restrição de câmbio (seção 1).

**As 134:** AED AFN ALL AMD ANG AOA ARS AUD AWG AZN BAM BBD BDT BIF BMD BND BOB BRL BSD BWP BYN BZD CAD CDF CHF
CLP CNY COP CRC CVE CZK DJF DKK DOP DZD EGP ETB EUR FJD FKP GBP GEL GIP GMD GNF GTQ GYD HKD HNL HTG HUF IDR ILS
INR ISK JMD JPY KES KGS KHR KMF KRW KYD KZT LAK LBP LKR LRD LSL MAD MDL MGA MKD MMK MNT MOP MUR MVR MWK MXN MYR
MZN NAD NGN NIO NOK NPR NZD PAB PEN PGK PHP PKR PLN PYG QAR RON RSD RUB RWF SAR SBD SCR SEK SGD SHP SLE SOS SRD
STD SZL THB TJS TOP TRY TTD TWD TZS UAH UGX USD UYU UZS VND VUV WST XAF XCD XCG XOF XPF YER ZAR ZMW.

**Zero-decimal (16):** BIF CLP DJF GNF JPY KMF KRW MGA PYG RWF UGX VND VUV XAF XOF XPF. Valor na API = valor
cobrado (JPY 500 → `amount=500`). **Cuidado LATAM: CLP e PYG são zero-decimal.**
Casos especiais da doc: **ISK** e **UGX** são zero-decimal mas a API exige 2 casas com `00` no fim (ISK 5 =
`500`). **HUF** e **TWD** são zero-decimal só nos repasses (cobrança aceita 2 casas).

**3 casas:** BHD, JOD, KWD, OMR, TND, só na lista da conta AE. A doc que li **não explica a regra de
arredondamento**: não encontrado na doc.

**Valor mínimo de cobrança** (depende da moeda de liquidação; cobrança convertida segue o mínimo da moeda de
liquidação):

| Moeda | Mín. | Moeda | Mín. | Moeda | Mín. |
|---|---|---|---|---|---|
| USD | 0,50 | BRL | 0,50 | EUR | 0,50 |
| ARS | 0,50 | COP | 0,50 | MXN | 10 |
| AED | 2,00 | AUD | 0,50 | CAD | 0,50 |
| CHF | 0,50 | CZK | 15,00 | DKK | 2,50 |
| GBP | 0,30 | HKD | 4,00 | HUF | 175,00 |
| IDR | 0,50 | ILS | 0,50 | INR | 0,50 |
| JPY | 50 | KRW | 50 | MYR | 2,00 |
| NOK | 3,00 | NZD | 0,50 | PHP | 0,50 |
| PLN | 2,00 | RON | 2,00 | RUB | 0,50 |
| SEK | 3,00 | SGD | 0,50 | THB | 10 |
| ZAR | 0,50 | | | | |

Moedas fora dessa tabela (CLP, PEN, UYU, BOB, PYG e as demais): **não encontrado na doc** o mínimo.
Algumas formas de pagamento têm exceção (iDEAL aceita até 1 centavo).

**Valor máximo de cobrança:**
- Cartão: até 12 dígitos na menor unidade (999.999.999.999) na maioria; 10 dígitos na Cartes Bancaires;
  9 dígitos na American Express. A bandeira pode limitar mais conforme moeda e região. JCB/Diners/Discover de
  conta japonesa: 8 dígitos.
- Outras formas: 8 dígitos para a maioria das moedas (999.999,99), IDR 12 dígitos, COP 10 dígitos
  (99.999.999,99), INR 9 dígitos. Cada forma local aplica o limite próprio (seção 5).

---

## 4. Moedas de liquidação (settlement/payout)

Fonte: https://docs.stripe.com/payouts (tabela "moedas de liquidação por país da conta") e
https://docs.stripe.com/payouts/multi-currency-settlement (consulta 06/12/2026).

**Regra:** a Stripe converte tudo que entra para a **moeda padrão do país da conta** e paga na conta bancária
dessa moeda. Se a moeda cobrada for outra, há conversão (https://docs.stripe.com/payments/currencies/settlement-payouts).

| País da conta | Moeda de liquidação padrão | Conta bancária aceita em |
|---|---|---|
| **Brasil** | BRL | só BR |
| **México** | MXN | só MX |
| **Portugal** | EUR | 32 países: AT BE BG CH CY CZ DE DK EE ES FI FR GB GI GR HR HU IE IT LI LT LU LV MT NL NO PL PT RO SE SI SK |
| **Estônia** | EUR | mesmos 32 |
| **EUA** | USD | só US |
| Canadá | CAD (e USD) | CA / US+CA |
| Reino Unido | GBP | GB, GI |
| Suíça, Liechtenstein | CHF | CH, LI |
| Demais países da UE/EEE | EUR (exceto CZ→CZK, DK→DKK, HU→HUF, NO→NOK, PL→PLN, RO→RON, SE→SEK) | idem a moeda |
| AU, HK, IN, JP, MY, NZ, SG, TH, AE | moeda local | país |

**Liquidação em várias moedas** (até 18 moedas, sem conversão): disponível só para contas **AE, AU, CH, UE,
GB, HK, LI, NO, SG e US**. Portanto **Portugal, Estônia e EUA podem; Brasil e México não**. É preciso ativar
em Dashboard (liquidação) e cadastrar conta bancária na moeda; a Stripe cobra tarifa quando o dinheiro
liquida na moeda não principal, não no repasse. Tabela de tarifa e mínimo de repasse por moeda: carrega no
navegador, **não encontrado na doc** em texto.

**Taxa de conversão quando moeda cobrada ≠ liquidação:**
- Portugal e Estônia (cartão): **+2% "se for necessário converter a moeda"**; cartão EEE padrão 1,5% + €0,25,
  premium 2,8% + €0,25, Reino Unido 2,5% + €0,25, internacional 3,15% + €0,25
  (https://stripe.com/pt/pricing e https://stripe.com/ee/pricing, 06/12/2026).
- Brasil: a página de preços fala em +2% para cartão internacional; taxa de **câmbio** em si **não encontrado
  na doc** (e a conta BR recusa operação com conversão, seção 1).
- EUA e México: a página de preços abriu a do Brasil nessa consulta: **não encontrado na doc**. Conferir a
  página de preços com IP desses países.
- Taxa de câmbio aplicada (spread sobre a cotação): **não encontrado na doc**; consulte
  https://stripe.com/pricing.

---

## 5. Formas de pagamento locais por país do comprador

Fonte geral: https://docs.stripe.com/payments/payment-methods/payment-method-support (tabela "Country and
currency support") + a página de cada forma (consulta 06/12/2026). "País da conta" = onde a conta Stripe
precisa estar. **Todas aparecem em Dashboard → Configurações → Formas de pagamento** (checkout hospedado
escolhe sozinho as relevantes; Payment Element/API pede habilitar). Nenhuma exige contrato à parte, salvo as
marcadas.

| Comprador em | Forma | Moeda | Conta Stripe precisa estar em | Painel / observação |
|---|---|---|---|---|
| **México** | **OXXO** (voucher em loja) | MXN, 10 a 10.000 | Página do OXXO: **CA, MX, SG, US**. Tabela geral: só MX. Contas PT, EE e BR **não** estão | Ativar no painel. Acesso provisório imediato. Liquida em até 4 dias úteis (T+4). Aceita cobrança internacional (conta fora do MX) segundo a página |
| **México** | **Transferência bancária (MXN)** | MXN | **só MX** | Ativar no painel. "Pagamentos internacionais: não aceito". **SPEI não é citado pelo nome** em nenhuma página que li: não encontrado na doc |
| **Brasil** | **Pix** | BRL, mín. R$ 0,50, máx. padrão ≈ US$ 3.000 | **Não exige conta BR.** Página do Pix lista 36 países: BR, CA, US, AU, SG, e toda a Europa que inclui **PT e EE**. A tabela geral diz "BR (apenas convite), US": **as duas páginas divergem** | Ativar no painel; elegibilidade aparece lá. Liquida na moeda da conta (BR→BRL, EUA→USD, PT/EE→EUR). Proibidos: cripto, apostas, farmácia, bares, medicamentos, serviços médicos e outros MCCs. Aceita recorrência (Pix Automático) |
| **Brasil** | **Boleto** | BRL, R$ 5,00 a 49.999,99 | **só BR** | Ativar no painel. T+2. Só doméstico |
| **Portugal** | **Multibanco** | EUR, 0,50 a 99.999 | AT BE BG CH CY CZ DE DK **EE** ES FI FR GB GI GR HR HU IE IT LI LT LU LV MT NL NO PL **PT** RO SE SI SK **US**. **Não** BR nem MX | Ativar no painel. Aceita cobrança internacional. Reembolso até 456 dias |
| **Portugal** | **MB WAY** | EUR, 0,50 a 5.000 | 40 países, entre eles **PT, EE, US, MX**. **Não** BR | Ativar no painel (capability `mb_way_payments` no Connect). Aceita cobrança internacional |
| **França** | **Cartes Bancaires** (rede de cartão local) | EUR | Cartão comum: nenhuma ativação | Mais de 95% são co-badge Visa/Mastercard; se a conta não é francesa, precisa processar um pagamento de cartão CB elegível antes de a rede ficar plena. Cobrança máx. 10 dígitos |
| **França, Espanha, Itália** | **Cartão, Apple Pay, Google Pay, Link, PayPal, SEPA débito, Klarna** | EUR (Klarna também outras) | Varia, ver seção 6 e a tabela geral | Klarna: comprador em FR, mas **não** ES nem IT na tabela geral |
| **Espanha** | **Bizum** | EUR, 0,50 a 5.000 | 28 países, entre eles **PT, US**. **Não EE, BR nem MX** | "Acesso com aprovação" da Stripe. Aceita cobrança internacional |
| **Itália** | **Satispay** | EUR, 0,50 a 999.999,99 | 37 países, entre eles **PT, EE, US**. **Não BR nem MX** | Acesso provisório imediato. Aceita cobrança internacional |
| **Argentina** | nenhuma encontrada | | | **Não encontrado na doc**: nenhuma forma local nativa. Só cartão (ARS aceito como moeda de cobrança, mas conta nunca liquida em ARS) |
| **Colômbia** | nenhuma encontrada | | | Idem. COP aceito em cartão (máx. 10 dígitos). PSE/Nequi/Bre-B: **não encontrado na doc** |
| **Chile** | nenhuma encontrada | | | Idem. CLP é zero-decimal |
| **Peru** | nenhuma encontrada | | | Idem (PEN em cartão) |
| **Equador** | nenhuma encontrada | | | Idem. Dolarizado: cobrar em USD |

Notas:
- Pix e OXXO têm página própria com lista de países de conta **mais larga** que a tabela geral. Na dúvida,
  vale a tela Formas de pagamento do painel da conta real (ela mostra o que aquela conta pode ligar).
- Link (checkout acelerado): conta BR **não** está nos países habilitados; PT, EE, US e MX estão.

---

## 6. Apple Pay, Google Pay e PayPal via Stripe

| Forma | Países da conta | Compradores | Moedas | Ativação |
|---|---|---|---|---|
| **Apple Pay** | "Contas no mundo todo" (liquida em moeda local). Sem exclusão listada: BR, PT, EE, US, MX incluídos | Mundo todo (dispositivo Apple em país onde o Apple Pay existe). Recorrência na Índia "em breve" | Moedas de cobrança da conta (seção 3) | Checkout hospedado/Payment Links: sem configuração. Elements/Checkout incorporado: **registrar domínio** em Dashboard → Domínios de formas de pagamento |
| **Google Pay** | "Contas no mundo todo, **exceto Índia**" | Mundo todo, exceto Índia | Moedas de cobrança da conta | Ativar em Formas de pagamento + registrar domínio |
| **PayPal** | **30 países**: AT BE BG CH CY CZ DE DK **EE** ES FI FR GB GR HR IE IT LI LT LU LV MT NL NO PL **PT** RO SE SI SK. **Não** BR, MX, US | Mundo todo | Só 14: AUD CAD CHF CZK DKK EUR GBP HKD NOK NZD PLN SEK SGD USD. **Sem BRL, MXN, ARS, COP etc.** | Ativar no painel; reembolso até 180 dias |

Fontes: https://docs.stripe.com/apple-pay · https://docs.stripe.com/google-pay · https://docs.stripe.com/payments/paypal
(consulta 06/12/2026). A tabela geral lista Apple Pay/Google Pay só como "locais com suporte da Apple/Google".

---

## 7. O que isso muda pra nós

Contexto: o Checkout Global do Trackeador trata BRL, USD, EUR e moedas locais LATAM (ARS, MXN, COP etc.).

1. **Conta Stripe BR não serve para o Checkout Global.** Liquida só em BRL, sem liquidação multimoeda e com
   câmbio restrito (só cartão Visa/Mastercard emitido fora do Brasil escapa). Serve para vender em BRL no Brasil.
2. **Para USD e EUR**, a conta tem que estar em **EUA** (USD, liquidação multimoeda disponível) ou **PT/EE** (EUR,
   multimoeda disponível). Moeda cobrada diferente da de liquidação paga **+2%** de conversão em PT/EE.
3. **Moedas LATAM que a Stripe cobra em cartão** (mas converte para EUR/USD/BRL/MXN na liquidação):
   ARS, MXN, COP, CLP, PEN, UYU, BOB, PYG, CRC, DOP, GTQ, HNL, NIO, PAB (mais BRL, USD, EUR). **A Stripe NÃO
   cobre VES (Venezuela), CUP (Cuba) nem SVC (El Salvador, que usa USD).** Equador usa USD.
4. **Formas locais que exigem conta no país:** só **Boleto (conta BR)** e **transferência MXN (conta MX)**.
   OXXO aceita conta MX/US/CA/SG (não PT, EE, BR). Pix funciona de conta PT/EE/US segundo a página do Pix, mas
   a tabela geral diz o contrário: confirme no painel antes de prometer.
5. **Não há forma local Stripe para Argentina, Colômbia, Chile, Peru e Equador.** Nesses países só há cartão
   (e Apple/Google Pay), com conversão e cartão internacional caro. Para PSE, Nequi, Bre-B, Yape, Plin,
   transferência CLP e afins é preciso **outro gateway**. Pelas skills da casa, cobrem isso: **XPag** (SPEI/OXXO
   MXN, Nequi/Bre-B COP, transferência CLP, Pix), **Zenith** (OXXO, SPEI, PSE, Bre-B, Nequi, Yape, Plin em AR, CO,
   MX, PE) e **LeonaPay** (Pix, boleto, SPEI, OXXO, MB WAY, PSE, Nequi, Bre-B, Pago Móvil; BRL, ARS, CLP, COP,
   EUR, MXN, USD, VES). **Mercado Pago**: ver skill `mercadopago-checkout` (cobertura de país não está na doc da
   Stripe). **VES**: só LeonaPay (Pago Móvil) aparece nas skills.
6. **PayPal pela Stripe só com conta PT ou EE** (não BR, não US, não MX) e sem moedas LATAM.
7. **Portugal/Itália/Espanha:** MB WAY, Multibanco, Satispay e Bizum funcionam com conta PT (e, salvo Bizum e
   conta BR, também EE e US). Bizum precisa de aprovação da Stripe.
8. Taxa de aprovação de cartão por país do comprador (AR, CL, CO, PE, EC) e se vale cobrar em moeda local ou
   em USD: **não encontrado na doc**. Só dá para medir com venda real.
