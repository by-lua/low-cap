# Formato 14 — Imagem animada (arte 4:5 → saída 9:16 recriada)

**O que é:** imagem de feed 1080×1350 que vira um `.mp4` de 7,2 s com trilha, onde **só o CTA se mexe**:
**botão** (entrada + pulso) · **seta vermelha pulando** acima do botão, fora dele · **valor/preço** pulsando, quando a
peça tem preço.
A arte — headline, selo, pessoa, cena, páginas reais — vem **pronta do GPT** e fica **parada**.
Não há zoom nem pan de fundo.
Referência de origem: CTV 6/7/8 do <Oferta Exemplo> FR (`<slug-da-oferta>/criativos/CTV-06…08`).
Primeira aplicação AR: CT19 (CT11 animado), CT20 (UGC com o Mapa), CT21 (mãos com páginas), em `<slug-da-oferta>/criativos/ES/`.
Peça-correção da regra: CT25 v2 AR (`CT25-IMG-var-ct10-ar/CT25-IMG-es-v2-animado.mp4`).

## Como nasce (regra de 14/11/2026)
1. **A estática completa existe primeiro** — peça pronta do GPT, com headline, selo, páginas e botão na arte.
2. **Base da animação = a mesma peça sem botão, sem seta e sem valor.** Só esses três saem; o resto fica **idêntico**.
   - Primeiro caminho: cobrir a área do botão na própria estática com o trecho de mesma cena (máscara suave maior
     que o botão). Encaixe visível → GPT: «mantenha tudo, remova APENAS botão, seta e valor».
   - **Proibido** base "sem headline" ou "sem selo": isso é refazer a peça.
3. **A camada de código é só CTA:** botão, seta e valor. Para o botão ficar idêntico à arte, extrair o botão da
   estática (recorte com alpha) e animar esse PNG na mesma posição; ou o script (`layout: ring`/`pill`) quando a arte
   não tiver botão.
4. **Trilha:** a que já existe no projeto (−18 a −22 dB, fade-out). Sem som novo por API.

## Regras
- **Seta (regra de 13/11/2026): vermelha, ACIMA do botão e fora dele, pulando** — sempre presente na peça animada
  (`arrow` ligado). A base **não** tem seta (senão dobra); a estática irmã, com botão, leva a seta desenhada pelo GPT
  (`imagens-4x5-grade-e-pessoa.md` § 16). A seta tem que **caber no vão** entre a cena e o botão: vão curto = seta
  menor, **nunca** seta por cima de headline/nota.
- **PROIBIDO em criativo — NOTA ADESIVA / BLOCO DE NOTAS com lista de checks ✓ (regra de 14/11/2026: «não quero em nenhum criativo… esse bloco de nota que parece uma colinha»):** nunca desenhar post-it, bloco de notas, cartão ou «colinha» com lista de itens ✓ escrita à mão (ex.: «78 mapas visuales / 22 itens… ✓») sobre a cena, em estático, carrossel, imagem animada ou frame de vídeo. Também fora (leitura da pessoa, 14/11: «essas canetas com texto»): **caneta + caderno de linhas com palavras manuscritas** (ex.: «Intención, Claridad, Confianza…» no CT10), caneta/anotação à mão com texto solto em cima da cena e lista de bullets/checks como elemento gráfico. Quem precisa dizer o que o produto traz usa a **headline** e o **selo** (ou a prova do material nas páginas reais), nunca o bloco. Vale também ao clonar/variar vencedor que tinha a nota: a variação sai **sem** ela e o espaço fica cena limpa. Conferir toda imagem antes de mostrar; nota/colinha presente = regerar.
- **Botão e seta mais ALTOS, longe da borda de baixo (regra de 14/11/2026: «seria melhor o botão e a seta um pouco mais altos, pra não cortar»):** em toda imagem de feed 4:5 (1080×1350), estática ou animada, a **base do botão fica a ≥ 8% da borda inferior (≈ 108 px: base do botão em y ≤ 1240)** e a seta sobe junto; o feed/corte do Meta come a borda e o botão que encosta nela sai cortado. Escrever no prompt do GPT: «the button sits clearly above the bottom edge, with at least 8% empty margin below it, the arrow above the button, nothing touching the edge». Na animada, a posição do botão da base e do PNG do botão seguem a mesma margem. Erro real: CT25 AR saiu com o botão em y 1248–1352 (encostado no fundo); ficou como está, mas toda peça nova já sai com a margem. Conferir antes de mostrar: botão tocando a borda = regerar.
- **O que NÃO anima:** headline, selo, pessoa, cena, páginas, fundo (zero zoom/pan).
- **4:5, 1080×1350 obrigatório** (o script recusa outra medida). GPT devolve 3:4 (1092×1440) ou 1122×1402: escalar a
  1080 de largura e cortar a altura até 1350 (≈30 px topo) **antes** de animar; conferir que nada do texto foi cortado.
