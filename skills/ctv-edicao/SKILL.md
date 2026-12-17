---
name: ctv-edicao
description: Regras de edição de vídeo de anúncio do sistema LOW-TICKET — fonte única pra todo formato (demonstrativo, UGC, expert, caixinha, POV…): ordem de montagem, corte, layouts, velocidade, legenda, texto no topo, áudio, fecho com card CTA mudo, margem e QA. Use sempre que for montar ou revisar um vídeo de criativo.
---

<!-- gate-anti-vazamento -->
> **🔒 GATE ANTI-VAZAMENTO (obrigatório, vale antes de qualquer passo desta skill).** Esta skill é **modelo** reutilizável e compartilhável: nada de oferta real entra nela nem sai dela para um pacote público. Isso inclui **imagem** (capa, mockup, story, print de página ou de checkout, foto de produto, depoimento, rosto de pessoa real, print de anúncio ou de vídeo de terceiros), **nome** (oferta, produto, marca, expert, mentor, concorrente, cliente), **preço, copy, domínio, conta e ID**. Em exemplo, use `Oferta Exemplo`, `nicho`, `Mentor`.
> **Onde esta skill pedir uma imagem de REFERÊNCIA:** use só (1) a que a **pessoa anexar nesta sessão** (fica na pasta da oferta dela, nunca em `skills/`), (2) uma **imagem gerada nova**, sem marca, sem nome e sem rosto real, ou (3) a **descrição escrita** em `low-ticket/references/REFERENCIAS-VISUAIS.md`: descreva à pessoa o que ela precisa trazer e **pergunte**, em vez de inventar ou de buscar em outra oferta. Se um passo citar um arquivo de imagem que não existe aqui, ele pertence a uma oferta real e foi retirado de propósito.
> Regra completa e checklist de saída: `low-ticket/references/GATE-ANTI-VAZAMENTO.md`.

# ctv-edicao — edição (fonte única)
> **Setup de geração (regra de 04/12/2026): padrão = KIE (imagem KIE, vídeo KIE, voz ElevenLabs); clássico = GPT Playwright + Flow + KikiVoice.** Regra, pergunta na 1ª instalação e custo do ElevenLabs: `criativo/references/SETUP-GERACAO.md` · vídeo com expert falando: `criativo/references/PROCESSO-KIE-VIDEO-FALADO.md`. **Trechos abaixo sobre Flow/KikiVoice/voz salva no Kiki valem só no setup clássico.**

**Vale pra TODO vídeo, de qualquer tipo** — inclusive o cru/orgânico ("feio" de celular): legenda, áudio,
fecho com card CTA e QA sempre entram; o que muda por formato é só o layout e o texto do topo.

**Todo formato com edição puxa daqui. Nenhum formato reescreve regra de edição** — formato só escolhe quais
blocos usa (tabela da `ctv-formatos`). Detalhe completo, com exemplos e porquês: `references/EDICAO-PADRAO.md`.

**🔒 Entregável sempre em movimento (regra de 04/12/2026):** nenhum slide parado do material em vídeo (exceto criativo puramente motion/ilustração). Entregável = gravação de tela, clipe do material ou destaque que seleciona os pontos enquanto a fala os cita; capa/página parada >~2 s reprova, inclusive no fecho. Personagem: máx. 2 cenas no começo, o resto são takes do material. Detalhe: `criativo/SKILL.md` § regras 🔒 «ENTREGÁVEL SEMPRE EM MOVIMENTO».

**🔒 Pouca RAM (regra de 07/12/2026):** Remotion sempre `--concurrency=1` (o `render-remotion.sh` já usa), nunca 2 renders ao mesmo tempo; vários criativos = loop um por vez via `criativo/scripts/rodar-baixa-memoria.sh` (teto 10 GB (freia em 8 GB), regra em `criativo` § 3).

