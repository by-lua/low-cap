# Imagem animada — receita (regra de 14/11/2026)

> **Padrão 22/11/2026 (pessoa): a imagem animada sai em 9:16 (1080×1920) com a base RECRIADA — nunca barras, blur ou cor chapada.** O essencial (headline, material, botão/seta/valor, selo) fica na zona segura 4:5 central (y 285–1635); a cena continua em cima e embaixo. Receita § 9. Onde esta receita diz «4:5 / 1080×1350» é a arte/zona segura. Música: **−28 dB** (§ 4).

Formato 14 do catálogo (`ctv-formatos`): a **imagem estática validada ganha uma versão animada como peça NOVA**.
A estática continua valendo; a animada entra em campanha nova.
Vale para toda oferta. Esta receita é o passo a passo; regra de oferta (elenco, preço, texto) mora no `ATIVOS.md`
e na ficha da leva.

## 🔒 Regra (16/11/2026) — o que é código e o que é Flow
1. **Imagem animada (formato 14) = a peça estática de anúncio (título, pessoa, páginas, cena) animada POR CÓDIGO: só botão, seta e valor se mexem.** Pessoa na peça é normal; o que se mexe é só o CTA. Não vai pro Flow.
2. **Cena/take que iria pro Flow (vídeo UGC/expert/mãos) NUNCA é «animada por código»** (zoom, pan, balanço numa foto no lugar do clipe): fica feio. Take de vídeo = clipe do Flow.
3. **Take do entregável «por dentro» (tela do painel, página aberta, gravação de tela) NUNCA vai pro Flow:** é a gravação real da pessoa ou a página real do kit.
4. **A imagem que vai ser animada por código é gerada SEM botão, SEM seta e SEM valor/preço** (entram por código depois). Headline e selo ficam na arte como saíram do GPT.
5. Trilha do projeto no lugar de áudio; 4:5 1080×1350.

## 0. Regra de ouro: a arte já vem pronta; só o CTA se mexe

A imagem animada **não** é a estática com um zoom em cima, nem base "sem texto" com headline refeita por código.

| Arquivo | O que é | Onde vai |
|---|---|---|
| **Estática completa** (`<PEÇA>.png`) | peça pronta saindo do GPT: headline, selo, pessoa, cena, páginas reais, botão e seta — tudo desenhado na arte | arquivo final da peça |
| **Base da animação** (`nossa/<PEÇA>-base-v2.png`) | **a MESMA peça completa, só sem botão, sem seta e sem valor**: headline, selo, pessoa, cena e páginas ficam **idênticos e parados** | fundo da animação |

**O que anima (e é a única coisa que anima):**
1. **botão** — entrada (pop) e pulso até o fim;
2. **seta vermelha** acima do botão, fora dele, pulando e apontando para ele;
3. **valor/preço** — só quando a peça tem preço; pulsa no lugar, sem cobrir rosto nem página.

**Nada mais se mexe.** Headline, selo, pessoa, cena e páginas **não entram por código e não animam**;
não há zoom, pan nem movimento de fundo. Base com texto reescrito por código = texto duplicado/desalinhado; base
"sem headline" = peça refeita à mão, proibida.

## 1. Estática (GPT)

1. Anexar a peça-modelo/vencedora + referência de pessoa/produto. Prompt diz **o que muda** e manda manter o resto
   (regra do copo azul: `COPO-AZUL-PROCEDIMENTO.md`).
2. Pedir texto no idioma com acento explícito e a saída **4:5, 1080×1350**.
3. **O GPT quase nunca entrega 1080×1350 exato** (sai 1092×1440, 1122×1402, 1086×1448…). Converter assim:
   - medir o conteúdo antes de cortar (headline e CTA **não** podem ser cortados);
   - cortar o excedente de altura nas margens vazias e escalar para 1080×1350;
   - compressão vertical acima de ~3% ou corte que toque texto/CTA → **regerar**, não forçar.
4. Salvar a peça final e o bruto (`nossa/raw.png`) — o bruto é a referência da base.

## 2. Base da animação (mesma peça, sem botão/seta/valor)

1. **Primeiro caminho (economiza cota):** tirar o botão/seta/valor da **própria estática**, cobrindo só aquela
   área com o trecho correspondente de uma imagem da **mesma cena** sem botão (ex.: madeira da mesa em
   `nossa/<PEÇA>-base-limpa.png`, quando existir) com **máscara suave**; conferir a emenda em 1:1.
   A máscara precisa ser **maior que o botão** (borda + sombra) e o desfoque da máscara só pode cair em fundo,
   nunca na borda do botão — senão sobra um anel fantasma.
