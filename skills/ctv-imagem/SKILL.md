---
name: ctv-imagem
description: Produz criativo de imagem (estático e carrossel) do sistema LOW-TICKET a partir da ficha da leva aprovada — gera no KIE (GPT Image 2, 1K; reserva GPT Playwright) com as regras de cara orgânica, páginas reais, texto dentro da foto e 4:5. Use para gerar estático, carrossel, ugly iPhone, frase direta, antes e depois, caixinha em imagem.
---

# ctv-imagem — estático e carrossel
> **Gerador alternativo (regra de 03/12/2026): KIE por CLI, primeiro; depois o mais barato (GPT Playwright / Flow).** Criativo-imagem = GPT Image 2 sempre 1K (fixado em 04/12/2026); criativo-vídeo/cena = Gemini Omni Flash 1.2 (`google/gemini-omni-flash-1-2`, modo primeiro quadro, 720p, 9 cr/s) — PADRÃO desde 06/12/2026 (Lua); Grok Imagine 1.5 só como reserva, sempre 720p, duração = tempo na tela (3–15 s). Modelos, ids, preços e como chamar: `_skills/criativo/references/GERADOR-KIE.md` (manter atualizado). **Antes de lote: 1 peça de teste com a referência visual aprovada e, SEMPRE, custo no KIE (peças × créditos = US$, saldo) e tempo ditos à pessoa antes de gerar.** **PLANO + imagens juntas + storyboard (regra de 04/12/2026): antes de gerar QUALQUER imagem ou vídeo no KIE, passar o plano (o que gera, o que não gera, créditos × US$, saldo, tempo); imagens ANTES do vídeo, mostradas juntas numa folha de contato aberta na tela dela (com o caminho) para aprovar; criativo em vídeo = storyboard por criativo, cena a cena, imagem em cima e embaixo «VAI GERAR» / «JÁ EXISTE, NÃO REGENERA» / «MOTION». Regra: `criativo/references/PLANO-E-PRANCHA-KIE.md`.** 

**Entrada:** linha aprovada da `FICHA-LEVA` · páginas reais do entregável (`produto/ENTREGA/`) · `OFERTA.md`.
**Saída:** `criativos/<MERCADO>/CRIATIVO-N/` com a arte final + `anuncio.md` (texto, título, descrição, CTA).

## Regras de toda imagem
- **4:5, 1080×1350** (estático e todo card do carrossel).
- **Cara orgânica:** foto amadora de iPhone, levemente torta, luz natural, grão — nunca render de IA nem estúdio.
- **Texto escrito pelo agente** (copy da ficha) e **desenhado pelo GPT dentro da foto** (cara de legenda de Story),
- **Idioma e texto exato ao modelo (regra de 04/12/2026):** o prompt abre dizendo o idioma/variante de forma afirmativa (ex.: «texto em português do Brasil», «espanhol neutro, tú») e traz cada frase da imagem exata, entre aspas, já na grafia final. Nada de «escreva X, não use Y» nem citar a forma errada: o modelo copia. Revisar a imagem é rede de segurança, não o método.
  nunca faixa/overlay por código — **nem selo, botão ou página colada por script: a imagem sai pronta do GPT, com referências anexadas** (regra de 13/11/2026). **Formato 14 Imagem animada (regra de 14/11/2026):** a estática sai completa do GPT (headline, selo, botão, páginas); a **base** é essa mesma peça **sem botão, sem seta e sem valor**, e só **botão + seta (+ valor, se houver)** entram por código e animam (`ctv-formatos/formatos/imagem-animada.md`). Headline/checks/selo **não** são camada de código.
  Ortografia e acento conferidos palavra por palavra; errou → regerar.
