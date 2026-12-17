# Motion RICO por especificação (Remotion) — padrão de motion de criativo (Lua, 09/12/2026)

**Substitui o `motion-preto.py` (desenho em linha com PIL) como padrão.** A pessoa achou o motion de linha «muito básico/feio» e apontou o nível certo: os motions da pasta `TRACKEADOR-SOCIAL/referencias-Mentor/motion-escala-diaria`, `motion-madrugada` e `motion-rastreamento-avancado` (cartões com ícone e brilho, barras com número, fluxos, pontos acendendo, legenda em frases com a palavra falada no acento). O kit `scripts/motion-kit/` reproduz esse padrão por **especificação** (um `spec.json` por criativo, sem escrever TSX para o caso comum). `motion-preto.py` fica só como fallback sem Node.

## Pipeline (cada passo termina com a prova)
1. **Ficha**: para cada cena, a fala e a IDEIA que ela mostra (tabela abaixo). Mostrar à pessoa a copy e a lista de cenas antes de gerar.
2. **Preparar**: `scripts/motion-kit/scripts/preparar.sh <criativo>/motion-remotion` (copia o kit e liga o `node_modules`; se não achar, `npm install`).
3. **Escrever `public/spec.json`**: `tema.accent` (cor DA OFERTA, nunca a de outra marca), `voz_id` (voz fixa do elenco), `lang`, `cenas[]` = `{id, tipo, titulo, fala, params}`. `**palavra**` no `titulo` pinta no acento.
4. **Voz com tempo por palavra**: `gerar-voz-spec.py <criativo>/motion-remotion` (ElevenLabs with-timestamps; `ELEVEN_SO=c2,c3` regera só essas cenas). A legenda e a duração de cada cena saem do áudio real (cena = voz + 0,85 s).
5. **Prévia** (metade da resolução, ~3 min): `render.sh <pasta> <out/previa.mp4> 0.5` e **conferir a folha de quadros** (`ffmpeg … tile`): desenho bate com a fala, nada sobrepõe a legenda (zona do conteúdo y 520–1380, legenda y≈1430), números verdadeiros.
6. **Final**: `render.sh <pasta> <out/motion-final.mp4> 1` (1080×1920, com a voz).
7. **Montar** com `montar-motion-takes-card.py` usando `"motion": []` e `"motion_pronto": "<…/motion-final.mp4>"`: motion rico → takes do material (falas que nomeiam o produto) → CTA. Falas de motion NÃO podem nomear o produto (`"nomes_produto"`, lição 11 de `FORMATOS-ABERTURA-REMIX-E-MOTION.md`).

## Cenas disponíveis (`tipo`) e para que ideia servem
| tipo | params | Quando usar |
|---|---|---|
| `cards` | `itens[{icone,rotulo,sub}]`, `ciclo`, `foco[]` | apresentar 2–4 coisas (os 4 evangelhos, 3 passos, 4 formas); `ciclo:true` acende um a um |
| `barras` | `itens[{r,v}]`, `foco`, `unidad`, `nota` | comparar quantidades REAIS (capítulos, preços, dias); uma barra em foco com etiqueta |
| `linha_tempo` | `nos[{r}]`, `icone`, `nota` | ordem/linhagem/etapas (elementos do nicho, antes→depois) |
| `chips` | `icone`, `itens[str]`, `nota` | exemplos concretos do que a coisa contém (elementos do nicho, temas, itens) |
| `pontos` | `n`, `icone`, `legenda` | contagem com cadência (7 sinais, 12 meses) + número final |
| `converge` | `fontes[{icone,rotulo}]`, `centro{icone,rotulo}` | várias visões → uma conclusão |
| `numero` | `n`, `icone`, `legenda` | um número grande que conta até o valor |
| `fluxo` | `de{icone,rotulo}`, `para{icone,rotulo}`, `rotuloSeta` | de A para B (problema → solução) |
Ícones em `src/kit/icons.tsx` (book, crown, heart, sun, cross, zap, tree, person, check, calendar, moon, star, eye, map, file, clock, target, scroll, dove). **Tema novo = ícone novo no mesmo arquivo** e, se preciso, função de cena nova em `src/kit/scenes.tsx` (registrar em `SCENE_TYPES`); nunca texto de oferta dentro do kit.

## Regras de design (medidas nos motions de referência)
- Fundo `#050505`, **um acento** (o da oferta) + branco + cinza `#8A8A8A`. Cartões: quadrado arredondado, borda branca fina; o ATIVO ganha borda e ícone no acento com brilho pulsando.
- Título pequeno no topo (17% da altura), uma ideia por cena, 6–8 s no máximo; entrada escalonada (0,2–0,4 s por peça); crossfade de 0,3 s entre cenas.
- **Dado verdadeiro no desenho**: número de capítulos, ordem, nomes reais do conteúdo (conferir contra a fonte); nunca número inventado. Exemplo ilustrativo vem marcado.
- Legenda em **frases**, palavra falada agora no acento, ditas em branco, as que faltam a 42 %.
- Conteúdo entre y 520 e 1380; nada abaixo de 78 % (interface do Instagram); legenda nunca coberta por pílula/etiqueta.
- O motion acaba onde a fala NOMEIA o produto; dali entra o material real (lição 11).

## Caso real que gerou o kit
CT22 do Oferta Exemplo B AR: versão 1 (linha branca em PIL, nicho aberta/fechada) reprovada como «muito feia»; versão 2 com este kit (cartões dourados com os elementos do nicho, barras de capítulos com um item em foco, linha do tempo da elementos do nicho, pílulas de elementos do nicho, 7 pontos acendendo, 4 visões convergindo em uma pessoa). Pasta: `criativos/CT22-…/motion-remotion/` (spec em `public/spec.json`).
