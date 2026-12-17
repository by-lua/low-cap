# PADRÃO APROVADO DO CHECKOUT PRÓPRIO (Checkout Global / Trackeador)

> Fonte da verdade visual e de comportamento: o checkout próprio do Trackeador
> (`web/app/pagar/[slug]/[[...plano]]/`: `BuyerCheckout.tsx`, `CountryPicker.tsx`,
> `InlineCardForm.tsx`, `buyer.css`) e os prints da pessoa em `(imagem de referência não incluída: ver `low-ticket/references/REFERENCIAS-VISUAIS.md`)`.
> **Todo preset desta skill implementa as 5 regras abaixo** — premium nacional,
> estilo Cakto, Hotmart (cartão no link e cartão na página) e qualquer modelo novo.
> Gateway de terceiro que não é nosso (Hotmart hospedado, Wiven, Cakto painel) não
> se aplica: ali vale `low-ticket/references/CHECKOUT-BUMP-UPSELL.md` e o layout do
> gateway.

Imagens de referência (copiadas para dentro da skill):

| Regra | Print |
|---|---|
| 1. Seletor de país com bandeiras | `(imagem de referência não incluída: ver `low-ticket/references/REFERENCIAS-VISUAIS.md`)` |
| 2. Blocos de pagamento + cartão aberto embaixo | `(imagem de referência não incluída: ver `low-ticket/references/REFERENCIAS-VISUAIS.md`)` |
| 4. Telefone com bandeira + DDI | `(imagem de referência não incluída: ver `low-ticket/references/REFERENCIAS-VISUAIS.md`)` |

---

## 1. Seletor de país com BANDEIRAS (padrão Cakto)

**Fechado:** pílula pequena com a **bandeira do país atual** (SVG, nunca emoji),
o texto "Trocar país" no idioma da tela ("Change country", "Cambiar país",
"Changer de pays") e uma setinha ▾. Borda cinza clara. Fica sob o banner / no
topo do card.

**Aberto:** painel (no celular, folha de tela cheia com fundo escurecido; no PC,
popover ancorado na pílula) contendo:

1. Título "Trocar país" + botão X.
2. Campo de busca com lupa e placeholder "Buscar país".
3. Lista rolável, uma linha por país: **bandeira SVG + nome no idioma da tela** e,
   se diferente, também o nome local (`Spain | España`, `Mexico | México`).
4. País atual com fundo cinza e **check verde** à direita.
5. A busca acha pelos dois nomes (normalizar acentos) e pelo código ISO.

**Regras duras**

- A lista é **SEMPRE todos os países**, na mesma ordem em qualquer oferta:
  `AR, BO, CL, CO, EC, ES, MX, PE, PY, UY, US, BR, PT, FR` no topo; depois todos
  os outros de A a Z. Nunca filtrar pelos mercados da oferta.
- Trocar o país muda **idioma, moeda (se a oferta tiver) e formas de pagamento na
  hora**, **sem recarregar a página e sem apagar o que já foi digitado** (e-mail,
  nome, telefone, bumps marcados).
- A escolha vai para cookie (`tk_cg_country`, 1 ano) **e** para a URL
  (`?country=XX`, `router.replace` suave). Ao voltar, a URL vence o cookie.
- A **cobrança usa o mesmo país que a tela mostra**: o front manda `country` no
  corpo do pedido; o servidor não decide sozinho pelo IP.
- País sem configuração própria herda as formas de "Todos os países", no idioma
  do país.
- Bandeiras: pacote `country-flag-icons` (MIT) copiado para `public/flags/`
  (`br.svg`, `pt.svg`…). Em modelo estático, `assets/flags/*.svg`. A lista de
  países vem pronta do servidor (`buildCountryOptions`) ou de uma constante
  única — nunca reordenada por tela.

**Contrato de componente (React/Next)**

```tsx
// props: country (ISO2 atual), options ({code,name,nativeName,flag}[]), texts
// comportamento: abre por clique/Enter, fecha por Esc/X/clique no fundo,
// devolve foco ao botão ao fechar, body scroll travado enquanto aberto.
```

O CSS do seletor vive junto do checkout (`cgp-countrybar`, `cgp-cpick*`) e é
reaproveitado nos três layouts — não existe um seletor "por preset".

---

## 2. Formas de pagamento em BLOCOS lado a lado + formulário do cartão na página

**Blocos**

- Grade de blocos iguais (`grid-cols-2` / `grid-cols-3`), cantos arredondados,
  borda cinza clara, **ícone em cima e nome embaixo**, nome no idioma do checkout.
