---
name: ctv-copy
description: Método único de copy de criativo do sistema LOW-TICKET — gancho, desenvolvimento e CTA por formato (vídeo, imagem, carrossel) e o texto do anúncio (texto principal, título, descrição). Use ao escrever qualquer copy, roteiro, fala ou texto de anúncio.
---

# ctv-copy — copy de criativo

**Entrada:** `OFERTA.md` (o que vendemos, pra quem, dor, regras do nicho) · ficha da leva · `modelador-*.json`
(ganchos, roteiros, copies, análise dos criativos dele).

## Quem escreve
**O agente escreve toda copy** (5 opções por formato → escolhe a melhor e diz por quê). Nunca pedir copy ao GPT —
isso é atalho do Mentor, que não tem agente. GPT = só imagem, com o texto pronto no pedido.

## De onde sai a copy
1. A frase de mecanismo sai da **página** (o que o produto faz), não da cabeça.
2. O gancho sai de **anúncio real** (do original, de concorrente ou do Modelador) ou de dor com contagem.
3. Cada gancho + mecanismo ataca **uma alavanca nomeada** (transformação, probabilidade, tempo, esforço).

## Vídeo — gancho → desenvolvimento → CTA
- **Gancho ≤ 2 frases**, na dor/cena, e já leva ao material.
- **Desenvolvimento:** o que o produto é e o que faz pela pessoa (mecanismo) + o material aparecendo.
- **CTA falado = só o comando curto** ("Clica aqui embaixo e descobre como"). Sem preço, garantia, vitalício.
- Roteiro escrito **inteiro** — a frase da ficha é só o gancho resumido, nunca a fala toda.
- Corpo nunca se repete entre vídeos da leva.

## Imagem — 3 andares
Headline (gancho) · texto de baixo (mecanismo/o que entrega) · CTA. Texto curto, **escrito pelo agente**; o GPT só desenha esse texto dentro da foto.
Peça de preço: preço do plano mais barato **e** o nome do produto juntos, nunca o valor sozinho.

## Texto do anúncio (`anuncio.md` de cada peça)
Texto principal · título · descrição curta · CTA sugerido. Garantia, vitalício e pagamento único podem entrar aqui
(e em estáticos), nunca na fala do vídeo.

## Regras (peça reprova se quebrar uma)
- **Voz = a persona da `OFERTA.md`**, falando com quem compra (não com um terceiro).
- **Fala do produto e do que ele faz.** Nunca bônus, volume, módulo, contagem ("400 fichas") nem "PDF".
- **Tudo bate:** texto da imagem, fala, título e texto principal = mesmo público e mesmo ângulo.
- **Teste da troca:** trocando o nome do produto por outro, a frase ainda serve? Então é genérica — reescrever.
- Idioma do mercado, natural (nunca tradução literal); acento conferido.

Ângulo "atacar o normal" (comparação com o status quo, SaaS e low ticket): `criativo/references/(referencia-nao-inclusa)`.
Detalhe e exemplos: `criativo/references/ROTEIRO-POR-FORMATO.md` · `criativo/references/texto-anuncio-por-angulo.md`.

## Regra fixa: produto completo, nunca plano
**🔒 CRIATIVO FALA DO PRODUTO COMPLETO; NUNCA «PLANO BÁSICO/COMPLETO» (regra de 22/11/2026).** Em todo criativo (roteiro, fala, legenda, texto na imagem, texto principal, título, descrição, `anuncio.md`, ficha da leva, gancho, CTA) o produto é apresentado **como se fosse o completo**: descreve-se tudo que o produto entrega, inclusive o que só o Completo tem (combinações, livros extras, bônus etc.), sem ressalva de «isto é só do Completo». **Nunca** escrever «plano básico», «plano completo», «versão básica», «upgrade», «essencial × completo» em criativo. A escolha Básico × Completo acontece **na página de vendas**, é do cliente; o criativo só leva até lá. Isto **substitui** qualquer ressalva antiga do tipo «não citar como se o Básico trouxesse». Preço no criativo segue o que a oferta já define (ex.: «a partir de»/«Dès»); só não se fala de plano. Gate (C7 `ctv-revisor`): buscar «básic/basic/essentiel/complet/completo/plano/plan» nos textos da peça; qualquer ocorrência = reprovada.
