# Formato 18 · Personagem animado (minissérie de mascote) — 26/11/2026
Origem: vídeo orgânico de uma amiga da pessoa (nicho auriculoterapia): uma **orelha 3D estilo desenho, de jaleco, óculos na testa**, fala direto pra câmera num cenário fixo (clínica), legenda grande palavra por palavra, fecho com card «Amanhã na série: …?». Ela posta como **minissérie** no Instagram porque vê venda vindo de lá. Material de referência: `_trabalho/personagem-animado/ref/`.

- **Mídia:** vídeo 9:16, ~8-30 s. Personagem fala (voz própria, fixa por personagem), legenda em destaque, cenário igual em todos os episódios. Fecho: card escuro com gancho do próximo episódio ou CTA.
- **Quando serve:** produto cuja «coisa central» vira personagem (órgão, objeto, fruta, símbolo do nicho). O personagem é o produto/tema falando em 1ª pessoa («eu tenho um universo de pontos, eu te mostro um por um»).

## Receita (ordem obrigatória)
1. **Criar o personagem no GPT** (skill `gpt-imagem-playwright`): o mascote do produto/tema, estilo 3D desenho, roupa/acessório que o identifica, rosto expressivo. Aprovar com a pessoa.
2. **Folha de personagem** (character sheet, uma imagem): o mesmo personagem em **várias poses e expressões** — frente, 3/4, perfil, feliz, rindo, surpreso, bravo, apontando, mãos na cintura. Anexar o personagem aprovado (regra `gpt-sempre-anexar-original`). Nome do arquivo: `ref-<personagem>-OFICIAL-folha`.
3. **Roteiros em lote** (vários episódios de uma vez, para ir postando): cada um com gancho curto, 1 ideia, fecho de série.
4. **Antes de cada vídeo: montar o STORYBOARD em imagem** — uma imagem única com os quadros do vídeo na ordem (pose + cenário + fala de cada quadro). Mostrar/aprovar antes de gastar crédito de vídeo.
5. **Vídeo:** cada quadro do storyboard vira clipe (Flow, `flow-mcp`) com a folha + cenário anexados; voz fixa do personagem; edição por `ctv-edicao` (legenda palavra por palavra, fecho).
6. **Série:** cenário e voz iguais sempre; fecho anuncia o próximo episódio.

## Regras
- Personagem e cenário **não mudam** entre episódios (consistência = anexar sempre a folha oficial).
- Storyboard é gate: sem storyboard aprovado não gera vídeo.
- Fatos do produto conferidos; nada que o produto não entrega; prova social só se liberada.
- Dado pessoal (nome do personagem da amiga, perfil dela) não entra aqui: só `_trabalho/` da oferta.