2. **Encaixe visível (anel, textura ou cor diferente):** gerar no GPT a base, anexando **só a estática aprovada**,
   com o prompt: «mantenha TUDO exatamente como está — headline, selo, pessoa, rosto, cabelo, cenário,
   luz, material, páginas impressas e todo o texto; remova APENAS o botão, a seta vermelha e o valor/preço; nada de
   texto novo, sem overlay». Se o GPT redesenhar página ou texto, **regerar** — não aceitar.
3. **Nunca** pedir base "sem headline" nem "sem selo": isso é a peça refeita, não a base.
4. Converter para 1080×1350 e salvar em `nossa/<PEÇA>-base-v2.png`.

## 3. Camada animada (código — Remotion)

Base de referência: `_skills/ctv-formatos/scripts/animar-imagem/` (seta + botão/valor) e composições já feitas em
`criativos/.../nossa/intermediarios/remotion*/src/index.jsx`. Montar dentro da pasta da peça, sempre.

- **Duração:** 7,2 s a 30 fps = **216 quadros**; 1080×1350 (4:5).
- **Fundo:** a base, **parada**. Zero zoom, zero pan, zero pulso de cena.
- **Botão:** entra com pop (spring 0,6→1) e depois **pulsa** (~1,035, ~1 ciclo/s) até o fim. Para ficar **idêntico à
  arte**, extrair o botão da estática (recorte com alpha, ~2 px de borda) e animar esse PNG na **mesma posição**;
  `transform-origin` no centro inferior quando o botão encosta na base do quadro. Redesenhar por código só quando o
  botão da arte não existir; aí o desenho tem que casar com a arte.
- **Seta vermelha:** acima do botão, **fora** dele, apontando para baixo, vermelha com contorno branco; entra depois do
  botão e pula ~6-10 px. Tem que caber no vão entre a cena e o botão: **nunca cobrir texto**. Vão curto = seta menor,
  não seta por cima da headline.
- **Botão e seta mais ALTOS, longe da borda de baixo (regra de 14/11/2026: «seria melhor o botão e a seta um pouco mais altos, pra não cortar»):** em toda imagem de feed 4:5 (1080×1350), estática ou animada, a **base do botão fica a ≥ 8% da borda inferior (≈ 108 px: base do botão em y ≤ 1240)** e a seta sobe junto; o feed/corte do Meta come a borda e o botão que encosta nela sai cortado. Escrever no prompt do GPT: «the button sits clearly above the bottom edge, with at least 8% empty margin below it, the arrow above the button, nothing touching the edge». Na animada, a posição do botão da base e do PNG do botão seguem a mesma margem. Erro real: CT25 AR saiu com o botão em y 1248–1352 (encostado no fundo); ficou como está, mas toda peça nova já sai com a margem. Conferir antes de mostrar: botão tocando a borda = regerar.
- **Valor/preço:** selo verde «Desde $<preço do plano mais barato>» pulsando; quando a peça abre espaço de parede/mesa vazio (ex.: onde ficava a nota proibida), o selo vai ali. Só se a peça tem preço; pulsa no lugar, sem cobrir rosto nem página. Peça sem preço não ganha valor.
- **Texto por código:** só existe se o botão/valor forem redesenhados; headline e selo **nunca** são texto de
  código. Fonte, se houver, baixada para `public/` com `@font-face` + `document.fonts.load` (nunca Google Fonts).
- **Render:** `--image-format=png --pixel-format=yuv420p --color-space=bt709 --crf=14 --x264-preset=slow`, escala 1.

## 4. Trilha (música)

- **🔒 OBRIGATÓRIO (regra de 16/11/2026): TODO vídeo de imagem animada leva música de fundo. Animada sem trilha não é entregue.** O gate de entrega confere `ffprobe` (stream de áudio presente) e `volumedetect` (−24 a −27 dB na imagem animada). (A regra «sem música» do Flow vale só para o clipe gerado; a trilha entra na montagem.)
- **Imagem animada com música** é o padrão da pessoa: imagem parada com trilha prende mais que imagem parada muda.
- **Trilha nova só quando o projeto não tem uma do clima do produto (regra de 22/11/2026): criar no Suno (plano grátis) uma faixa curta do tema do produto e baixar pelo downloader `https://usesuno.com/pt-br/tools/downloader/`** (colar só o link público da faixa; **nunca** login ou credencial nesse site de terceiros). ⚠ **Licença:** no plano grátis do Suno a faixa é, em geral, de uso não comercial; anúncio é uso comercial. Conferir os termos atuais e **a pessoa decide** (plano pago, ou outra fonte) antes de publicar. Guardar a faixa no banco de trilhas da oferta, com tema e origem anotados.
- **Reaproveitar trilha que já existe no projeto** (a mesma usada nos vídeos/peças da oferta). **Nunca** gerar áudio por
  API nesta etapa — não há chave de áudio na squad.