- Peça NOVA = número novo de CT (`CTnn-IMG-fr-<origem>-anim-ar/`), final solto `CTnn-IMG-es-v1-animado.mp4` +
  `anuncio.md` (mesmo texto da peça de origem).
- **Preço no selo/valor = o do plano mais barato** (AR: $7.900). Peça "sem preço" (carrossel) não ganha valor.
- CTA do botão em espanhol: "RECIBIR AHORA". Headline **não** entra por faixa (`band`): fica na base.
- Pessoa: elenco do produto+idioma (`ATIVOS.md` § 7); material em cena = produto oficial; papel impresso A4.
- Margem de segurança: botão e seta dentro de ~45 px das bordas; nada essencial no topo 14% / base 20% além do que a
  arte já faz.
- Duração 7,2 s (`sec` ajusta). Render: `--image-format=png --pixel-format=yuv420p --color-space=bt709 --crf=14`.
- Registrar em `ATIVOS.md` §4 com "modelada de" = a imagem/CT de origem.

## Props (`props.json`, todos opcionais)
`cta` · `arrow` · `arrowX/arrowY` · `price` (só quando a peça tem valor) · `sec` · `layout` (`pill`|`ring`) ·
`ring{left,top,width,height}`.
`band` está **fora** (headline é da base). Exemplos: `scripts/animar-imagem/exemplo-props-ring.json`,
`exemplo-props-pill.json`.

- **Margem de segurança no prompt da estática:** topo e base com 6% só de fundo; ao cortar 1092×1440→1080×1350
  centralizado nada essencial sai. Seta: `arrowX 480`, `arrowY ≈ 1075` cai logo acima do botão `pill` (1185 some
  atrás dele).

## 🔒 Regra (16/11/2026) — o que é código e o que é Flow
1. **Imagem animada (formato 14) = a peça estática de anúncio (título, pessoa, páginas, cena) animada POR CÓDIGO: só botão, seta e valor se mexem.** Pessoa na peça é normal; o que se mexe é só o CTA. Não vai pro Flow.
2. **Cena/take que iria pro Flow (vídeo UGC/expert/mãos) NUNCA é «animada por código»** (zoom, pan, balanço numa foto no lugar do clipe): fica feio. Take de vídeo = clipe do Flow.
3. **Take do entregável «por dentro» (tela do painel, página aberta, gravação de tela) NUNCA vai pro Flow:** é a gravação real da pessoa ou a página real do kit.
4. **A imagem que vai ser animada por código é gerada SEM botão, SEM seta e SEM valor/preço** (entram por código depois). Headline e selo ficam na arte como saíram do GPT.
5. Trilha do projeto no lugar de áudio; 4:5 1080×1350.

## Estilos prontos para produto novo (regra de 16/11/2026: «faz do mesmo jeito nos produtos novos»)
Ferramentas genéricas (nenhum texto de idioma/oferta fixo): `scripts/animar-imagem/animar-imagem.sh` (Remotion: botão + seta + valor sobre uma base 4:5), `scripts/animar-paginas/animar-paginas.py` (páginas deslizando; textos por flags), `scripts/animar-paginas/finalizar-animada.sh` (trilha + cor + gate). Requisitos da máquina: `~/Developer/remotion-base/node_modules`, `ffmpeg`, Pillow (se faltar: `python3 -m venv /tmp/x && /tmp/x/bin/pip install pillow` e rodar com `/tmp/x/bin/python`), uma trilha que já exista no projeto.
Cada estilo parte de material NOSSO do produto (páginas reais do kit, capa oficial, rosto do elenco do idioma, `ATIVOS.md`). Texto, selo, botão e preço no idioma do mercado; moeda e CTA da ficha.