## Blocos
1. **Ordem de montagem (nunca pula):** roteiro completo → voz (**KikiVoice** clonando a voz do Flow, regra e catálogo em `references/VOZ-CLONAGEM.md`; Hub inutilizável, local só de noite, NaturalReader reprovado; conferir gênero da voz) e/ou
   clipe de personagem → alinhar a voz (tempo de cada frase) → escolher a cena de cada frase → montar no
   Remotion → trilha + card CTA → QA.
   Os takes de material do Flow são dimensionados DEPOIS da voz medida (tempo da frase que cobrem + 1,5 s de respiro, 4-15 s: `criativo` § « Duração de cada clipe do Flow »). Abertura falada: entra a partir de ~0,15 s antes da 1ª palavra e sai no silêncio após a última (≤ 0,5 s de respiro).
   **Cauda da abertura (regra de 21/11/2026):** depois que a moça termina a fala o Flow continua rodando — ela fica sorrindo parada,
   sem falar, 1-3 s (áudio quase mudo: média −45 a −50 dB). Esse trecho NÃO entra no vídeo. O « 1,5 s de respiro » é folga
   de GERAÇÃO do clipe (pra não cortar a palavra), nunca o tempo que sobra na tela. **Conferência obrigatória antes de renderizar:**
   `ffmpeg -i abertura.mp4 -af silencedetect=noise=-35dB:d=0.25 -f null -` → o último `silence_start` é o fim da fala;
   fim usado = (`start` + `dur`) do corte da abertura; **fim usado − fim da fala ≤ 0,5 s**. Medido no lote de 21/11: dois dos
   quatro vídeos com abertura passaram disso (+1,4 s e +2,2 s de sorriso parado) → recortar e remontar. Música ou voz
   alheia no fim do clipe (alucinação do Flow, tipo « suscríbete »): se aparecer, cortar no mesmo ponto; se persistir dentro da
   fala, regerar o take.
2. **Sem b-roll de banco (regra de 15/11/2026):** o corpo usa SÓ cenas do produto — gravação de tela do entregável por
   dentro e takes do Flow com o material (impresso, tablet, TV, mesa). Nada de embaralhar cartas, mãos genéricas, spread
   ou leitura de banco. Take com texto queimado de outra peça (ex.: cartela de gancho) não entra.
   **Proporção do corpo (21/11/2026):** quase todo o corpo é take do Flow com o material; gravação de tela do
   celular entra em todo vídeo, mas como minoria (1, no máximo 2 cortes, onde a fala cita celular/área de membros).
   Corpo meio a meio ou dominado por tela = reprovado. Antes de render, contar os segmentos e conferir 1 quadro de
   cada fonte: nas pastas `remotion/public`, `real-N.mp4` e `tela-N.mp4` costumam ser GRAVAÇÕES DE TELA, não páginas.
   **Reaproveitar takes (21/11/2026):** takes do Flow de material que já existem na oferta (`MATERIAL-ENTREGAVEL/FLOW-TAKES-*`,
   `FLOW-TAKES-*`, `remotion/public` de peças anteriores) são reaproveitados; gerar take novo só para cena muito
   específica que não exista. Pedido de «não gerar» = usar os que já existem, nunca trocar por gravação de tela ou banco.
   **Corte:** 1 clipe por frase da voz, a cena ilustra a frase · cortes de tela/take 1,5–3 s · usar TODAS as
   gravações/fontes, cada vídeo um pouco de cada · gancho ≤ 2 frases e o material na tela até a 3ª frase ·
   a fala não promete o que a cena não mostra · gravação de tela limpa (sem barra, URL, selo "em breve").
3. **Layouts:** tela cheia · tela dividida 70/30 (entregável em cima, take do material embaixo) · **tela dividida/meio a meio: a emenda entre os dois vídeos é um DESFOCADO suave, nunca sombreado** (regra de 13/12/2026; receita em `criativo/references/FORMATOS-ABERTURA-REMIX-E-MOTION.md` § Formato F) · mesa real (1-2 aparelhos +
   3-4 folhas, página diferente em cada) · transição animada ~0,3 s na troca de layout, nunca corte seco de tamanho.
