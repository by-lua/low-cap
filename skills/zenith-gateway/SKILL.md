---
name: zenith-gateway
description: Integra, avalia ou opera a Zenith (Zenith Pay/World/Global, api.zenithworld.com.br) — gateway com CNPJ brasileiro que cobra métodos locais por API em AR, CO, MX, PE, PH e IN (hoje na conta: OXXO, SPEI, PSE, Bre-B, Nequi, Yape, Plin, transferência, UPI, GCash, Maya; sem cartão, sem MB WAY/Portugal, sem sandbox). Cobre Payments API, Elements, webhook assinado, erros, taxa 7,99% + R$5 com reserva e D+30, riscos, painel seller e a ligação no Checkout Global (cg gateway criar zenith, cg pagamento definir). Use quando o pedido citar Zenith, zenithworld, Zenith Elements ou comparar gateway para vender low ticket fora do Brasil.
---

# Zenith — gateway global com CNPJ brasileiro

Levantamento feito em 08/09/2026 e **relido em 06/12/2026** (painel logado + `GET /integrations/payment-methods`). Números conferidos direto no painel e na doc oficial, não em material de venda. Conta, e-mail, perfil de navegador e variáveis desta máquina: `LOW-TICKET/_memoria/contas-e-codigos.md` → seção "Zenith". **Onde esta página e a seção "ATUALIZAÇÃO 06/12/2026" divergirem, vale a atualização.**

## Leia isto antes de integrar

A Zenith resolve um problema real: **método de pagamento local em 7 países com CNPJ brasileiro** — coisa que Stripe com sede BR não faz (Stripe BR só habilita boleto e Pix, e só para comprador brasileiro).

O preço disso é alto e mal documentado. Antes de escrever qualquer linha de código, leia `references/RISCOS.md`. Se a decisão de usar a Zenith ainda não foi tomada, a decisão vem primeiro; a integração depois.

## Mapa rápido

| Preciso de… | Vá para |
|---|---|
| Autenticar, escopos, rate limit | `references/authentication.txt` |
| Primeiro checkout ponta a ponta | `references/quickstart.txt` |
| Contrato completo da API | `references/payments-api.txt` |
| SDK embutido no meu site | `references/elements.txt` |
| Métodos por país e campos exigidos | `references/payment-methods.txt` |
| Confirmar pedido com segurança | `references/webhooks.txt` |
| Tratar erro e não duplicar cobrança | `references/errors.txt` |
| Checklist antes de produção | `references/go-live.txt` |
| **Montar checkout próprio (e o que está trancado)** | **`references/checkout-proprio.md`** |
| **Integração real ponta a ponta (CoDi/MX, com deploy)** | **`(referência não incluída no pacote público)`** |
| Um país específico | `references/countries-{ar,br,co,in,mx,pe,ph}.txt` |
| Taxas, prazos, risco da empresa | `references/RISCOS.md` |
| Entrar no painel | seção "Acesso" abaixo |

## Acesso ao painel

Use o perfil de navegador persistente da Zenith, já logado (sessão sobrevive a reboot): nome, porta, variáveis de login e
2FA em `_memoria` (seção "Zenith"). Sempre pela variável de credencial, nunca literal.

**Login tem 2FA TOTP**: o fluxo automatizável vai até a tela do autenticador; o código de 6 dígitos precisa do humano. O Turnstile
da Cloudflare valida sozinho no perfil persistente (não trate como bloqueio) e **falha no Chromium empacotado** do `agent-browser`
(`Falha no Turnstile (600010)`; não é senha errada). Ordem: abrir `/login` → e-mail e senha → esperar o Turnstile virar "Sucesso!"
→ Entrar → pedir o TOTP.

**Rotas reais do painel** (conferidas no menu em 08/09/2026 — a doc da Zenith cita caminhos que dão 404):

| Tela | Rota |
|---|---|
| Dashboard | `/dashboard` |
| Vendas | `/transactions` |
| Produtos | `/infoprodutos` |
| Checkout Builder | `/checkouts` |
| API Sales PIX | `/api-sales` |
| Chaves de API | `/api-credentials` |
| **Integrações Zenith** (developer products, credencial da Payments API) | **`/integracoes-zenith`** |
| Integrações (conta de recebimento, canais) | `/integracoes` |
| Webhooks | `/webhooks` |
| Clientes | `/clients` |
| Financeiro · Saques · Taxas · KYC | `/financeiro`, `/saques`, `/minhas-taxas`, `/kyc` |