**Estilo A — pessoa com 2 páginas (CT7 do Mappa IT):** (1) GPT gera UMA imagem 4:5 pronta: rosto base do elenco + 2 páginas reais anexadas + título desenhado, **sem selo/botão/seta/valor**; medir e levar a 1080×1350. (2) `props.json` (`price`, `cta`, `badgePos`, `badgeTop`, `arrowX/Y`, `sec` = 13.2) e `animar-imagem.sh <base.png> <sem-audio.mp4> <props.json>`; conferir 4 quadros (botão ≥ 8% da borda de baixo, seta no vão, selo sem cobrir rosto/página). (3) `finalizar-animada.sh <sem-audio.mp4> <trilha> <final.mp4>`.
**Estilo B — páginas deslizando (CT8):** (1) mesa/fundo gerado no GPT **sem páginas**, 1080×1350 (serve de fundo para várias peças do mesmo nicho). (2) 6 páginas reais do kit em ordem de apelo (começo, meio, fim; cada página mostra o nome do livro). (3) `python3 animar-paginas.py --faixa "<FAIXA>" --preco "<SELO>" --cta "<BOTAO>" <mesa.png> <sem-audio.mp4> <quadro.png> <p1.jpg> … <pN.jpg>`; HOLD 2,2 s por página: 6 páginas = 13,2 s. (4) `finalizar-animada.sh`.
**Estilo C — estática com CTA (persona atrás da capa, grade 2×2, etc.):** a estática validada sai do GPT sem botão/seta/valor → `animar-imagem.sh` (props `pill` ou `ring`) → `finalizar-animada.sh`.
**Muitas animadas por produto:** cada estática validada ganha a animada; para variar, trocar o conjunto/ordem das páginas (B), a página e a pose (A) e a trilha entre as que o projeto já tem. Antes de iniciar a leva, conferir `ATIVOS.md` (capa/páginas oficiais, elenco, preço e CTA do idioma) e que o material existe; faltou página real, rosto do elenco ou trilha = avisar a pessoa antes de gerar.


## Título no topo = legenda de Story (regra de 18/11/2026)
**Título no topo da imagem = SEMPRE texto em estilo legenda de Story do Instagram, também na IMAGEM ANIMADA (regra de 18/11/2026).** Vale pra estática, ugly iPhone e imagem animada com ou sem pessoa: o título que fica em cima da arte é o «Instagram Stories text sticker, as if typed by the person in the app», no idioma do mercado, na metade de cima do quadro, **nunca nos 14% do topo nem nos 20% de baixo** (margem de segurança); não descrever cor/fonte/forma (o modelo já conhece o elemento nativo), nem usar faixa de papel rasgado/caligrafia como título. Molde: `criativo/references/PROMPT-ESTATICO-ORGANICO.md` item 6. A animada herda isso na peça completa (a base sai sem botão/seta/valor, o título fica parado). Exceção: variação de vencedor que já tem outro título na arte mantém o da mãe (copo azul). Peças geradas antes disso (CT33/CT34 AR, 18/11/2026, faixa de papel) ficam como estão; as próximas já saem certas.

> **22/11/2026 (pessoa):** a saída final é **1080×1920 com a base RECRIADA** (essencial na zona segura 4:5, sem barras/blur) e música de meditação a **−41 dB**: ver `criativo/references/IMAGEM-ANIMADA-RECEITA.md` § 9 e § 4. `animar-imagem.sh` aceita base 1080×1350 ou 1080×1920.

> **🔒 22/11/2026 (pessoa): TODA imagem animada sai 9:16 (1080×1920) com o conteúdo na zona segura 4:5 (y 285–1635). Nunca mais 4:5 como entrega.** Use `scripts/animar-imagem/recriar-animada-9x16.sh` (receita § 9 + REGRA DURA em `criativo/references/IMAGEM-ANIMADA-RECEITA.md`).
