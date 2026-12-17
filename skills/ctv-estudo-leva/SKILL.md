---
name: ctv-estudo-leva
description: Monta a ficha da leva de criativos do sistema LOW-TICKET — junta as ideias (Modelador, concorrente, pessoa), escolhe quantas peças e quais formatos e escreve 1 linha por peça pra pessoa aprovar antes de gerar qualquer coisa. Use para "planeja a leva", "quantos criativos", "ficha da leva", antes de produzir criativo.
---

<!-- gate-anti-vazamento -->
> **🔒 GATE ANTI-VAZAMENTO (obrigatório, vale antes de qualquer passo desta skill).** Esta skill é **modelo** reutilizável e compartilhável: nada de oferta real entra nela nem sai dela para um pacote público. Isso inclui **imagem** (capa, mockup, story, print de página ou de checkout, foto de produto, depoimento, rosto de pessoa real, print de anúncio ou de vídeo de terceiros), **nome** (oferta, produto, marca, expert, mentor, concorrente, cliente), **preço, copy, domínio, conta e ID**. Em exemplo, use `Oferta Exemplo`, `nicho`, `Mentor`.
> **Onde esta skill pedir uma imagem de REFERÊNCIA:** use só (1) a que a **pessoa anexar nesta sessão** (fica na pasta da oferta dela, nunca em `skills/`), (2) uma **imagem gerada nova**, sem marca, sem nome e sem rosto real, ou (3) a **descrição escrita** em `low-ticket/references/REFERENCIAS-VISUAIS.md`: descreva à pessoa o que ela precisa trazer e **pergunte**, em vez de inventar ou de buscar em outra oferta. Se um passo citar um arquivo de imagem que não existe aqui, ele pertence a uma oferta real e foi retirado de propósito.
> Regra completa e checklist de saída: `low-ticket/references/GATE-ANTI-VAZAMENTO.md`.

# ctv-estudo-leva — ficha da leva

**Entrada:** `OFERTA.md` · `modelador-*.json` (ganchos, roteiros, copies, estáticos) · `criativos/IDEIAS-*.md`
(`ctv-modelar-concorrente`) · `trafego/ANALISES.md` (o que já funcionou ou não, com métrica).
**Saída:** `criativos/FICHA-LEVA-<AAAA-MM-DD>.md` **aprovada pela pessoa**. Nada é gerado antes.

## Passos
1. **Quantas peças e que mix:** a pessoa disse ("3 vídeos e 3 imagens") → vale o dela; dentro disso, variar formato
   (nunca 2 peças do mesmo formato e ângulo). Ela não disse → se o método Mentor estiver ativo, a estrutura da campanha e o mix
   imagem × vídeo (70/30, 50/50…) vêm de `(referência não incluída no pacote público)`. Toda campanha de teste
   leva vídeo + estático + carrossel.
2. **Escolher as ideias:** priorizar as que vêm de anúncio real (do original/concorrente) e as que atacam a
   alavanca mais fraca do original. Cada peça = 1 ângulo e 1 alavanca; ângulos não se repetem na campanha.
3. **Ficha — 1 linha por peça:**
   `# · formato (ctv-formatos) · mídia · ângulo · alavanca · fonte da ideia (link/arquivo) · gancho ·
   texto na imagem ou fala completa · título · texto principal · cena (o que aparece; estático ou cena de vídeo)`
   — no idioma do anúncio **e** em português pra pessoa ler.
4. Copy de cada linha pelo método da `ctv-copy`.
5. **Mostrar à pessoa** → ajustes → "aprovada em AAAA-MM-DD" no topo.

## Mix padrão — a pessoa só diz a quantidade, o agente escolhe o formato
Pegar na ordem, sem repetir formato. Preço: **uma** peça por campanha (iPhone com preço **ou** frase direta com preço).
- **Imagem:** 1 iPhone feio (6) → 2 frase direta (9) → 3 carrossel de páginas (11) → 4 iPhone feio com preço (7)
  (se a frase direta não levou preço) → 5 caixinha de perguntas (5) → 6 antes e depois (8).
- **Vídeo:** 1 demonstrativo (1) → 2 UGC (2) → 3 expert (3) → 4 POV (12) → 5 caixinha com expert (4).
- Ajuste pelo que já vendeu na oferta (`trafego/ANALISES.md`): formato campeão entra primeiro, com ângulo novo.
- Ex.: "3 vídeos e 3 imagens" = demonstrativo · UGC · expert + iPhone feio · frase direta · carrossel.

## Regras da leva
- Preço em criativo = plano mais barato; uma peça de preço por campanha; carrossel sem preço.
- Nenhuma imagem/página repete entre peças nem entre aparelhos da mesma cena.
- Análise de tráfego anterior diz algo contra o ângulo → dizer à pessoa antes de repetir.

Depois: produzir (`ctv-imagem` / `ctv-video`) → revisar (`ctv-revisor`).


## Campos extras da ficha quando a leva modela um anunciante (12/11/2026)
Além da linha padrão, cada peça informa: **original modelado (id)** · **quem fala (homem/mulher/só mãos) e o que segura** · **cena de abertura** (nova ou do original) · **takes internos** (banco de referência, gravação de tela, Flow) · **páginas reais usadas** · **o que cortar do original** · **formato: vídeo 9:16 / imagem 4:5** · **duração-alvo** (história ≈ 60 s) · **prova social liberada** (número e frase). Listar também os proibidos de cena e a forma física do material (`ATIVOS.md` seção 5).

## Antes de gerar a leva no KIE (regra de 04/12/2026)
**PLANO + imagens juntas + storyboard (regra de 04/12/2026): antes de gerar QUALQUER imagem ou vídeo no KIE, passar o plano (o que gera, o que não gera, créditos × US$, saldo, tempo); imagens ANTES do vídeo, mostradas juntas numa folha de contato aberta na tela dela (com o caminho) para aprovar; criativo em vídeo = storyboard por criativo, cena a cena, imagem em cima e embaixo «VAI GERAR» / «JÁ EXISTE, NÃO REGENERA» / «MOTION». Regra: `criativo/references/PLANO-E-PRANCHA-KIE.md`.** A ficha da leva aprovada NÃO libera a geração: depois dela vem o plano de custo, as imagens juntas e o storyboard de cada criativo.