`/produtos` e `/checkout` **não existem** — retornam 404.

`/integracoes-zenith` é a tela mais importante para integrar, e **vem trancada**: antes da liberação ela retorna 404 e nem aparece no menu lateral. Nesta conta foi preciso **falar com o suporte** para liberar (feito em 08/09/2026); só então a rota passou a responder e o item "Integrações Zenith" surgiu no menu.

Se ela der 404 numa conta nova, isso não é bug nem URL errada — é o produto Payments API ainda não liberado. Abra chamado no "Atendimento Zenith" pedindo acesso às Integrações Zenith / Payments API. Não conclua que a rota não existe.

## API em 6 linhas

Base: `https://api.zenithworld.com.br`

```
X-API-Key: zp_pub_...      # identifica a credencial
X-API-Secret: zp_sec_...   # prova que veio do teu servidor — só backend, HTTPS
```

| Endpoint | Faz |
|---|---|
| `GET /integrations/payment-methods` | métodos liberados + campos exigidos em runtime |
| `POST /integrations/checkouts` | cria o checkout (exige `Idempotency-Key`) |
| `GET /integrations/checkouts/:id` | estado atual |
| `POST /integrations/checkouts/:id/refresh` | força consulta à rota financeira |
| `POST /integrations/checkouts/:id/cancel` | cancela |
| `POST /elements/sessions` | sessão efêmera do SDK embutido |
| `POST /integrations/webhooks/endpoints` | registra endpoint de webhook |

Escopos: `CHECKOUT_CREATE`, `CHECKOUT_READ`, `WEBHOOKS_READ`, `WEBHOOKS_WRITE`. Crie credencial com o mínimo necessário.

Rate limit: 300/min por credencial, 1200/min em leitura de checkout, 60/min em `POST /elements/sessions`. Em 429, respeite `Retry-After` e os headers `RateLimit-*`.

## As cinco regras que quebram integração

**1. Nunca fixe a lista de métodos no código.** Consulte `GET /integrations/payment-methods` e renderize o que voltar — `code`, `customerFields`, `requiredPayloadFields`, `amountLimits`. Cada método pede campos diferentes; supor que nome e e-mail bastam gera `PAYMENT_PAYLOAD_FIELDS_REQUIRED`. Se dois roteamentos internos empatarem, o método **some de `items` e aparece em `conflicts`** — não escolha rota na mão.

**2. `Idempotency-Key` é por intenção lógica, não por chamada de rede.** UUID/ULID gerado uma vez e persistido. Retry técnico mantém chave e payload idênticos. Pedido novo, chave nova. Mesma chave com payload diferente → `409 IDEMPOTENCY_KEY_CONFLICT`. Chave constante para todos os pedidos é bug garantido.

**3. `amount` é inteiro na menor unidade.** `10990` = MXN 109,90. Errar isso cobra 100× a mais.

**4. Só o webhook assinado confirma pedido.** Evento do navegador e polling servem para atualizar tela. Valide HMAC SHA-256 de `timestamp + "." + rawBody` com o **corpo bruto**, rejeite timestamp com mais de 300s, compare em tempo constante, e guarde `X-Zenith-Event-Id` com restrição única. Responda 2xx só depois de persistir.

**5. Dados fictícios bloqueiam a conta.** `customerName` precisa de nome e sobrenome reais; e-mail temporário ou de teste é recusado (`CUSTOMER_EMAIL_INVALID`, `CUSTOMER_NAME_INVALID`). A doc avisa que uso reiterado leva a **bloqueio permanente após análise de conformidade**.

## nextAction — o que renderizar

```js
if (result.nextAction?.instructions) renderBuyerInstructions(result.nextAction.instructions);

switch (result.nextAction?.type) {
  case "redirect":      window.location.assign(result.nextAction.url); break;
  case "qr_code":       renderQrCode(result.nextAction.code); break;
  case "voucher":       renderVoucher(result.nextAction.code); break;
  case "bank_transfer": renderBankTransfer(result.nextAction.details); break;
  case "app_approval":  renderAppApproval(result.nextAction.app); break;
}
```

Em MX, CO e PE vem `instructions` com `locale`, `title` e `steps` prontos — renderize junto, é aditivo e não altera o pagamento.