- **A trilha TEM que combinar com o produto, sempre (regra de 16/11/2026):** escolher pelo clima do produto (Oferta Exemplo E/lua/bruxaria natural = misteriosa, piano suave, ambiente, meditação; nunca trilha genérica, animada ou de outro nicho). O banco `OFERTAS/oferta-exemplot/criativos/BR/_ASSETS/trilhas/` tem `misteriosa-piano.mp3`, `ambient-drone.mp3`, `meditacao.mp3`; escolher por tema e registrar qual no `ATIVOS.md`/`modificacoes.md`. Não dá para ouvir: avisar a pessoa qual trilha entrou.
- **Nível da imagem animada (atualizado 22/11/2026): −28 dB de média (±1,5).** Histórico: 16/11 a pessoa pediu «um pouco mais baixo» que −21 dB (→ −24 a −27); em 22/11 a trilha a ≈ −22 dB ficou alta e ela mandou **cortar para 50 % do volume** (−6 dB → ≈ −28 dB). Conferir com `volumedetect`; ouvir a 1ª peça.
- Fade-in curto no começo (~10 quadros) e **fade-out no fim** (~últimos 30 quadros) — o vídeo nunca corta a música
  no meio da frase musical.
- `<Audio>` dentro da composição: o áudio já sai no render (AAC 48 kHz).

## 5. Fecho

- A peça termina **com o CTA na tela**: botão pulsando + seta, no último quadro. Sem card preto (o card é do vídeo).
- Música não pode terminar antes da imagem: conferir a duração do render contra a trilha.

## 6. QA (bloqueante antes de entregar)

1. `ffprobe`: **1080×1350**, duração ~7,2 s, **stream de áudio presente** (aac, 48 kHz).
2. `volumedetect`: média ≈ −28 dB (±1,5; imagem animada); sem pico estourando; trilha combina com o produto.
3. **Folha de quadros** (estática | base | quadro do meio | quadro final): headline/selo idênticos à
   estática, botão e seta na posição certa, nada sobreposto ao rosto, nada cortado nas margens.
4. **Só o CTA se mexe:** comparar dois quadros (meio × fim) e conferir que fora do botão/seta (e valor) nada mudou.
5. **Crop do texto:** headline e botão com acento correto no idioma; páginas do produto legíveis e no idioma.
6. **Rosto × referência do elenco** lado a lado (mesma pessoa da § 7 do `ATIVOS.md`).
7. Conferir que a base **não** tem botão/seta/valor e que a estática final **tem** tudo.

## 7. Arquivos que a peça deixa na pasta

```
<CT>-<tipo>-.../
  <PEÇA>.png                    estática completa (GPT)
  <PEÇA>-animado.mp4            animada (4:5, 7,2 s, com trilha)
  anuncio.md                    texto principal/título/descrição (idioma do mercado + PT ao lado)
  nossa/
    modificacoes.md             o que mudou (copo azul)
    prompt-estatico.txt
    prompt-base.txt             só quando a base foi gerada no GPT
    <PEÇA>-base-v2.png          peça completa sem botão/seta/valor (fundo da animação)
    button-<ct>.png             botão extraído da estática (quando animado como imagem)
    refs/                       referências anexadas, JPG <1 MB
    qa/conferencia-v2.png       folha estática | base | meio | final
    intermediarios/remotion*/   src/index.jsx, public/ (base, botão, trilha), package.json
```

## 8. Erros que já custaram peça

- Montar texto/selo/botão **por script sobre a estática** quando a peça é estática: proibido (`criativo` § 3).
  Por código só a camada de CTA da versão animada, sobre a base.