4. **Velocidade:** 1.0, ritmo natural da voz. Ajuste de ritmo é na fala gerada, nunca na timeline.
4b. **Render (qualidade):** sempre `scripts/render-remotion.sh` (PNG nos quadros, yuv420p/bt709, CRF 14, limitador só no áudio; final escala 1, prévia 0,667). O padrão do Remotion perde ~2,7 dB: ver `references/RENDER-QUALIDADE.md`.
5. **Legenda:** sempre, igual em todo formato — karaokê v2 (Remotion, Montserrat 900).
6. **Texto no topo:** UGC = pequeno, estilo legenda de Story · expert/demonstrativo/caixinha = headline da promessa.
7. **Áudio:** uma fonte de voz só · trilha instrumental contínua −18 a −22 dB · fade 30–50 ms em toda junção.
8. **Fecho padrão (todo vídeo):** fala do CTA = só o comando curto ("Clica aqui embaixo e descobre") → o vídeo
   termina natural → **card ~5 s em silêncio**: fundo preto, mockup do plano Completo parado, seta pra baixo,
   CTA escrito.
9. **Formato:** 9:16 · margem de segurança: nada essencial no topo ~14%, na base ~20% nem colado nas laterais.
10. **QA (bloqueante):** assistir o vídeo inteiro (não frames soltos): voz sem eco, legenda casando, nenhuma cena
    repetida, nada cortado na margem, card no fim, acento certo.

## Bloco G — voz dos clipes falados (regra de 16/11/2026)
**Voz da personagem = SEMPRE a clonada (regra de 17/11/2026, aprovou o fluxo: «a partir de agora esta personagem sempre vai ter esta voz»).** O Flow gera uma voz diferente em cada clipe falado; por isso TODO clipe falado do Flow passa pela troca para a voz clonada da personagem (1 voz por gênero, por produto/idioma), e o corpo narrado usa essa mesma voz. Fluxo: 1) Tirar o áudio do clipe INTEIRO do Flow (`ffmpeg -i clipe.mp4 -vn -ac 1 -ar 44100 origem.wav`); 2) KikiVoice «Modificador de Voz»: `KIKI_CDP_PORT=9314 node ~/.claude/skills/ctv-edicao/scripts/kiki-trocar-voz.cjs origem.wav <trecho-do-nome-da-amostra-clonada> convertido.mp3` (a amostra do clone tem de estar «Em Uso»; vale 24 h; captcha é da pessoa); 3) devolver o áudio novo ao clipe inteiro (`ffmpeg -i clipe.mp4 -i convertido.mp3 -map 0:v -map 1:a -c:v copy -c:a aac -t <duração do clipe> clipe-vozclone.mp4`); o convertido sai do MESMO tamanho e ritmo do original, **sem encaixar, esticar nem cortar nada**; 4) só depois a montagem usa `clipe-vozclone.mp4` e recorta (campo `ate`). Conferir transcrição (Groq) e boca; arquivo novo, o clipe original do Flow fica guardado. Substitui a regra de 16/11 (manter a voz original do Flow), que vinha de testes com TTS+atempo e conversão com encaixe; o fluxo novo (converter o clipe inteiro, devolver e só então recortar) foi aprovado.

## Bloco F — frame rate (regra fixa, 07/11/2026 — vídeo "travadinha" no CT18; confirma `EDICAO-PADRAO.md` §8)
- **Montar a 24 fps, o fps nativo do Flow/Veo.** O clipe do Flow entra **como veio**: sem `fps=30`, sem `minterpolate`,
  sem reencodar, sem mexer em quadro. Composição do Remotion `fps={24}`; o clipe toca 1 quadro por quadro.