- **Seta vermelha acima do botão (regra de 13/11/2026):** toda imagem com botão de CTA (estática ou animada) tem uma seta vermelha apontando para baixo, ACIMA do botão e fora dele (nunca dentro; dentro só o ícone de cursor). Estático: o GPT desenha na mesma geração (escrever no prompt). Animado: a seta é a camada de código e PULA. Conferir antes de mostrar: botão sem seta = regerar.
- **Botão e seta mais ALTOS, longe da borda de baixo (regra de 14/11/2026: «seria melhor o botão e a seta um pouco mais altos, pra não cortar»):** em toda imagem de feed 4:5 (1080×1350), estática ou animada, a **base do botão fica a ≥ 8% da borda inferior (≈ 108 px: base do botão em y ≤ 1240)** e a seta sobe junto; o feed/corte do Meta come a borda e o botão que encosta nela sai cortado. Escrever no prompt do GPT: «the button sits clearly above the bottom edge, with at least 8% empty margin below it, the arrow above the button, nothing touching the edge». Na animada, a posição do botão da base e do PNG do botão seguem a mesma margem. Erro real: CT25 AR saiu com o botão em y 1248–1352 (encostado no fundo); ficou como está, mas toda peça nova já sai com a margem. Conferir antes de mostrar: botão tocando a borda = regerar.
- **Páginas reais do entregável**, nunca mockup nem folha falsa. Cena com produto = 1-2 aparelhos + 3-4 folhas
  impressas, **cada um mostrando uma página diferente**.
- **Margem:** nada essencial no topo ~14% nem na base ~20%.
- Preço só do plano mais barato e sempre junto do nome do produto. **Carrossel nunca tem preço**, ≥ 5 cards.
- **PROIBIDO em criativo — NOTA ADESIVA / BLOCO DE NOTAS com lista de checks ✓ (regra de 14/11/2026: «não quero em nenhum criativo… esse bloco de nota que parece uma colinha»):** nunca desenhar post-it, bloco de notas, cartão ou «colinha» com lista de itens ✓ escrita à mão (ex.: «78 mapas visuales / 22 itens… ✓») sobre a cena, em estático, carrossel, imagem animada ou frame de vídeo. Também fora (leitura da pessoa, 14/11: «essas canetas com texto»): **caneta + caderno de linhas com palavras manuscritas** (ex.: «Intención, Claridad, Confianza…» no CT10), caneta/anotação à mão com texto solto em cima da cena e lista de bullets/checks como elemento gráfico. Quem precisa dizer o que o produto traz usa a **headline** e o **selo** (ou a prova do material nas páginas reais), nunca o bloco. Vale também ao clonar/variar vencedor que tinha a nota: a variação sai **sem** ela e o espaço fica cena limpa. Conferir toda imagem antes de mostrar; nota/colinha presente = regerar.
- Nunca "PDF", bônus, volume ou contagem na arte.

- **Peça com pessoa** (caixinha, antes e depois, iPhone com gente): usa o **elenco do produto+idioma de destino**
  (`ATIVOS.md` § 7). Se o elenco ainda não tem o rosto, criar a partir da referência real do país (Pinterest →
  pessoa NOVA no GPT, nunca o rosto da foto) e **registrar** antes de usar; nunca puxar pessoa de outro produto.

## 🔒 Imagem inicial de clipe que vai ser gerado em 360p (regra de 29/11/2026)
Sem crédito pra 720p no Flow, o primeiro passo é esta imagem em **ALTA QUALIDADE, escrito no prompt**: colar o bloco `IMAGE QUALITY:` de `ctv-edicao/references/UPSCALE-360-NATURAL.md` § 1.

## Como gerar
Mecânica: `criativo` (prompts e tipos) + `gpt-imagem-playwright` (perfil livre, download).
Carrossel de páginas: recortar a página A4 do topo até fechar 4:5. Formato da peça: `ctv-formatos`.
Fecho: tudo da leva pronto → `ctv-revisor`.

**Imagem validada (aprovada ou que vendeu) → animar:** gerar a versão animada como peça nova (formato 14): a base é a própria estática **sem botão, sem seta e sem valor**, e a camada de código anima **só** botão + seta (+ valor, se houver) — headline/nota/selo ficam parados. Receita: `ctv-formatos/formatos/imagem-animada.md`.