- **Animar headline ou selo** (regra revogada 14/11/2026): eles já vêm prontos na base e ficam parados.
- **Zoom/pan no fundo:** o fundo não se mexe; movimento é só do botão e da seta.
- Usar a estática completa como base sem tirar o botão: o CTA aparece duas vezes e o texto do GPT briga com o do código.
- Máscara da emenda do mesmo tamanho do botão: sobra anel fantasma da borda roxa.
- Cortar 4:5 sem olhar: corta a base do botão ou o topo da headline. Medir antes.
- Trilha nova inventada ou áudio por API: a trilha é a do projeto.
- Esquecer o fade-out: o vídeo termina com a música cortada no meio.

## 9. Saída em 9:16 = RECRIAR a imagem (regra de 22/11/2026; vale para TODA animada, BidCap ou não)
**Proibido:** embrulhar a arte 4:5 em 9:16 com faixas desfocadas, bordas, cor chapada ou espelhamento (feito e reprovado em 22/11: «exatamente o que eu disse para não fazer»). O script `story-9x16.sh` foi desligado.
**Certo:** a base é uma imagem 9:16 de verdade (1080×1920), com o **conteúdo essencial na zona segura 4:5 central (1080×1350, y 285–1635)**: headline (fora dos 14 % do topo e dos 20 % de baixo do 9:16), material, selo, valor, botão e seta. A cena continua naturalmente acima e abaixo (mesa, parede, objetos). O feed recorta 4:5 e não perde nada; o story mostra a cena inteira.
- **Peça NOVA:** gerar a estática já em 9:16 no GPT (`vertical 9:16, 1080x1920`), com o prompt dizendo: «all essential content (headline, material, price badge, button area) stays inside the central 4:5 safe area (middle 1350 px); the scene continues naturally above and below; no bars, no blur bands, no solid color strips». Depois: base sem botão/seta/valor (§ 5) e animar.
- **Peça EXISTENTE em 4:5 (recriar):** (1) anexar a estática/base 4:5 ao GPT e pedir: «extend this image to vertical 9:16 (1080x1920). Keep the existing image EXACTLY as it is in the central area, do not redraw, move or rewrite anything in it. Continue the scene naturally above and below (same table, wall, light, props). No bars, no blur, no mirrored strips»; (2) **recolar a arte original 4:5 sobre o centro** da imagem do GPT (y 285–1635), com borda suave de ~24 px para esconder a emenda — garante que texto, páginas e material fiquem idênticos à peça aprovada; (3) conferir que cima e baixo parecem a mesma cena (nada de faixa, repetição ou texto novo); (4) conferir a margem: botão ≥ 8 % da borda da arte 4:5, títulos fora das zonas de interface do story.
- **Animar:** `animar-imagem.sh <base-1080x1920.png> <saida.mp4> [props.json]` detecta 9:16 sozinho; o CTA (botão, seta, valor) usa as MESMAS coordenadas da arte 4:5 e a composição os desloca +285 px. Trilha obrigatória, tema do produto, **−28 dB** (§ 4). Saída 1080×1920, 7,2 s, com áudio.
- **Gate:** `ffprobe` 1080×1920 · olhar 3 quadros (nenhuma faixa/borda; centro idêntico à arte aprovada) · `volumedetect` ≈ −28 dB · botão/seta fora da borda inferior da arte 4:5. Mostrar a 1ª peça de cada oferta à pessoa antes de fazer as outras.