`nextAction.url` é opaco e sensível: envie exatamente como veio. Nada de scraping, iframe, reverse proxy ou rehospedagem. GCash e Maya expiram em 1440 min — use `nextAction.presentation.expiresAt` como verdade, não calcule.

Estados públicos: `pending`, `authorized`, `succeeded`, `failed`, `canceled`, `refunded`.

## Zenith Elements (SDK embutido)

Backend cria a sessão; o navegador recebe só `elementSessionId`, `clientToken` efêmero e `elementUrl`. A secret nunca cruza essa fronteira.

- Sessão inicial expira em **15 minutos**
- `origin` precisa ser HTTPS e bater **exatamente** com uma origem autorizada no painel (`ORIGIN_NOT_ALLOWED`)
- `referenceId` fica vinculado — reusar com valor/moeda/país/ambiente/origem diferentes dá `409 ELEMENT_REFERENCE_BINDING_CONFLICT`
- Contexto serializado (metadata + appearance) até **24.000 bytes**
- `element.confirm()` gerencia a chave interna; essa chave **não** é a `Idempotency-Key` da Payments API

## Criar a credencial: o botão vem desabilitado por 2FA

Em `/integracoes-zenith`, "Criar nova chave" aparece **desabilitado**, com o
cabeçalho dizendo "Configuração pendente / Conclua os itens indicados abaixo" e
**nenhum item marcado como pendente** — sem tooltip, sem `title`, sem texto
explicativo. Selecionar o produto, o país e o método não destrava.

O que destrava é **2FA**: ao abrir a tela logado, o painel pede um código de 6
dígitos do autenticador ("AÇÃO PROTEGIDA — Confirmação de segurança"), válido
por cinco minutos e só para esse tipo de ação. Confirmado o código, o botão
libera e o par sai na hora. Não é bloqueio de conta e não precisa de chamado.

A secret aparece **uma única vez**. Capture direto para o `.env`.

## Sandbox não existe por padrão

`environment: "sandbox"` responde:

```
HTTP 403  {"code":"ENVIRONMENT_NOT_ALLOWED",
           "message":"Environment is not allowed for this product"}
```

Verificado em 09/09/2026 para MX/MXN (referência do chamado de suporte em `_memoria`) e **de novo em 06/12/2026** (o ensaio do Checkout Global nunca cobra pela Zenith). O
seletor de "País, moeda e ambiente" do painel também só lista entradas
`production:*` nos seis países — o "Sandbox" que aparece no card do produto é
rótulo estático, não ambiente disponível.

Consequência: **a primeira cobrança tem que ser com dinheiro real**. Liberar
sandbox exige chamado no suporte, com essa referência.

## Credencial: onde ela realmente sai

**`/integracoes-zenith`** — tela "Integrações Zenith / DEVELOPER PRODUCTS". É ali que se cria o par `zp_pub_…` / `zp_sec_…` da Payments API, botão **"Criar nova chave"**. A secret aparece **uma única vez**, logo após a criação.

Três telas diferentes emitem coisas diferentes — não confunda:

| Tela | Emite | Serve para |
|---|---|---|
| `/integracoes-zenith` | Credencial **Payments API** (`zp_pub`/`zp_sec`) | Todo método local, todos os países |
| `/api-credentials` | Chave **API Sales PIX**, escopos fixos | Só `POST /api-sales/pix`, só BRL |
| `/integracoes` | Nada — conecta parceiro (ZapData) ou canal de recebimento | Terceiro cria checkouts por você |

A mesma tela mostra os produtos liberados (`Zenith Payments API`, `Zenith Elements`, cada um com Sandbox e Produção) e o **routing real da conta**. Leia o routing ali antes de prometer método para alguém: ele é bem menor que o catálogo da doc.

### O bloco Stripe em `/integracoes` não é pré-requisito

A tela `/integracoes` mostra "Perfil interno do Connect" com uma lista de pendências em maiúsculas (`MCC_REQUIRED`, `BUSINESS_ADDRESS_REQUIRED`, `BANK_ACCOUNT_COLLECTION_REQUIRED`, `STRIPE_TOS_ACCEPTANCE_REQUIRED`…), conta bancária "não configurada" e aceite Stripe "pendente".

**Isso não bloqueia nada.** O rodapé do próprio bloco diz: *"Esse bloco só prepara o modo novo. O fluxo atual de pagamento permanece igual."* — e o suporte da Zenith confirmou que não precisa preencher. É preparação de uma migração interna deles para Stripe Connect, não requisito para cobrar.

