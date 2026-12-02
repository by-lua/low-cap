# Checkout × bump × upsell — como cada checkout entrega e o que o Trackeador enxerga

Criado em 19/11/2026 (achado: venda Mercado Pago com bump aparecia no Trackeador só como o produto básico).
Fonte: código do Trackeador (`web/lib/checkout-presets.ts`, `web/lib/webhook-processing.ts`,
`docs/bump-upsell.md`, master) + o código dos nossos checkouts em `MODELOS/` e `OFERTAS/*/site/server/`.
**Lido no código, não provado em venda real**, salvo onde a coluna "Estado" diz "confirmado".

## Regra
Bump e upsell têm que sair SEPARADOS no tracker: cada um vira uma linha em `sale_items` com papel
(`principal` | `bump` | `upsell` | `downsell`) e valor próprio. A COMPRA continua sendo uma só
(`coalesce(order_id, transaction_id)`): bump e upsell nunca contam como venda extra. Faturamento soma as linhas.
Linha sem papel = `indefinido` = o painel `/bumps-upsells` pede classificação. Meta: zero `indefinido` em oferta nova.

Dois jeitos de o gateway entregar o item extra, e o preset tem que bater com o jeito:
- **A. Mesmo pagamento, vários itens** (um pedido, um aviso, array de itens) → o preset precisa de `items`
  (+ `item_product_name`, `item_amount`, papel). Sem isso o bump SOME dentro do total.
- **B. Pagamento separado por item** (um aviso por bump/upsell) → o preset precisa ligar o filho ao pai
  (`order_id`) e dizer o papel (`item_role` ou `is_order_bump`). Sem isso conta como venda a mais.

## Matriz por checkout (do código, 19/11/2026)

| Checkout | Como chega bump | Como chega upsell | O que o preset lê | Estado |
|---|---|---|---|---|
| Hotmart | B: transação própria com `order_bump.parent_purchase_transaction` | pedido novo; só a regra de continuação (mesma pessoa, ≤2h) liga | `is_order_bump` + `parent` → bump; sem parent = principal | OK (bump confirmado em produção). `is_order_bump:true` sem parent é o PRINCIPAL, não bump |
| Cakto | B: `purchase_approved` próprio com `parent_order` + `offer_type` | idem | `order_id=data.parent_order`, `item_role=data.offer_type` | OK |
| GGCheckout | A: `payment.products[]` com `type` main/orderbump/upsell/downsell | idem | `items=payment.products\|products`, `item_role=type`, `item_amount=price#cents` | OK no papel; `id`/`title`/`price` NÃO confirmados, conferir no 1º pedido com bump |
| Wiven | A: `orderItems[]` (0 = principal, 1+ = bump) | pedido novo; continuação ≤2h | `items=orderItems`, papel estrutural por posição | OK (migration 0325); se a soma não fecha com o total, grava só o item 0 |
| Mundpay | não confirmado | não confirmado | só `data.product` / `offers.0` (1 item) | **LACUNA:** sem `items`; bump entra como total de 1 produto. Pegar payload real com bump |
| Kirvano | não confirmado | não confirmado | só `products.0` | **LACUNA:** idem |
| Cooud | não documentado | não documentado | 1 produto | **LACUNA:** classificar produto à mão (`trackeador produtos papel`) |
| Mercado Pago (nosso premium) | A: itens extras da MESMA preferência = 1 pagamento | pagamento novo (preferência nova) | `product_id=external_reference`, `product_name=description`, **sem `items`** | **LACUNA (achada):** painel mostra só o básico. Ver `mercadopago-checkout` § Lacuna |
| Stripe (Checkout Global do Trackeador) | A: `metadata.cg_items` normalizado em `items` | pagamento novo | `items`, `item_role=r`, `item_amount=a` | OK, mas só para sessão criada pelo Checkout Global |
| Stripe/PayPal (nosso premium internacional) | A: `line_items` na Session; espelho `generic` com `items[{sku,name,role,amount}]` | PaymentIntent 1 clique (pagamento novo) | preset `generic` **não tem `items`/`item_role`** | **LACUNA:** o espelho manda os itens e o Trackeador ignora; vira 1 linha (o front) |
| Genérico / espelho de checkout próprio | o site declara | o site declara | `order_id`, `is_order_bump`, `is_upsell` na raiz; `items` só se a conexão mapear | só funciona se o site mandar esses campos E a conexão mapear `items` |

Upsell em qualquer gateway: nenhum gateway marca (Wiven `isUpsell` e Hotmart `is_funnel` vieram falsos em 100%).
O papel `upsell` nasce da regra de continuação (mesma conexão, mesma pessoa, ≤2h, produto diferente do principal).
Upsell que o NOSSO checkout controla pode declarar `is_upsell: true` + `order_id` do pai no espelho: faça isso.

## Contrato do checkout PREMIUM (próprio) — vale para MP, Stripe/PayPal e o que vier
1. **Item é dado de primeira classe:** o pedido guarda lista `items[]` = `{ sku, name, role, amount }` com
   `role` ∈ `front | bump | upsell | downsell` e `amount` em unidade maior da moeda (a soma tem que fechar com o
   total cobrado, senão o Trackeador descarta a decomposição).
2. **Bump (mesmo pagamento):** vai como item extra da preferência/Session E o espelho/webhook leva os itens
   (MP: gravar também `metadata.items` na preferência, pois o webhook do MP só traz o id e o Trackeador busca o
   pagamento; Stripe: `metadata.cg_items` ou espelho `generic` com `items`).
3. **Upsell/downsell (pagamento novo):** o espelho leva `order_id` = pedido PAI, `is_upsell: true` e o item
   com `role: upsell`. Nunca como venda solta sem pai.
4. **Conexão mapeia o que o site manda:** conexão nova de checkout próprio só está pronta quando o mapeamento
   tem `items`, `item_product_name`, `item_amount`, `item_role` (e `order_id`/`is_upsell`). O preset
   `generic` hoje não traz isso: conferir o mapeamento da conexão (`trackeador checkout sync <conexão>` só
   acrescenta chaves do preset). Preset corrigido no Trackeador = rodar `sync` nas conexões existentes.
5. **Pedido criado UMA vez, no clique** (regra do `checkout-premium`) continua valendo; os itens congelam ali.

## Prova (sem isso o checkout não está pronto)
Compra de teste com bump E upsell, no modo teste do gateway (nunca venda fabricada em conexão com CAPI ligada):
1. `trackeador --org <org> bumps --dashboard "<oferta>" --period 7d`: front, bump e upsell com valores próprios.
2. `trackeador --org <org> produtos papel`: nenhum produto da oferta em `indefinido`.
3. `trackeador --org <org> doctor`: sem alerta `bump_split_warning` e sem mapeamento defasado.
4. Receita total da venda = soma das linhas = valor cobrado.
Falhou um: o item é bug de preset/mapeamento, não da oferta. Corrigir o preset (skill `trackeador`), nunca remendar a oferta.

## Pendências de código (Trackeador, repo `trackeador-mvp`) — ainda abertas
- Preset `mercadopago`: `items: additional_info.items` (confirmar no pagamento real; senão `metadata.items`).
- Preset `generic`: `items`, `item_product_name=name`, `item_amount=amount`, `item_role=role`, `item_external_id=sku`.
- Mundpay, Kirvano, Cooud: capturar payload real de pedido com bump e mapear (não inventar campo).
- Migration de backfill para conexões existentes (como a 0325/0327) + `sync`.
