---
name: muse-video
description: Gerador de vídeo do dia a dia do LOW-TICKET (entrou no workflow em 08/12/2026): clipe imagem→vídeo no Muse (muse.ai) pelo navegador, com fala sintetizada e medição do gasto no limite semanal gratuito. Use quando a pessoa pedir "gera no Muse", "usa o Muse", "testa no muse.ai" e SEMPRE que for gerar clipe falado ou cena animada de criativo, no lugar do Flow/KIE (exceto take do entregável com texto miúdo).
---

# muse-video — clipe imagem→vídeo no Muse (teste de 08/12/2026)

> **PADRÃO (Lua, 10/12/2026): imagem = KIE, vídeo = Muse, em todo criativo.** Está no workflow desde 08/12/2026: hoje o gerador de clipe é o Muse. Quem for gerar clipe falado/animado de criativo usa esta skill; Flow e KIE ficam de reserva. Quem pedir «usa o Muse» cai aqui.

## 🔒 REGRA DE DURAÇÃO DO MUSE — SEM FOLGA (Lua, 08/12/2026)
**O Muse NÃO precisa de respiro no fim, ao contrário do Flow.** Com folga sobrando no clipe, ele **repete as últimas palavras** (aconteceu no R3: fala de 6 palavras num clipe de 6 s repetiu o final). Portanto:
- Duração pedida = **tempo da fala + ~0,3 s**, nunca `tela + 1,5 s de respiro` (a regra do Flow NÃO vale aqui). R3: «Je vous présente mon <Oferta Exemplo> 2027» (6 palavras) cabe em ~3–3,5 s.
- No prompt: a frase falada **uma vez só**, termina junto com o clipe: «ela diz a frase UMA vez, termina a última palavra no último segundo e fica em silêncio, boca fechada». Nada de «continua sorrindo por mais X s».
- Fala maior = mais palavras no mesmo clipe, não clipe mais longo. Fórmula de partida: `segundos ≈ 0,5 + palavras ÷ 2,5`, arredondado para cima em 0,5.
- Conferir ao ouvir: nenhuma palavra repetida no fim; se repetiu, encurtar 1 s e regenerar (custa ~2 % do limite).


Fonte única da mecânica do Muse para o sistema LOW-TICKET. Dados de conta/e-mail NÃO moram aqui (só no projeto).

## O que é (medido)
- muse.ai = app de **agente pessoal** em chat (abas Feed, Ideias, Metas, Biblioteca). O vídeo sai pedindo ao agente na conversa; o modelo é só **«Muse Video»** (sem lista de modelos).
- Perfil de navegador: `muse` (porta <PORTA>). Sessão: `agent-browser --session muse ...`.
- Entrega medida: imagem 941×1672 → clipe **656×1152, 24 fps, h264 + aac (com voz)**, ~6 s pedidos saíram **6,0 s** (o agente diz que o clipe «tem cerca de 10 s», mas respeitou 6 s no prompt). **720p não é escolhível** (656p).
- **Custo: 2 a 3 % do limite semanal gratuito por clipe curto** (6 s = 2 %; 4 s = 3 % no R3 v2; ~30–49 clipes/semana; reseta no dia/hora que o agente informa). Não mostra créditos, só %.
- Voz = **sintetizada pelo modelo**; sem clone, sem garantia de sincronia labial nem da frase exata. Para clone da expert, trocar a voz depois (`ctv-edicao`) como no clipe do Flow.
- O agente não ouve o áudio: conferir a fala/boca com o ouvido ou com transcritor (nesta máquina não há whisper instalado).

## Passo a passo
1. `agent-browser --session muse tab` → conferir que está em `muse.ai` (aba Conversa).
2. **Anexar = COLAR a imagem, nunca abrir seletor** (regra de 08/12/2026): `scripts/colar-imagem.js` com a imagem como JPG ≤ 1 MB (`magick ref.png -resize 720x -quality 88 ref.jpg`; `base64 -w0`). A imagem sobe sozinha e aparece na conversa. `agent-browser upload` num `input[type=file]` NÃO funcionou aqui (responde ✓ e a imagem não chega).
3. Mandar o pedido num texto só (`keyboard inserttext` + `key Enter`): formato, duração, fala exata entre aspas, câmera parada, «sem música e sem legendas». Frase falada com números por extenso. Prompt afirmativo (o que ela faz), nunca só proibição.
4. Esperar ~30–60 s. Conferir a conversa (`screenshot`), a tarefa «Gerar vídeo…» na lateral e perguntar «quanto do limite gratuito esse vídeo gastou?».
5. **Baixar:** `eval` com `fetch(video.currentSrc)` → `FileReader` → base64 → gravar no projeto (o clipe gerado é o `<video>` de maior `videoWidth`). Ver o comando em `references/` do teste: `criativos/_producao/leva-2026-12-08-ctv56-remix/teste-muse/`.
6. Conferir: `ffprobe` (656×1152, 24 fps, duração), 3 quadros (início/meio/fim) × imagem inicial, `volumedetect`. Registrar custo (% do limite) no `STATUS.md` da oferta.