Mesma tela também exibe canais (Canal A–E, PagSeguro International, Movantis) e status como `TEST` / `PENDENTE`. Não leia esses rótulos como impedimento sem confirmar com o suporte: a nomenclatura é interna e engana.

## ATUALIZAÇÃO 06/12/2026 — releitura do painel e da API (vale mais que a tabela de setembro abaixo)

Lido com a sessão logada do perfil `zenith`, em `/integracoes-zenith` (produto "Payments API", 1 credencial ativa) e conferido por `GET /integrations/payment-methods` (só leitura). O painel mostra "6 contextos liberados" e a API concorda:

| País | Moeda | Formas e limites reais (menor → maior, moeda local) |
|---|---|---|
| Argentina | ARS | transferência CVU 0,01 – 20.000.000 |
| Colômbia | COP | PSE, Bre-B/Llave, Nequi: 10.000 – 20.000.000 |
| Índia | INR | UPI 200 – 50.000 |
| México | MXN | **OXXO 0,01 – 1.000** (teto baixo!), **SPEI** 0,01 – 20.000.000. **CoDi NÃO aparece** nesta conta |
| Peru | PEN | transferência, Yape, Plin, dinheiro: 0,01 – 20.000.000 |
| Filipinas | PHP | GCash, Maya: 300 – 50.000 |

- **Europa/Portugal/MB WAY: NÃO liberado.** A tela de login anuncia "Europa e Reino Unido", mas o routing da conta não tem nenhum contexto europeu, e a API devolve lista vazia para PT, ES, FR, DE, IT, IE, NL (EUR), GB (GBP) e BR (BRL). Para ter MB WAY seria preciso pedir liberação ao suporte da Zenith; hoje não existe.
- OXXO com teto de MX$ 1.000: venda maior não passa; o catálogo em tempo real (`amountLimits`) é a fonte, nunca o código.
- SPEI exige RFC, data e país de nascimento do comprador (a tela do Checkout Global ainda não coleta, por isso ficou de fora da integração).
- Integração no Checkout Global feita em 06/12/2026 (item 148): gateway `zenith`, colunas `zenith_api_key`/`zenith_api_secret_enc`, webhook `/api/webhooks/cg/zenith/<conta>` (HMAC de `timestamp.corpo`, 300 s), sem sandbox no ensaio, nenhuma forma ligada sozinha. Código: `web/lib/cg-payment-zenith.ts`.

## O que mudou entre 08/09 e 06/12/2026 no routing (fato, lido nas duas datas)

A tabela de 06/12 acima substitui a de 08/09. Diferenças e o que continua valendo:

- **CoDi (MX) apareceu em 08/09 e não aparece em 06/12.** Uma integração de CoDi chegou a rodar em produção em 09/09 (receita em
  `(referência não incluída no pacote público)`, que descreve o estado de setembro). O motivo da saída não foi investigado: **hipótese**
  (liberação retirada ou conta diferente), a confirmar com o suporte antes de prometer CoDi.
