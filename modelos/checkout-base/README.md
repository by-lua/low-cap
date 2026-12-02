# checkout-base — modelo oficial do checkout premium (padrão da casa)

Cópia fiel do padrão da casa (CSS e fontes originais) com os ajustes da pessoa. Qualquer checkout
premium novo parte daqui; a implementação em React segue o mesmo visual.

## Padrão aprovado 26/11/2026 (obrigatório)

Implementado neste modelo — detalhe em `checkout-premium/references/PADRAO-CG-APROVADO.md`:

1. Seletor de país com bandeiras + busca (ES/MX/AR/CO/CL/PE/UY/PY/BO/EC — mercado hispânico).
2. Formas de pagamento em blocos lado a lado; ao escolher Cartão, o formulário aparece logo abaixo
   (número, nome, validade, CVV, parcelas), sempre no **elemento seguro do gateway** (Stripe
   Split Card Elements). Sem `window.STRIPE_PK`, o modelo mostra um marcador tracejado — nunca um
   input falso de cartão.
3. Forma padrão do país já marcada ao carregar (Cartão, aberto). Trocar de país troca o padrão e a
   moeda (EUR, MXN, ARS, COP, CLP, PEN, UYU, PYG, BOB, USD).
4. Nome, e-mail e telefone no começo; telefone `[bandeira + DDI] | [número]` acompanhando o país.
5. Formas e textos mudam com o país (métodos locais: MX mostra OXXO e SPEI; AR mostra Mercado Pago).

## Atenção

- O modelo ainda traz a **barra de timer** (`#timer`, 10 min) de versões antigas. Regra da casa
  (20/11/2026): checkout novo nasce **sem** contador — remover o bloco HTML + JS salvo pedido
  explícito da pessoa.
- Prova social e nomes são exemplos; trocar pelos reais do projeto.
- Sem marca, CNPJ, e-mail, telefone, domínio, ID de pixel ou credencial: só placeholder.

## Prévia

Abra `index.html` no navegador. Troque o país pelo seletor para ver moeda, métodos e telefone mudando.