## Limites vistos no teste (R3, expert FR com lapela)
- Rosto, cabelo, roupa e cenário mantidos; porém o **enquadramento fecha (zoom) e o último quadro baixa a mão com o microfone para fora do quadro**. Câmera «parada» pedida no prompt não foi 100 % obedecida.
- Não serve para take do entregável com texto miúdo (regra da casa: Flow 720p). Serve para clipe falado curto de teste.

## Regras da casa que continuam valendo
Imagens aprovadas pela pessoa antes de animar (`APROVADO-PESSOA.txt`); nada gerado sem a pessoa mandar; termos neutralizados da oferta na fala; registrar a peça em `ATIVOS.md` § 4.

## Lições do refazimento R3/R4/R5 (08/12/2026)
- **Duração sai arredondada para segundo inteiro** (pedi 3,5 → 4 s; 4 → 4 s; 4,5 → 5 s). Peça já em segundos inteiros: `ceil(0,5 + palavras ÷ 2,5)`.
- **Quadrado funciona:** pedir «vídeo quadrado 1:1» devolveu 960×960 (metade de baixo do meio a meio). Vertical = 656×1152.
- **Imagem nova na mesma conversa pode ser ignorada:** no R5 o Muse reaproveitou a imagem do R3 (a mulher com o microfone, sem caderno). Dizer no prompt «esta é uma imagem NOVA, diferente das anteriores: <descrição do que aparece>» e conferir os quadros do clipe × imagem antes de aceitar.
- **Helper pronto (agora na skill): `scripts/gerar.sh <jpg> <prompt.txt> <saida.mp4>`** (cola, envia, espera o `<video>` novo até 10 min, recusa clipe repetido, imprime resolução e o % do limite). A versão antiga estava em `criativos/_producao/leva-2026-12-08-ctv56-remix/muse/` da <Oferta Exemplo>; base64 por `python3`, nunca `sed` (a lista de argumentos estoura).
- Clipes de 4–5 s saem com voz sintética em ~-19 dB; mão com microfone fica no lugar até o fim quando o prompt manda («no mesmo lugar até o fim»).
- **Cortar o clipe na última palavra (Lua, 08/12/2026):** mesmo pedindo duração justa, o clipe pode vir com silêncio no fim (R3/R5) ou com a última palavra repetida (R4, «monde, monde»). Depois de gerar, medir o volume por 0,1 s, achar onde a fala acaba e cortar ali (+0,1 s, fade de 0,08 s no áudio) antes de montar. Conferir a transcrição do vídeo final: nenhuma palavra em dobro.

## Erros típicos do Muse e como cortar (Lua, 08/12/2026) — conferir SEMPRE antes de montar
| Erro | Como aparece | Correção |
|---|---|---|
| **Silêncio no fim** | fala acaba e o clipe segue 0,5–1,5 s parado (R3: fala até 3,05 s em clipe de 4 s; R5: até 3,55 s em clipe de 5 s) | cortar em «fim da última palavra + 0,1 s» |
| **Última palavra/frase repetida** | «tout le monde, monde» (R4: 2º «monde» de 2,7 a 3,3 s) | cortar logo depois da 1ª; conferir a transcrição do vídeo FINAL (nenhuma palavra em dobro) |
| **Duração arredondada para cima** | pedido 3,5 s vira 4 s; 4,5 vira 5 | pedir segundos inteiros e cortar depois |
| **Reaproveita a imagem anterior** | clipe do R5 saiu com a imagem do R3 | prompt «imagem NOVA» + descrição; comparar 1º quadro com a imagem enviada |
| **Voz sintética, sem clone** | timbre muda a cada clipe | corpo narrado usa clone ElevenLabs temporário tirado do áudio do clipe |

**Como achar o ponto de corte:** medir o volume em janelas de 0,1 s (`ffmpeg … -f s16le` + RMS em python; ruído de sala ≈ 100–300, fala > 1000) e cortar onde o volume cai para o ruído de sala pela 1ª vez depois da última palavra. `silencedetect -38dB` só serve quando o clipe tem silêncio real (R5 não tinha). Corte: `ffmpeg -i clipe.mp4 -t <fim> … -af "afade=t=out:st=<fim-0,08>:d=0,08"` e `abertura.ate` = duração cortada (`producao_muse.py`, campo `fim`). Legenda do clipe cortado: palavras só até o corte.

