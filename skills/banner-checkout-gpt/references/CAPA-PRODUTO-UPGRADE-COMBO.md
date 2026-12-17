# Capa de produto do checkout — UPGRADE, COMBO e BUMP (receita única)

> Pessoa, 26/10/2026 — terceira vez que corrige isto. A regra existia como frase solta (wiven-checkout
> §2b, CLAUDE.md, memória) e o agente improvisou: **recortou a faixa do título do Oferta Exemplo D e colou
> em cima de um mockup do nicho**. Esta receita é a fonte única; os outros lugares só apontam pra cá.

> **REGRA (07/11/2026, <Oferta Exemplo> FR): ORDER BUMP = CAPA ESPECÍFICA DO PRÓPRIO BUMP, NUNCA A CAPA GENÉRICA DO KIT.**
> Cada bump é produto próprio na gateway (Hotmart/Wiven…) e precisa de imagem própria mostrando AQUELE produto:
> título do bump integrado + 1-2 páginas REAIS dele anexadas (mockup A4 grimório), numa geração só. Anexos: referência
> de composição (1) + capa oficial da oferta só pra estilo (2) + páginas reais do bump (3..). Salvar `produto/CAPA-BUMP-<ITEM>.jpg`
> (1000×1000, ≤250 KB). Hotmart: `products/manage/<id>/info`, `upload 'input[type=file]'` + botão Salvar (scrollIntoView, clique por mouse) e conferir recarregando.
> Provar com print do checkout mostrando cada bump com sua capa.

## O erro que não se repete (prova real)

`LOW-TICKET/MODELOS/REFERENCIAS-VISUAIS/ERRADO-upgrade-titulo-colado-nicho.jpg` — capa do upgrade do
nicho (16/10): faixa "UPGRADE PARA COMPLETO" **navy/vermelho do Oferta Exemplo D** recortada e colada no topo de
um mockup roxo/dourado do nicho. Defeitos: emenda visível, paleta de outra oferta, título cobrindo as
capas de trás, e mostra só o principal (não o pacote completo).

**Proibido, sem exceção:** Pillow/ImageMagick/HTML/canvas pra pôr texto na capa; recortar título de uma
imagem e colar em outra; pegar mockup pronto e escrever por cima; reaproveitar arte de outra oferta.
**A imagem inteira nasce numa geração só do GPT**, com o título fazendo parte da composição.

## Referências aprovadas (anexar como referência de ESTILO, nunca de conteúdo)

| Tipo | Arquivo (`LOW-TICKET/MODELOS/REFERENCIAS-VISUAIS/`) | O que copiar dela |
|---|---|---|
| Upgrade | `upgrade-para-completo-exemplo-Oferta Exemplo D.png` | título enorme em 2 linhas ("UPGRADE PARA" menor / "COMPLETO" gigante) sobre pincelada amarela+vermelha, seta curva apontando pro pacote, **pacote COMPLETO inteiro** espalhado embaixo (principal no centro + todas as capas de bônus + páginas/cards abertos) |
| Combo | `combo-especial-exemplo-Oferta Exemplo D.png` | selo/emblema "COMBO ESPECIAL" (escudo + faixa) no topo, **as capas dos itens do combo em 3D**, principal maior no centro e os outros dos lados, fundo limpo |

O estilo é do Oferta Exemplo D, mas a **paleta e a tipografia são da oferta** (`OFERTAS/<slug>/DESIGN-SYSTEM.md`).
nicho = roxo/dourado/creme, serifada clássica — nunca navy/vermelho.

## Anexos (ordem)

1. A referência de estilo da tabela acima (1 arquivo).
2. As **capas reais** de cada item que aparece (principal + bônus no upgrade; os itens do combo no combo)
   — capa oficial pronta (`produto/`, `site/painel/conteudo/<item>/pagina-01-capa.*`, `produto/ORDER-BUMPS/<item>/capa.png`).
3. Upgrade: + 2 páginas internas reais pra aparecerem abertas.
Item sem capa real ainda (ex.: bump novo sem MVP) = **gerar a capa dele antes** (capa sozinha, mesma
identidade); nunca deixar o GPT inventar capa de item no meio da composição.

## Prompt-base (sem aspas duplas no texto; acentos explícitos; idioma declarado)