- **Ícone monocromático preto** (`currentColor`), um por forma: Cartão, Cartão de
  débito (bloco separado), Apple Pay, Google Pay, PayPal, Pix, Mercado Pago,
  MB WAY, Multibanco, SPEI, OXXO, boleto, banco. Use `assets/pay-icons/`.
- Selecionado = bloco preenchido com a cor do checkout e ícone/nome **brancos**.
  Não selecionado = fundo claro, ícone preto.
- As formas que aparecem vêm do servidor por país (regra 5). Nunca hardcode um par.

**Cartão aberto embaixo dos blocos**

Ao escolher **Cartão**, o formulário do cartão aparece **direto na página, logo
abaixo dos blocos** (não em modal, não em outra tela, sem novo clique em
"comprar" para revelar). Campos visíveis, nesta ordem:

1. Número do cartão
2. Nome no cartão
3. Validade (MM/AA)
4. CVV
5. Parcelas (quando o gateway/país oferecer — "1x de € 5,40", "12x sem juros")

**PCI — obrigatório:** número, validade e CVV **só** dentro do elemento seguro
do gateway:

- Stripe: `Card Element` ou `Payment Element` (iframe em `js.stripe.com`); o
  `InlineCardForm` desta skill monta o Card Element e confirma com
  `stripe.confirmCardPayment`. Nunca `<input>` próprio para número/validade/CVV.
- Mercado Pago: Card Payment Brick / SDK JS.
- Outros: o SDK oficial do gateway, sempre em iframe/elemento hospedado.

O que é nosso na tela: label, o container de mount, o botão e a mensagem de erro.
Nome no cartão e parcelas podem ser campos nossos quando o gateway aceita
(`billing_details.name`, `installments`) — número/validade/CVV nunca.

Se o gateway não expõe parcelas no elemento, o seletor de parcelas é um `<select>`
nosso alimentado pela API do gateway, e o valor escolhido vai no pedido.

**NADA abre sozinho (regra, 26/11/2026):** nenhuma forma nasce escolhida e
nenhum campo nasce aberto — nem o cartão nos presets estilo Cakto/Hotmart, nem a
forma padrão do país. Ao **clicar** numa forma com campos, eles aparecem **logo
abaixo dos blocos** (nunca no fim da página), em todos os presets.

---

## 3. Forma de pagamento padrão do país — marcada, mas FECHADA

A forma padrão do país PODE vir marcada ao carregar, mas **fechada**: os campos
só aparecem no clique. Hoje o padrão é nenhuma marcada até o clique, que é o
comportamento mais seguro para não abrir nada sem intenção.

Tabela de padrão por país (ajustar só se o produto não tiver a forma no gateway):

| País | Forma padrão | Campos ao clicar |
|---|---|---|
| BR | Pix | QR/referência só depois de comprar; bloco marcado |
| PT | MB WAY | Telefone (formato local, DDI +351) |
| ES / MX / AR / CO / CL / PE / UY / PY / BO / EC | Cartão | Formulário do cartão (elemento seguro) |
| US / GB / resto | Cartão | Formulário do cartão (elemento seguro) |

- Trocar de país **recalcula** o padrão; a nova forma entra fechada até o clique.
- A forma padrão só pode ser uma que **realmente cobra** naquele país (lista do
  servidor). Se a padrão não estiver disponível, cai na primeira da lista.
- Bump continua **desmarcado**; o padrão de pagamento não é bump.

---

## 4. Nome completo e telefone SEMPRE no começo, junto do e-mail

Ordem do bloco de dados (topo do formulário, antes dos bumps e do pagamento):

1. Nome completo
2. E-mail
3. Telefone

(Ou e-mail → nome → telefone; o importante é que os três fiquem juntos no começo.
Não esconder telefone atrás da forma de pagamento.)

**Telefone com bandeira + DDI à esquerda, número à direita** (print
`(imagem de referência não incluída: ver `low-ticket/references/REFERENCIAS-VISUAIS.md`)`):

- Um único controle visual: `[bandeira ▾ +DDI] | [número]`, mesma altura dos
  outros inputs, borda única.
- Começa no **país do comprador** (o mesmo país do seletor; DDI e bandeira
  correspondentes).
- **Acompanha a troca de país** do seletor: muda bandeira, DDI e máscara; o que
  já foi digitado é reformatado, nunca apagado.
- Máscara por país (exemplos): BR `(XX) XXXXX-XXXX`, PT `912 345 678`,
  MX `55 1234 5678`, AR `(XX) XXXXX-XXXX`, US `(555) 123-4567`, ES `612 34 56 78`.