- **Continua valendo:** cartão **não existe** em nenhum dos seis contextos (a doc chama de "cobertura global condicionada à
  conta"; a condição não foi atendida); **Brasil não está na Payments API** (PIX sai pela rota separada `/api-sales/pix`, só BRL);
  Argentina só **transferência por CVU** (sem Mercado Pago, QR interoperável ou DEBIN); México sem PayCash nem PayNet.
- **Mínimos reais** (confirmados por `GET /integrations/payment-methods`): COP 10.000 (≈ US$2,50), INR 200 (≈ US$2,40), PHP 300
  (≈ US$5,40); MX/AR/PE 0,01. **OXXO tem teto de MX$ 1.000** (venda maior não passa). Um produto de US$ 1 não passa em CO/IN/PH.
  O catálogo em tempo real (`amountLimits`) é a fonte, nunca o código.

## Cobertura por país (catálogo da doc — não é o que a conta tem)


| País | Métodos | Observação |
|---|---|---|
| BR | PIX, boleto | |
| MX | SPEI, OXXO, PayCash, PayNet, CoDi | SPEI exige RFC, data e país de nascimento; CoDi é QR |
| CO | PSE, Nequi | Nequi: 10 dígitos começando por 3 |
| PE | Yape, Plin, bank-transfer, cash | aliases do mesmo checkout agregado, sempre `redirect` |
| AR | QR interoperável, Mercado Pago, DEBIN, bank-transfer (CVU/CBU) | `mercado-pago` devolve QR + instruções de transferência |
| PH | GCash, Maya | link de 24h, fica `pending` até webhook |
| IN | UPI | INR 200 a 50.000, rúpias inteiras |

## Taxas reais da conta (confirmadas pelo suporte, 08/09/2026; sem reconferência desde então)

**Métodos locais** (PIX, boleto, SPEI, OXXO, PSE, Nequi, Yape, Plin, GCash, Maya, UPI) — **todos os países, mesma taxa**:

| | |
|---|---|
| Taxa por transação | **7,99% + R$ 5,00** |
| Fundo de reserva | **10%, retido 90 dias** |
| Liquidação padrão | **D+30** |
| Tarifa de saque | R$ 10,00 por solicitação |
| Antecipação para **D+3** | **+4,5%** sobre o valor antecipado |
| Saque em USDT | **3% sobre o montante total** |

**Cartão de crédito** roda em tabela diferente e pior (do painel `/minhas-taxas`): 8,99% + R$ 5,00, reserva 15%, repasse 180 dias, e mais 2% de câmbio quando internacional. Antecipação de cartão 2,50%.

Isso desfaz a contradição antiga do painel: os 90/180 dias eram cartão, o D+30 é método local.

**O fixo de R$ 5,00 é o que mata low ticket:**

| Venda | Custo | % |
|---|---|---|
| R$ 17,90 | R$ 6,43 | **35,9%** |
| R$ 27,90 | R$ 7,23 | 25,9% |
| US$ 10 | R$ 9,07 | 17,8% |
| US$ 14 | R$ 10,69 | 15,0% |
| US$ 30 | R$ 16,20 | 11,3% |

Só fica saudável acima de ~US$ 30. Cálculo completo por ticket em `references/RISCOS.md`.

Para o cálculo completo por ticket e a comparação com Stripe e Cartpanda, veja `references/RISCOS.md`.

## Cartão: onde aparece, onde NÃO (3 produtos de checkout, confirmado 09/09/2026)

A conta tem 3 formas de gerar checkout — **cartão só existe numa delas, e só pra BR**:

| Produto | Rota | Tem cartão? | Cobertura |
|---|---|---|---|
| **Checkout Builder** | `/checkouts` | **Sim, só BR** (parcelas 1x-12x) — preview mostra métodos BR fixo, produção renderiza routing real do país (CO mostra PSE/Nequi/Bre-B, sem cartão) | visual, hospedado, tem order bump |
| **API Sales PIX** | `/api-sales` | Não — é PIX/BRL only | `POST /api-sales/pix`, chave separada de `/api-credentials` |
| **Zenith Elements / Payments API** | `/integracoes-zenith` | Não — renderiza o routing real da conta (0 cartão internacional) | SDK embutido ou checkout próprio, todos os países |

**Veredicto:** pra vender fora do Brasil com cartão, a Zenith não serve com esta conta — nenhum dos 3 produtos libera. Se precisar de cartão internacional, é outro gateway (Stripe não cobre método local BR-CNPJ fora do Brasil de qualquer forma — ver `references/RISCOS.md`).

## Zenith no Checkout Global (item 148, PR #924 mergeado em 06/12/2026 12:43 UTC)

Fonte: README do repo `trackeador-mvp` (`docs/gateways/zenith/`), código `web/lib/cg-payment-zenith.ts` e relatório da tarefa 148.
**Estado em 06/12/2026 12:54 UTC:** código mergeado; a migration `0470_cg_zenith_gateway.sql` **ainda não aparecia no banco de
produção** (deploy em curso: reconferir antes de usar). Nenhum pedido Zenith (teste ou real) existe em produção. Nenhuma forma ligada.

Comandos (`trackeador --org <org> …`, CLI 1.65.0 ou mais novo):
```
cg conta guia zenith                                   # o que habilitar na Zenith
cg gateway criar zenith --nome "<conta>"
cg gateway credencial "<conta>" --secret-env VAR [--webhook-secret-env VAR2] ...   # zp_pub + zp_sec + senha do webhook; flags exatos em `cg help`; segredo NUNCA por argumento
cg gateway metodos "<conta>"                           # só SINCRONIZA o catálogo; não liga forma
cg pagamento definir MX oxxo --cadeia "<conta>"        # liga; depois: cg pagamento simular
cg gateway manutencao "<conta>" oxxo ligar --motivo "..." [--pais MX]
```
- **A senha do webhook é escolhida por nós** (a Zenith não a gera): a MESMA senha vai na conta de recebimento daqui e no cadastro de
  webhook do painel da Zenith, com a URL que o `cg conta guia zenith` mostra; sem isso a venda nunca é confirmada.
- Colunas `zenith_api_key` (pública) e `zenith_api_secret_enc` (cifrada); webhook `/api/webhooks/cg/zenith/<conta>` no host do
  PAINEL: HMAC SHA-256 de `timestamp.corpo`, janela de 300 s, e o valor e a moeda são conferidos por `GET` antes de pagar.
- Valor em **menor unidade ×100 em todas as moedas**; `Idempotency-Key` = chave do pedido (1 retry técnico com a mesma chave e
  corpo); nome **e sobrenome** reais obrigatórios; campos exigidos vêm do catálogo em tempo real.
- Formas que o adaptador cobra: OXXO, CoDi, PSE, Bre-B, Nequi, transferência (AR e PE), Yape, Plin, dinheiro (PE), UPI, GCash, Maya.
  **SPEI ficou de fora** (a Zenith exige RFC, data e país de nascimento e a tela do comprador não coleta a data).
- As `instructions` que a Zenith devolve são texto de programador: a tela usa instruções próprias por forma. `nextAction`: OXXO
  `voucher`; transferência `bank_transfer`; CoDi `qr_code` (o `code` é JSON, não copia-e-cola); PSE/Yape/Plin/UPI/Bre-B/dinheiro
  `redirect` (link exato, nunca reescrever); GCash/Maya `redirect` com expiração em 24 h (`presentation.expiresAt`); Nequi
  `app_approval`.
- **Sem sandbox:** o primeiro teste real é decisão da pessoa (e dinheiro real). **Estorno por API não existe**: devolução só no
  painel da Zenith. Cancelamento: `POST /api/cg/payment-orders/<token>/cancel`.
- Recebíveis: `web/lib/receivables-zenith.ts` existe como módulo puro, **ainda não ligado à tela**.

Erros da API que importam (doc `references/errors.txt`): `PAYMENT_PAYLOAD_FIELDS_REQUIRED` (faltou campo do método: leia
`requiredPayloadFields`), `CUSTOMER_NAME_INVALID`/`CUSTOMER_EMAIL_INVALID` (dado fictício: uso repetido leva a bloqueio),
`PAYMENT_AMOUNT_BELOW_MINIMUM`/`ABOVE_MAXIMUM` (limite do catálogo), `PAYMENT_METHOD_NOT_AVAILABLE`/`PAYMENT_ROUTE_NOT_PUBLIC`
(forma fora do routing da conta), `IDEMPOTENCY_KEY_CONFLICT` (409: mesma chave, corpo diferente), `ENVIRONMENT_NOT_ALLOWED` (403:
sandbox), `API_RATE_LIMIT_EXCEEDED` (429). Nenhum desses apareceu ainda em pedido real (não há pedido).

## Varredura de TODAS as formas em produção — item 198 (07/12/2026, só gerar e cancelar, nada pago)

Dados de teste próprios (empresa), uma cobrança por forma, `POST /integrations/checkouts/:id/cancel` em seguida. Sem sandbox na Zenith. Fato datado; reconfira antes de ligar.

| País | Forma (código) | Mín–máx (moeda local) | Resultado |
|---|---|---|---|
| AR | bank-transfer (CVU) | 0,01–20.000.000 ARS | **gerou** (`bank_transfer`: bankName, beneficiary, accountNumber, reference) |
| MX | oxxo | 0,01–1.000 MXN | **gerou** (`voucher`, referência em `code`) |
| MX | spei | 0,01–20.000.000 MXN | **gerou** (`bank_transfer`: bankName, clabe); NÃO exigiu RFC/nascimento em 07/12 |
| MX | codi | — | **não oferece** (fora do catálogo da conta) |
| CO | pse, bre-b-llave, nequi | 10.000–20.000.000 COP | **falhou** `422 PAYMENT_DATA_INVALID` com qualquer valor, e-mail, documento ou telefone |
| PE | bank-transfer, yape, plin, cash | 0,01–20.000.000 PEN | **falhou** `422 PAYMENT_DATA_INVALID` (igual CO) |
| IN | upi | 200–50.000 INR | **gerou** (`redirect`) |
| PH | gcash, maya | 300–50.000 PHP | **falhou** `424 PAYMENT_METHOD_UNAVAILABLE` |
| BR | — | — | **não oferece** (catálogo vazio) |

- 422 de CO/PE é recusa do PROVEDOR da rota, não do nosso corpo (corpo mínimo da doc e corpo completo dão o mesmo erro; MX/AR/IN passam com o mesmo código). A resposta traz `support_reference` (ZEN-…): abra chamado na Zenith com esses códigos; o app agora grava o `support_reference` no pedido. **Parar de tentar depois de 2–3 variações**: uso reiterado com dado fictício pode bloquear a conta.
- No Trackeador: CO (PSE/Nequi/Bre-B) da Zenith ficou marcada "em manutenção" na org do projeto até a Zenith corrigir; nada de CO/PE/PH da Zenith em cadeia.
- A Zenith cancelou o checkout (`checkout=canceled`); o pagamento no provedor continua `pending` (voucher/CLABE gerados não foram pagos).

## Zenith × Stripe para MB WAY e Portugal (pesquisa do item 146, 06/12/2026)

- **Nenhuma das duas atende MB WAY a empresa só do Brasil.** Stripe: lista oficial de 40 países de conta que aceitam MB WAY **não
  inclui o Brasil** (EUA e Estônia incluídos). Zenith: a API devolve lista vazia para PT, ES, FR, DE, IT, IE, NL, GB e BR;
  a tela de login anuncia "Europa e Reino Unido", mas o routing da conta não tem contexto europeu. **Fato.**
- Se a Zenith liberaria Europa a pedido é **hipótese não testada**: ninguém perguntou ao suporte.
- Custo de referência (publicado, não medido nesta conta): Stripe Portugal 1,5% + €0,25 (+1,5% internacional, +2% se houver
  conversão), limites MB WAY €0,50–€5.000, sem reserva. Zenith: 7,99% + R$ 5,00 em método local, reserva 10% por 90 dias, D+30
  (ver tabela acima). Medido na <ORGANIZAÇÃO> (item 136): Stripe de conta brasileira ≈ 6,0% + €0,06 por venda em cartão.
- Esoterismo/nicho é risco de análise em qualquer uma (Stripe lista "psychic services and fortune tellers" como restrito; Paddle
  proíbe). Caminhos para MB WAY (empresa em Delaware via Stripe Oferta Exemplo I, empresa na Estônia, ou perguntar a ifthenpay/Eupago/SIBS/
  Adyen/Nuvei): `_orquestracao/tarefas/146-mbway/RELATORIO.md`; **a pessoa ainda não escolheu**.

## Antes de recomendar a Zenith para alguém

Pergunte o país-alvo e o meio de pagamento real do público:

- **Público paga no cartão** → Stripe entrega ~91% líquido em D+5, sem reserva. Zenith perde feio.
- **Público paga em OXXO/SPEI/Yape/Nequi/GCash/UPI** → Stripe com CNPJ brasileiro simplesmente não atende. Aí a Zenith é uma das poucas saídas — mas compare antes com gateway local do país-alvo.
- **Precisa receber em 2 dias** → nenhuma das duas; ver Cartpanda em `references/RISCOS.md`.


## Padrão de checkout da casa (regra de 10/11/2026) — vale neste gateway
- **Timer:** 10 min, regressivo, **reinicia em 10:00 sempre que a pessoa entra de novo/recarrega** (sem prazo fixo, sem memória). Texto: "Discount available for a limited time only" traduzido pro idioma do mercado. Configure o contador do gateway assim; se o gateway não reiniciar por visita, avise a pessoa.
- **Garantia sempre igual ao produto:** Brasil 7 dias · internacional 15 dias. Conferir no produto, no checkout e no selo.
- **Entrega:** "Acesso imediato por e-mail".
- **Banner:** gerado por `banner-checkout-gpt` (seta pequena pra baixo no rodapé da imagem, título, garantia, acesso imediato por e-mail, vitalício).
- **Confiança:** ícone preto + texto (Privacidade · Compra segura · Conteúdo aprovado) quando o gateway permitir bloco/HTML na página; o estilo azul com cards é só do Hotmart; visual-base em `modelos/checkout-base/index.html`.