**Upgrade:**
```
Crie UMA imagem quadrada 1:1, arte de produto para checkout, em português do Brasil com acentuação correta.
Use a imagem 1 SÓ como referência de composição e estilo do título — não copie cores, textos nem produtos dela.
Título integrado na arte, enorme, em duas linhas: UPGRADE PARA (menor) e COMPLETO (gigante), com pincelada/faixa
atrás do texto e uma seta curva apontando para o pacote. O título faz parte da ilustração, mesma luz e textura.
Abaixo, o pacote COMPLETO da oferta <NOME>: o livro principal no centro (capa da imagem 2) e as capas dos bônus
ao redor (imagens 3..N), em mockup 3D realista, mais 2 páginas internas abertas (imagens finais). Use as capas
exatamente como estão, sem redesenhar nem trocar texto delas. Nenhuma capa cortada pelo título.
Paleta da oferta: <tokens do DESIGN-SYSTEM>. Tipografia do título: <fonte/estilo>. Sem preço, sem selo de desconto.
CRÍTICO: não reproduza nada do Oferta Exemplo D da referência.
```
**Combo:**
```
Crie UMA imagem quadrada 1:1, arte de produto para checkout, em português do Brasil com acentuação correta.
Use a imagem 1 SÓ como referência de composição: emblema com o título no topo e as capas em 3D embaixo.
Emblema integrado na arte com o texto COMBO ESPECIAL (ou COMBO <NOME CURTO>), grande e legível.
Abaixo, os <N> itens do combo em mockup 3D de livro, lado a lado (o principal do combo maior, no centro), usando
exatamente as capas das imagens 2..N+1, sem redesenhar nem trocar o texto delas, nenhuma cortada.
Paleta da oferta: <tokens>. Sem preço. CRÍTICO: não reproduza nada do Oferta Exemplo D da referência.
```
Combo com 5+ itens: 3 na frente + 2 atrás, todos com título legível; se não couber legível, pedir 2 linhas.

## CAPA DE BÔNUS / BUMP e MOCKUP DO KIT COMPLETO — padrão PREMIUM (regra de 13/12/2026)

Substitui a capa chapada («capa plana de livro») e o mockup simples. Referências aprovadas (anexar como ESTILO, nunca como conteúdo), em `LOW-TICKET/MODELOS/REFERENCIAS-VISUAIS/`:
| Peça | Arquivo | O que copiar |
|---|---|---|
| Kit completo | `kit-completo-premium-exemplo-calendario.png` | coleção densa e rica: faixa-fita no topo com o nome do kit, produto principal grande no centro, bônus ao redor (cada um com etiqueta **BONO**), folhas soltas em leque atrás, faixa-fita embaixo («Acceso inmediato»), moldura ornamental dourada, sombras suaves |
| Capa de bônus/bump | `capa-bump-premium-exemplo-calendario.png` | livro de capa dura em 3D leve (lombada, borda das páginas), etiqueta vermelha BONO no topo, relevo/foil dourado, sombra realista, fundo creme limpo |

**Capa de bônus ou bump (1 geração por item):** SÓ a capinha do livro (sem página solta atrás, a menos que a pessoa peça), capa dura em 3D leve com lombada e borda de páginas, etiqueta BONO, título em relevo dourado, moldura ornamental e a ilustração central do item; **cor da capa = a MESMA da capa do produto principal** (ex.: produto creme com título bordô e moldura dourada → bônus creme com letra bordô e moldura dourada; NUNCA inventar outra cor/material, como couro escuro num produto creme). O «premium» vem só do acabamento: 3D leve, relevo/foil dourado na letra e na moldura, textura sutil de pano/papel, lombada e borda de páginas, sombra. Vale desde a CRIAÇÃO da capa/bônus/bump e do mockup, em toda oferta (regra de 13/12/2026: capa de bônus em cor diferente da do produto é defeito, não estilo). Capa e kit da oferta: conferir contra a capa OFICIAL do `ATIVOS.md` antes de mostrar. Anexos: (1) referência de estilo premium (só acabamento 3D, NUNCA a cor), (2) capa do PRODUTO PRINCIPAL da oferta (cor e vibe), (3) a capa plana atual do item (conteúdo: título, subtítulo, ilustração, rodapé). Prompt pede «redraw much richer and more premium» e declara o texto exato de capa, subtítulo, rodapé e etiqueta. 1:1, 2K.

**Mockup do kit completo (1 geração):** anexos = (1) mockup premium de referência (estilo), (2) capa do principal, (3..) as capas premium dos bônus, (+2) páginas reais do produto. Texto exato nas duas faixas (nome do kit + «N bonos»; entrega imediata). Só entram itens que existem; cada bônus com etiqueta BONO; nada de texto extra nem preço.

**Regras:** gerador = KIE por CLI (`kie-models`, gpt-image-2-image-to-image, ~10 créditos/imagem; é entregável) — GPT Playwright só de reserva. **Primeiro 1 capa, mostrar à pessoa, só então as outras e o mockup do kit** (a capa aprovada vira referência das demais). Oferta Exemplo F: elementos do nicho na arte da PÁGINA. Gate: título e subtítulo certos com acento, etiqueta BONO legível, **cor da capa igual à do produto principal (comparar lado a lado)**, paleta da oferta, nada da referência de estilo (outro produto) dentro da arte.

### Receita APROVADA pela pessoa (13/12/2026) — copiar e preencher