- **Proibido** converter take de 24 fps para 30 (duplica quadro, trava) **e proibido interpolar** (suja o movimento).
- Gravação de celular/tela (VFR/30) e b-roll de banco entram na composição de 24 fps; o Remotion amostra, é o lado que perde menos.
- `startFrom` e durações do Remotion são em quadros da composição (24/s). Voz/legenda em segundos.
- **Gate do QA (bloco 10):** assistir a parte do clipe do Flow; medir quadro a quadro contra o arquivo original
  (cada quadro do render = quadro i do clipe, sem repetir nem voltar). Usar `OffthreadVideo` no Remotion (exato por quadro).

## Bloco E — só formato 13 (Explicador de mecanismo), 🧪 PILOTO desde 01/11/2026
Vem do estudo `CONHECIMENTO/ESTUDOS/2026-11-01-edicao-drive.md`. **Não vale pros outros formatos** até a pessoa aprovar
o piloto. Blocos 1-10 continuam valendo inteiros (legenda, áudio, produto cedo, card final).
- **E1 · Mapa de cenas antes de montar:** `cenas.json` com `de`, `ate`, `tipo`, `asset`, `frase`, `palavra_chave`,
  `layout`, `fonte`. O Remotion lê o mapa; trocar cena = editar o mapa, não o JSX.
- **E2 · Tipo de cena pela frase:** concreto/ação → cena real (gravação do entregável ou b-roll) · mecanismo
  invisível/causa → animação · vínculo/autoridade → pessoa.
- **E3 · Animações reaproveitáveis:** pulso, fluxo, antes/depois, barra, lista/check, seta — componentes com tema
  (cores do `DESIGN-SYSTEM.md` da oferta); fazer só as que a peça usa.
- **E4 · Enquadres da pessoa:** 2-3 crops aprovados do mesmo clipe, alternados nas voltas + push-in leve.
- **E5 · SFX com respiro:** só na entrada de animação/cena real, 4-5 sons em rodízio, ~1 em 4 cortes sem som,
  nenhum na volta à pessoa, baixo (abaixo da voz); card final continua mudo.
- **E6 · Rascunho + folha por cena:** render leve → 1 quadro do meio de cada cena numa folha numerada → corrigir →
  render final → QA do bloco 10 (assistir inteiro).

Regra nova de edição → entra aqui (e no `references/EDICAO-PADRAO.md`), em nenhum outro lugar.

> **Voz (regra de 04/12/2026): ElevenLabs em TESTE no lugar do KikiVoice** (já há TTS ElevenLabs no KIE; clone/troca de voz quando a conta/API dela chegar). Kiki fica como reserva até ela aprovar. `ctv-edicao/references/VOZ-ELEVENLABS.md`.

## Bloco H — cena parada e montador sem abertura (regra de 13/12/2026; bug real no UK)
- **Sintoma:** vídeo abre com a pessoa «muda», parada vários segundos (até ~13 s) antes das cenas do material, em vez de ~1 s. Causa: montador sem abertura falada (`bounds[0]` = 0 contado como fim de cena) deu duração 0 à 1ª cena; no ffmpeg `trim=duration=0` = SEM LIMITE, e a cena durou clipe inteiro + `tpad`. Afetou todos os criativos só-de-voz da leva.
- **Regra de montagem:** a lista de limites de cena tem **1 entrada por cena** (sem abertura: descartar o `O` inicial). Toda cena com **duração > 0,15 s** (assert no montador); nunca passar `trim=duration=0`.
- **QA obrigatório (todo vídeo, não só o 1º):** folha de contato com 1 quadro a cada 2 s (`fps=1/2,tile`) e conferir **(a)** a 1ª cena (pessoa/gancho) dura só até o fim da 1ª frase; **(b)** nenhum plano estático/idêntico por mais de ~4 s enquanto a voz fala; **(c)** a ordem e a duração das cenas batem com a oferta de origem quando for espelho (comparar `spec.json` das cenas: mesmas peças, mesmos pontos de corte).
- **Espelho de oferta:** copiar a lista de cenas do `spec.json` da origem (peça, `ss`, `ate`), ajustando só o índice de linha quando as frases do idioma novo forem agrupadas diferente (usar fração dentro da linha, não inventar cena nova). Não resumir várias cenas da origem em uma.