**Comandos prontos (testado em 22/11/2026, CTV 36 FR, 1ª peça recriada):**
1. **Mandar o ORIGINAL de referência (regra de 22/11: «não esqueça de mandar o original de referência»):** a ref anexada ao GPT é a própria arte 4:5 aprovada (para a animada, a base sem botão/seta/valor). Sem anexo o GPT inventa outra cena. Conferir no chat que o anexo (`Anexo do usuário 1080×1350`) subiu.
2. Prompt de extensão (arquivo dentro da pasta da peça, ex.: `nossa/9x16/prompt-estender.txt`): «Extend this image to a vertical 9:16 aspect ratio (1080x1920). Keep the existing image EXACTLY as it is in the central area: do not redraw, move, resize, crop or rewrite anything in it … Continue the scene naturally above and below … Add nothing new … NO bars, NO blur bands, NO mirrored strips, NO solid color strips, NO borders».
3. Gerar: `S=$(lane.sh take gpt-minhaconta <lane>)` (a sessão é `gpt-minhaconta-<lane>`), depois `GPT_S=gpt-minhaconta-<lane> GPT_TAB=<lane> gerar-1-imagem.sh prompt.txt saida.png <arte-4x5.png>` (a geração leva ~10 min; rodar em background). O GPT devolve ~941×1672 (9:16).
4. **Recolar o original no centro:** `python3 ctv-formatos/scripts/animar-imagem/recolar-9x16.py <arte-4x5.png> <gpt-estendida.png> <base-1080x1920.png>` (escala a extensão para 1080×1920, cola a arte em y 285 com borda suave de 24 px). Olhar a base: sem faixa, sem emenda, texto idêntico.
5. **Animar com trilha (obrigatória):** `TRILHA=<criativos/_trilha/…mp3> animar-imagem.sh <base-1080x1920.png> <saida.mp4> <props.json>` — o script agora renderiza `yuv420p/bt709` CRF 14 e mixa a trilha a **−28 dB** com fade-in 0,4 s e fade-out 1,25 s (sem `TRILHA` ele falha). O `props.json` da arte 4:5 serve igual (a composição desloca +285 px).
6. Gate: `ffprobe` 1080×1920 yuv420p bt709 com stream de áudio · `volumedetect` ≈ −28 dB · 3 quadros (0,3 s · 3 s · 6,5 s) sem faixa · botão ≥ 8 % acima da borda da arte 4:5 (base do botão em y ≤ 1240+285). Final solto na pasta do CT (`CTVnn-<idioma>-v2-animado.mp4`); o 4:5 antigo vai para `nossa/`.
Erro real 22/11: a 1ª versão saiu MUDA (−91 dB) porque o `animar-imagem.sh` não mixava trilha; corrigido, agora a trilha é parte do script.

**🔒 Trilha e nível definitivos (regra de 22/11/2026, CTV 36 FR):** a −28 dB (piano misterioso) ficou alta e «solta». Ela pediu música **mais harmoniosa e mais baixa**, aprovou a **meditação** (faixa constante, sem picos de nota; diferença média→pico ≈ 11 dB, o piano tinha ≈ 19 dB) e mandou baixar mais «uns 50%». **Padrão: trilha de meditação (`criativos/_trilha/trilha-meditacao.mp3` ou `oferta-exemplot/.../trilhas/meditacao.mp3`), a partir de ~20 s da faixa, média ≈ −41 dB (±1,5), pico ≈ −30 dB, fade-in 0,6 s, fade-out 1,25 s.** Isto SUBSTITUI o «−28 dB» dos § 4 e § 9 acima. Piano/drone só se a pessoa pedir. `animar-imagem.sh` já mixa assim (`LEVEL_DB` muda o nível; `TRILHA` escolhe o arquivo; `TRILHA_SS` = segundo de início na faixa, padrão 20).

**Trocar a trilha de animada que já existe (todas as ofertas, 22/11/2026):** `TRILHA=<trilha-meditacao.mp3> BACKUP_DIR=OFERTAS/<slug>/_descartado/2026-11-22-trilha-antiga ctv-formatos/scripts/animar-imagem/trocar-trilha.sh <animada.mp4> […]` — não recodifica o vídeo, guarda o original no backup e deixa a média em ≈ −42 dB. Aplicado em 22/11 em 30 animadas 4:5/9:16 do <Oferta Exemplo>, Oferta Exemplo E AR, <Oferta Exemplo> e <Oferta Exemplo> (os CTV 5 e 6 antigos de 1080×1440 ficaram de fora). Animada nova sempre sai com a trilha pelo `animar-imagem.sh` (`TRILHA=`).

## 🔒 REGRA DURA (regra de 22/11/2026): imagem animada é SEMPRE 9:16 (1080×1920), com TODO o conteúdo na zona segura 4:5 central (y 285–1635)
Não há mais animada 4:5 como entrega, em nenhuma oferta, nova ou antiga. Peça nova nasce 9:16 (ou base 4:5 recriada pelo `recriar-animada-9x16.sh`); peça antiga é recriada antes de ir para o ar/BidCap. Conteúdo = headline, selo, material, pessoa, botão, seta, valor: nada disso fora do centro 4:5; a cena só continua em cima e embaixo. Comando único: `TRILHA=<meditação.mp3> ctv-formatos/scripts/animar-imagem/recriar-animada-9x16.sh <base-4x5-sem-botao.png> <props.json> <saida.mp4> <lane-gpt>` (GPT recebe o ORIGINAL anexado → recola o original no centro → anima CTA → trilha −41 dB). `animar-imagem.sh` recusa base 4:5 (a menos que `ALLOW_4X5=1`, só teste interno). Gate antes de mostrar: 1080×1920, nenhuma barra/blur, conteúdo dentro de y 285–1635.