Ordem validada: **1ª capa** (anexos: estilo premium + capa do principal + capa plana do item) → pessoa vê → **as demais** com a 1ª APROVADA como anexo 1 («irmã exata: mesma cor, lombada, moldura, etiqueta, tamanho, ângulo, luz e fundo») → **depois** o mockup do kit com as capas aprovadas. Tamanho 1:1, 2K. Prompt numa linha, sem aspas duplas.

**Prompt da capa** (1ª): `Create ONE square 1:1 premium product image of a single hardcover bonus book, in the finish and 3D style of the first attached image: thick hardcover standing slightly angled in soft 3D with visible spine and page edges, soft realistic shadow, clean warm background with a very soft glow. The second attached image is the main product <NOME>: copy its colors and vibe. The third attached image is the current flat cover of this book: keep its title, subtitle, illustration and footer, redrawn as a rich premium 3D hardcover. The book cover keeps the SAME color scheme as the main product cover: <cor da capa> with <cor das letras> lettering and <moldura>. Premium finish through material and relief only: embossed lettering, fine gold foil frame with small corner ornaments, subtle cloth/paper texture, <cor> cloth spine, small red ribbon tag reading BONO at the top. Cover text exactly: <título>, subtitle <subtítulo>, footer <rodapé>. Tag text exactly: BONO. Show ONLY the single book, no loose sheet, no extra objects, centered, filling most of the frame. All text in correct <idioma> with accents, every letter exactly as written, no other text, no prices.` Irmãs: trocar o anexo 1 pela capa aprovada e dizer «the new book must be its exact sibling».

**Prompt do mockup do kit:** `Create ONE square 1:1 premium product collage image. The first attached image is the STYLE reference only: copy its density and finish, ornate ribbon banners at the top and bottom, products overlapping with soft realistic shadows, loose pages fanned behind, fine golden ornamental border. Do NOT copy its products, colors or text. Show these products EXACTLY as in their attached images: the second image is the MAIN product, large in the center, slightly angled; the next images are the BONO books, each fully visible with readable title and BONO tag, placed around the main one; the last two images are real pages of the product, fanned out behind. Palette strictly from the products. Top ribbon banner reading exactly: <nome do kit> y <N> bonos. Small plaque under it reading exactly: <edição>. Bottom ribbon banner reading exactly: <entrega imediata>. No other text, no prices.`

**Mostrar à pessoa:** abrir a imagem no Firefox (`firefox --new-window file://<caminho>`); o Loupe não abre nesta máquina.

## Mecânica e entrega

- Geração: skill `gpt-imagem-playwright` (`gen2.sh`), **uma imagem por chat**, prompt em arquivo.
- Tamanho final: quadrado ~1000×1000, JPEG `-strip`, **≤ 250 KB** (é imagem de produto/bump no checkout).
- Salvar em `OFERTAS/<slug>/checkout/order-bumps/<item>.jpg` (bruto do GPT em `checkout/order-bumps/_brutos/`).
- Subir na Wiven pela `wiven-checkout` §1b (API, campo `files`, um produto por vez).

## Gate antes de mostrar à pessoa (olhar a imagem, não o log)

1. Título integrado (sem emenda, sem faixa retangular de outra cor colada, mesma iluminação).
2. Texto do título e das capas escrito certo, com acento.
3. Paleta da oferta, nada da referência (nenhum lutador, nenhum navy/vermelho em oferta que não é).
4. Upgrade mostra o pacote completo (principal + todos os bônus); combo mostra todos os itens dele.
5. Nenhuma capa cortada ou coberta pelo título.
6. Peso ≤ 250 KB e quadrado.
Falhou um = regerar (ajustar o prompt), nunca consertar com edição por cima.


## Fundo da capa de bump/bônus: nunca preto (regra de 14/12/2026, vale pra todo idioma)
Capa de order bump / bônus (livro 3D, kit) sai **sobre fundo creme claro** (`251,244,232`, igual aos bumps de nicho), nunca preto. Preto aparece quando o PNG com transparência é achatado em JPEG: no checkout o bump fica com uma caixa preta atrás. Ao gerar ou subir capa de bump:
1. Peça no prompt «fundo creme liso (#FBF4E8), sem preto, sem transparência».
2. Antes de subir, confira o canto da imagem (`Image.getpixel((2,2))`): se vier `(0,0,0)`, rode `scripts/fundo-creme-bump.py <entrada> <saida.webp>` (troca só o fundo, sem mexer no livro; sai 800×800 WebP leve, abaixo de 150 KB, o limite do Trackeador).
3. Suba com `trackeador cg biblioteca editar <id> --imagem <saida.webp>` em **cada** item da Biblioteca que usa a capa (o mesmo bump em preços diferentes são itens separados).
Caso real: Oferta Exemplo I de Produto Exemplo (PT e ES) saíram com fundo preto e foram corrigidos em 14/12/2026.