- O DDI pode ser trocado manualmente (lista curta de países/DDI), mas começa no
  país detectado. Guardar só dígitos + DDI no estado; enviar E.164
  (`+351912345678`).
- Validação no envio: comprimento mínimo/máximo do país; mensagem de erro no
  idioma da tela; foco no campo com erro.
- Nunca `type="number"`; usar `type="tel"` + `inputMode="tel"`.

---

## 5. Formas de pagamento e textos mudam conforme o país

- **Formas:** vêm da matriz por país do servidor (`methods[]`), com
  `{ key, label, flow, gateway, method, currency }`. País sem configuração herda
  "Todos os países". Forma escolhida que deixa de existir após trocar de país é
  limpa e o padrão do novo país assume.
- **Textos:** idioma do país (PT→pt-PT, BR→pt-BR, ES/LATAM→es, FR→fr, US/GB→en;
  sem tradução cai em inglês). `<html lang>` acompanha. **Nunca misturar idiomas
  na mesma tela** (labels, botão, erros, parcelas, aviso de segurança).
- **Moeda:** só entre as moedas que a OFERTA tem; total recalculado no servidor.
- Nomes das formas traduzidos: "Cartão de crédito" / "Tarjeta de crédito" /
  "Credit card"; "MB WAY" e "Pix" mantêm o nome da marca.
- O texto de apoio sob os blocos acompanha o estado ("Escolha uma forma",
  "Introduza os dados do cartão abaixo, com segurança").

---

## Checklist de QA (obrigatório antes de entregar)

Rodar **no celular (390 px) e no desktop (1440 px)**, em cada país de teste
(mínimo PT, BR, MX, ES, FR, US).

**1. Seletor de país**
- [ ] Pílula mostra a bandeira e o texto no idioma da tela.
- [ ] Abre com busca, lista completa, nome local quando difere, check no atual.
- [ ] No celular é folha de tela cheia; no desktop, popover; ambos com Esc/X/fundo fechando.
- [ ] Buscar por "España", "Spain" e "ES" acha o mesmo país.
- [ ] Trocar país **não recarrega** e **não apaga** e-mail/nome/telefone/bumps.
- [ ] `?country=` e cookie gravados; recarregar mantém a escolha.

**2. Pagamento + cartão**
- [ ] Blocos lado a lado, ícone em cima, nome embaixo, ícones pretos, selecionado na cor da marca com texto branco.
- [ ] Clicar em Cartão abre o formulário logo abaixo (número, nome, validade, CVV, parcelas).
- [ ] Nada vem aberto ao carregar (nem cartão no estilo Cakto/Hotmart); os campos só aparecem ao clicar.
- [ ] Número/validade/CVV estão dentro do iframe do gateway (inspecionar: `js.stripe.com`); nenhum input nosso captura esses dados.
- [ ] Cartão de teste do gateway aprova; cartão recusado mostra erro no idioma da tela.
- [ ] Parcelas refletem o valor total real (produto + bumps marcados).

**3. Padrão do país**
- [ ] Ao carregar, nenhuma forma abre os campos sozinha; a padrão pode vir marcada, mas fechada.
- [ ] Trocar o país troca o padrão (fechado) e o clique abre os campos certos.
- [ ] Bump continua desmarcado; total recalculado ao marcar/desmarcar.

**4. Nome + telefone**
- [ ] Os três campos (nome, e-mail, telefone) estão no começo, antes de bumps e pagamento.
- [ ] Telefone mostra bandeira + DDI à esquerda e número à direita, na mesma caixa.
- [ ] Começa no país do comprador e acompanha a troca de país (bandeira, DDI, máscara).
- [ ] Máscara aplica ao digitar; envio manda E.164; erro aparece no idioma da tela.

**5. País → textos e formas**
- [ ] Cada país mostra só as formas que cobram nele.
- [ ] Nenhum texto em idioma errado; `<html lang>` correto.
- [ ] Moeda e total corretos por país; moeda não muda se a oferta não tem aquela moeda.
- [ ] Testar também sem cabeçalho de geo (`cf-ipcountry` ausente), com IP de outro país no `x-forwarded-for`: o país não pode ficar vazio.

**Regressão**
- [ ] Pedido/cobrança só no clique final (nunca ao escolher forma/marcar bump).
- [ ] Botão de compra trava no clique (sem pedido duplicado).
- [ ] Nenhuma marca, logo, CNPJ, e-mail, telefone, domínio, ID de pixel ou credencial
      real no preset/template — só placeholder.