## Lições da leva do CT 14 (Lua, 10/12/2026) — erros reais e correção
| Erro | O que aconteceu | Correção na skill |
|---|---|---|
| **Perfil parado** | `browsers.sh status` mostrava o `muse` «parada» | Subir antes de tudo: `~/.claude/bin/browsers.sh muse` e conferir `agent-browser --session muse tab` |
| **Download do clipe anterior** | R4 baixou idêntico ao R3: o Muse ainda gerava, o loop de espera acabou (4 min) e o script baixou o último vídeo da tela | `scripts/gerar.sh` agora espera até 10 min, **não baixa se o vídeo novo não aparecer** (exit 3) e **recusa arquivo com md5 igual a outro `.mp4` da pasta** (exit 4). Antes de aceitar um lote: `md5sum *.mp4` (tem que ter um hash por clipe) e conferir resolução (vertical 656×1152, quadrado 960×960) e duração pedida |
| **Rosto trocou no quadrado** | R3 (1:1) saiu com uma mulher mais velha, fisionomia diferente da imagem aprovada, embora o 1º quadro de entrada fosse certo | Comparar o rosto de 3 quadros (início, meio, fim) com a imagem inicial, não só o cenário. Quadrado/meio a meio é onde mais deriva: prompt reforça «mesmo rosto, mesmo cabelo cacheado ruivo e a corrente dourada da imagem, sem mudar a idade nem os traços», e regerar se a pessoa não for a mesma |
| **Fila de vários clipes** | rodar 4 clipes seguidos esconde falha de um deles | Rodar em fila (`rodar.sh`), mas ao fim conferir cada clipe: md5 único, resolução, duração, janela de fala (RMS por 0,1 s) e uma grade com 3 quadros por clipe aberta para a pessoa |
| **Custo** | o % do limite não aparecia no script | `gerar.sh` agora imprime a última frase «limite agora está em N % usado» da conversa; registrar o % no `STATUS.md` da oferta (R3 quadrado de 7 s = 3 %) |

**Ritmo de fala medido (10/12/2026, francês, voz sintética):** vertical ≈ 2,7 palavras/s (R1 15 palavras em 5,5 s; R2 11 palavras em 4,0 s; R4 13 palavras em 5,5 s); quadrado ≈ 2,1 palavras/s (R3 14 palavras em 6,7 s). Em segundos inteiros, sobrou 0,9 a 1,1 s de silêncio no fim dos verticais: cortar na última palavra + 0,1 s. Para o quadrado, a fórmula de partida fica `ceil(0,5 + palavras ÷ 2,0)`.

**2º lote do dia (10/12/2026, R3 refeito):** (1) quadrado pedido em 8 s saiu em **10 s** e **repetiu a frase** («…voici la nouvelle 26… voici la nouvelle»): depois de gerar, sempre medir a janela de fala e transcrever com timestamps de palavra (ElevenLabs Scribe `timestamps_granularity=word`) e cortar no fim da 1ª ocorrência, não na última palavra do clipe; corte em «fim da palavra + 0,02 s», porque +0,1 s deixou entrar o «vin-» do «vingt-six» repetido. (2) `producao_q.py` (em `<slug-da-oferta>/criativos/_producao/leva-2026-12-10-ct14-conjunto-q/`) aceita `"fim"` manual na peça e `"crop_y"` para o meio a meio (rosto alto no quadrado: `crop_y: 0` mantém o topo da cabeça). (3) rosto do 2º R3 saiu estável depois de acrescentar ao prompt «rosto jovem e sem rugas marcadas… idênticos do primeiro ao último quadro». (4) Pasta com final já montado: o montador grava `CTV-<nn>-<assunto>.mp4`; renomear para `CTV<nn>-fr-v1.mp4`.

## Lição do CT20 do Oferta Exemplo B AR (09/12/2026) — baixou clipe ANTIGO em outro idioma
O `gerar.sh` antigo pegava o último `<video>` com largura > 600 do DOM; a conversa do Muse tinha vídeos de outros projetos (um quadrado 960×960 em francês) e o clipe baixado foi o errado, enquanto o certo (656×1152) estava na conversa. Correção: o script agora guarda a lista de `src` dos vídeos ANTES de enviar e baixa o vídeo cujo `src` não estava nela. **Conferir sempre** antes de aceitar: resolução esperada (vertical 656×1152), duração pedida e **a transcrição (ElevenLabs Scribe `timestamps_granularity=word`) = a fala pedida, no idioma certo**. Se o baixado vier errado, NÃO gerar de novo (custa ~3 %): listar os `<video>` da página (`videoWidth`, duração, `src`) e baixar o certo. Perfil parado: `~/.claude/bin/browsers.sh muse` antes. Fala de 10 palavras num vertical de 5 s: 0,9 → 3,94 s, cortar em fim da palavra + 0,1 s. Voz do clipe sintética: clone temporário (amostra de ~3 s do próprio clipe) pelo `voz-elevenlabs.py clonar` serve para o resto da narração; apagar o clone depois (`DELETE /v1/voices/<id>`).