## Mãos, caneta e marcas à mão — erro real e regra (12/11/2026)
**Selfie e espiral (04/12/2026): mapa de mãos mão por mão e posição da espiral escritos no prompt, e referência com texto em outro idioma descrita em vez de anexada. Molde completo aprovado (**pelo KIE**, `kie-gerar.py ... criativo`, não pelo chat do GPT: GPT Image 2, 1K, 6 cr, só rosto + páginas anexados) e conferência: `criativo/references/MAOS-E-REFERENCIA-EM-OUTRO-IDIOMA.md` § 5.**
**Erro:** prompt com «a man's hands … one hand holds a pen … a tick already drawn» saiu com duas mãos esquerdas (ambas com relógio, "hands" no plural) e o tick azul com cara de IA. **Causa no prompt:** (1) "hands" no plural convida o gerador a pôr as duas mãos em quadro; (2) não dizia qual mão; (3) "wristwatch" valeu para os dois pulsos; (4) "tick" sem cor/instrumento caiu no azul digital padrão.
**Regra em todo prompt de take com mão:** «exactly ONE hand is visible holding the pen or pointing (the right hand entering from the lower right), the other hand is NOT in the frame; anatomically correct, five fingers, natural pen grip, no extra or duplicated hands»; relógio/anel só nessa mão (se aparecer a outra, só uma delas leva); marca à mão = «thin black ballpoint pen, small, slightly imperfect, handwritten, never a blue digital-looking tick». Conferir sempre a folha de contato antes de mostrar: duas mãos esquerdas, dedos a mais, relógio duplicado, tick azul = regerar.

- **Caneta com duas pontas / ponta cravada na página — erro real e regra (13/11/2026, take W-T03 Éxodo, Oferta Exemplo B AR):** a imagem de partida do GPT saiu com 2 pontas de caneta (uma na mão, outra pousada/cravada na página) e o Flow animou o erro. **Causa no prompt:** "pen pointing at the page" sem dizer que há UMA caneta, uma ponta, e que a ponta paira sem tocar. **Regra em todo prompt de take com caneta (GPT e Flow):** «PEN RULE: exactly ONE pen in the entire image, a dark pen held by the visible hand, fingers wrapped around the barrel, a single tip hovering just ABOVE the page, never touching or stuck into it. No second pen, no pen tip planted or lying on the page, no pencil, no stray metal tip. The page shows ONLY its printed artwork, nothing drawn or added on top.» Conferir a imagem de partida (zoom na ponta) ANTES de mandar pro Flow; no prompt de movimento do Flow repetir «ONE hand, ONE pen with a single tip, the tip always hovering ABOVE the page, nothing new appears on the page». Erro na imagem = regerar a imagem; erro só no clipe = ajustar o prompt do Flow e regerar o clipe (1 cena só, não a leva).
- **Sem takes de escrever/marcar na página (regra de 12/11/2026):** não gerar lista com tick, caneta escrevendo ou riscando; a IA erra. Só apontar. Descartados na leva do Oferta Exemplo B: `W-T13-lista` e `M-T13-lista` (em `FLOW-TAKES/_descartado/`).


## Pessoa segurando o material (regra de 16/11/2026)
Imagem com pessoa: preencher a ficha de cena (local · roupa · pose · câmera · material · luz), variar entre peças, preferir selfie, tudo natural. Regra: `criativo/references/PERSONA-EXPERT-VOZ-POR-PRODUTO.md` § Ficha de cena · banco: `_banco-cenas/BANCO-CENAS.md`.

## 🔒 Material em cena = caderno espiral físico (regra de 22/11/2026 — padrão geral de toda oferta, sem registro por oferta)
Toda cena da expert, ou em que o material aparece, mostra o material como **objeto físico encadernado em espiral** (regra geral; exceção só em cena muito específica declarada na ficha, ex.: várias páginas espalhadas) (regra completa e erro real: `criativo/SKILL.md` § 4). Prompt: `a physical spiral-bound notebook with a metal coil binding along the edge, real thickness, the real pages inside; NOT loose sheets of paper, NOT a single printed page`. Takes de material: reaproveitar os que a oferta já tem; gerar só cena nova da expert segurando o material e no máximo 1 cena com gravação de tela.
