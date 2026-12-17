---
name: muse-video
description: Gerador de vídeo do dia a dia do LOW-TICKET (entrou no workflow em 08/12/2026): clipe imagem→vídeo no Muse (muse.ai) pelo navegador, com fala sintetizada e medição do gasto no limite semanal gratuito. Use quando a pessoa pedir "gera no Muse", "usa o Muse", "testa no muse.ai" e SEMPRE que for gerar clipe falado ou cena animada de criativo, no lugar do Flow/KIE (exceto take do entregável com texto miúdo).
---

<!-- gate-anti-vazamento -->
> **🔒 GATE ANTI-VAZAMENTO (obrigatório, vale antes de qualquer passo desta skill).** Esta skill é **modelo** reutilizável e compartilhável: nada de oferta real entra nela nem sai dela para um pacote público. Isso inclui **imagem** (capa, mockup, story, print de página ou de checkout, foto de produto, depoimento, rosto de pessoa real, print de anúncio ou de vídeo de terceiros), **nome** (oferta, produto, marca, expert, mentor, concorrente, cliente), **preço, copy, domínio, conta e ID**. Em exemplo, use `Oferta Exemplo`, `nicho`, `Mentor`.
> **Onde esta skill pedir uma imagem de REFERÊNCIA:** use só (1) a que a **pessoa anexar nesta sessão** (fica na pasta da oferta dela, nunca em `skills/`), (2) uma **imagem gerada nova**, sem marca, sem nome e sem rosto real, ou (3) a **descrição escrita** em `low-ticket/references/REFERENCIAS-VISUAIS.md`: descreva à pessoa o que ela precisa trazer e **pergunte**, em vez de inventar ou de buscar em outra oferta. Se um passo citar um arquivo de imagem que não existe aqui, ele pertence a uma oferta real e foi retirado de propósito.
> Regra completa e checklist de saída: `low-ticket/references/GATE-ANTI-VAZAMENTO.md`.

# muse-video — clipe imagem→vídeo no Muse (teste de 08/12/2026)

> **PADRÃO (Lua, 10/12/2026): imagem = KIE, vídeo = Muse, em todo criativo.** Está no workflow desde 08/12/2026: hoje o gerador de clipe é o Muse. Quem for gerar clipe falado/animado de criativo usa esta skill; Flow e KIE ficam de reserva. Quem pedir «usa o Muse» cai aqui.

## 🔒 FLUXO SIMPLES (Lua, 13/12/2026) — é só isto, nesta ordem, um clipe por vez
**Cola a imagem + cola o prompt JUNTOS → envia → o vídeo sai → baixa → próximo.** Comando: `scripts/gerar.sh <jpg> <prompt.txt> <saida.mp4>`; vários: `scripts/rodar-fila.sh <pasta-do-lote> <id1> <id2> ...` (pasta com `jpg/<id>.jpg`, `prompts/<id>.txt`; saída `clipes/<id>-muse.mp4`; **para no 1º erro**, não gasta clipe em cima de falha). O script já faz sozinho:
1. fecha o visualizador de clipe (Esc e botão «Descartar») e espera o chat ficar livre (sem «Animando»);
2. limpa anexos e texto do rascunho (o rascunho sobrevive ao reload);
3. cola a imagem e o prompt; **trava: tem de haver EXATAMENTE 1 anexo antes do Enter** (senão sai com erro 6, nada enviado);
4. envia, rola o chat até o fim e abre o pôster novo (o clipe fica no fim da lista virtualizada);
5. baixa, recusa arquivo repetido e **compara o 1º quadro com a imagem enviada** (RMSE < 0,20; clipe de outra pessoa/cena é apagado).
Depois de cada lote: transcrever (Scribe) e olhar 3 quadros por clipe. Medido em 13/12/2026: ct17/21/29/30/33 saíram com RMSE 0,012–0,019, 720×1280, ~1 min por clipe.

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

## Situação em 12/12/2026 (teste PT): o Muse voltou a gerar vídeo
- Em 9/12 à noite o agente do Muse recusou vídeo («não disponível para a sua conta no seu país ou região»). **Em 12/12/2026 gerou de novo** o clipe c1-2 do PT (lapela, 4 s, 656×1152, h264+aac, fala PT-PT correta em 0,26–3,02 s, boca fechada depois). Se voltar a recusar, é bloqueio da conta: trocar para o KIE Omni Flash.
- **O clipe sai em ~30 s (regra de 12/12/2026).** `gerar.sh` olha a cada 2 s, imprime «vídeo apareceu em N s» e desiste só em 4 min (antes: a cada 6 s, teto 10 min). Passou de 4 min sem vídeo = não é espera, é falha (recusa do agente, pôster não detectado ou conta bloqueada): abrir `screenshot` da sessão e ler a resposta do Muse antes de repetir.
- **Aprendido em 12/12/2026 (fila de 12 clipes do PT), vale para todo agente:**
  1. **Detectar o clipe novo pelo ENDEREÇO do pôster (blob), nunca por contagem de pôsteres.** A lista do chat é virtualizada (aparecem 24, depois 11 pôsteres) e a contagem engana; o `gerar.sh` guarda os endereços ANTES do envio e clica no pôster cujo endereço é novo.
  2. **Antes de uma fila, limpar o campo de mensagem.** Fila interrompida (kill, TaskStop) deixa imagens coladas e texto no rascunho; as próximas mensagens saem com várias imagens. Recarregar a página do Muse (`location.reload()`) descarta o rascunho. Conferir 0 «Remover anexo» no `snapshot -i`.
  3. **Nunca matar a fila com `pkill -f` do nome do script:** casa com o próprio shell e derruba o comando. Parar pela ferramenta de tarefas.
  4. **Falha de detecção não é falha de geração:** o clipe pode existir no Muse. Antes de regenerar (gasta ~2 % do limite), olhar o `screenshot`; um clipe já gerado se baixa clicando no pôster.
  5. **O tamanho do clipe varia** (656×1152 e 704×1216 vistos no mesmo dia): usar `LARG=656` como piso, nunca igualdade.
  6. Os 2 `<video>` 480×480 de 4,96 s da página são o mascote; nunca baixar.
- **O clipe agora chega como PÔSTER (imagem) e só vira `<video>` (656×1152) ao clicar nele.** Os dois `<video>` 480×480 de 4,96 s que existem na página são o mascote do Muse, não o clipe. `gerar.sh` clica no pôster sozinho (só quando há 2 pôsteres verticais novos: a imagem colada e o clipe); use `LARG=656`.

## Limites vistos no teste (R3, expert FR com lapela)
- Rosto, cabelo, roupa e cenário mantidos; porém o **enquadramento fecha (zoom) e o último quadro baixa a mão com o microfone para fora do quadro**. Câmera «parada» pedida no prompt não foi 100 % obedecida.
- Não serve para take do entregável com texto miúdo (regra da casa: Flow 720p). Serve para clipe falado curto de teste.
  - **Confirmado em 12/12/2026 (UK, take 2 agenda+prancheta, 6 s):** o Muse fechou o enquadramento (zoom/recorte, a prancheta de baixo sai do quadro) e re-desenhou textos miúdos da coluna lateral; o KIE Omni Flash manteve o enquadramento e o texto. Take de material (câmera parada + texto) = KIE ou Flow, não Muse. Ao abrir o chat o `gerar.sh` pode clicar na imagem colada e abrir o visualizador («Descreva as alterações»): fechar com Esc e baixar o clipe pelo player.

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

**Download automático falha com «sem video» (09/12/2026, CT23/CT24):** a lista de `<video>` da conversa é lazy e se reordena; o `gerar.sh` pode dizer «sem video» MESMO com a geração em andamento. **Não reenviar o prompt** (cada envio custa ~2 %): esperar o Muse terminar (tarefa «Animando imagem nova» na lateral), listar os `<video>` (`videoWidth/Height`, duração, `src`), baixar o vertical novo por `eval` e **identificar pela transcrição** (Scribe) qual é o seu; a conversa tem clipes de outros projetos. **Não mexer na janela do Muse enquanto o script roda:** tirar a imagem do anexo antes do Enter manda o pedido sem imagem (clipe quadrado errado, limite gasto).


## Lição da fila das 5 aberturas UK (13/12/2026) — Muse gerou clipes SEM a imagem certa e o download pegou clipe de outro projeto
Fila de 5 clipes (ct17, ct21, ct29, ct30, ct33) pelo `gerar.sh`: 2 deram «sem vídeo novo» e 3 «baixaram» com sucesso, mas os 3 arquivos eram clipes ANTIGOS de outros projetos (mulher com lapela em PT; «vídeo apareceu em 4 s» era o aviso). No chat o Muse tinha gerado os 5 clipes e escreveu: «a imagem anexada a esta mensagem ainda era a da cozinha… se você enviar a imagem nova eu gero de novo»; ct30 e ct33 saíram com OUTRAS mulheres (rosto inventado). Custo perdido: ~5 clipes do limite semanal.
Causas e regras novas:
1. **O rascunho do Muse sobrevive ao `location.reload()`**: a caixa de mensagem tinha 4 imagens de fila anterior e as novas se empilharam; cada pedido foi com a imagem errada (a do pedido anterior) ou sem imagem. Antes da fila: abrir o chat, `snapshot -i`, remover TODOS os anexos (botões «Remover anexo»/X) e só começar com 0.
2. **Verificar o anexo antes do Enter**: depois de colar, `snapshot -i -c` tem de mostrar EXATAMENTE 1 anexo, e o screenshot tem de mostrar a miniatura da imagem certa. Sem isso não envia.
3. **Depois de enviar, ler a resposta do Muse**: se ele diz que a imagem era outra, ou que «não recebeu», o clipe está perdido; não baixar.
4. **«vídeo apareceu em N s» com N pequeno (≤ 10 s) é suspeito** (clipe leva ~30 s): é um vídeo que já estava na conversa. Conferir sempre o 1º quadro × imagem aprovada ANTES de aceitar; rosto diferente = descartar e apagar o arquivo.
5. **Um clipe por vez, com conferência visual a cada um**, enquanto o `gerar.sh` não verificar sozinho o anexo e o 1º quadro. Não rodar fila de 5 «às cegas».

## Lições da leva 17/12 FR (Lua, 15/12/2026) — vale para todo agente
- **Limite semanal acaba no meio da fila:** a mensagem «Limite de uso atingido… redefinido às HH:MM» aparece no chat e o `gerar.sh` sai com «sem vídeo novo» (rc 3). O último clipe pode ter sido gerado antes do limite: **baixar clicando no pôster do chat** (img blob) e pegar o `<video>` de maior largura, em vez de regenerar. Muse sem cota = a Lua pode liberar o **KIE Omni Flash** (`criativos/_producao/leva-2026-12-17-bid-3-conjuntos/omni-clipe-1217.py`, 9 cr/s, 720p, 1º quadro × imagem com RMSE ~0,02; quadrado vira 16:9 com a quadrada no centro).
- **Clipe MUDO de «segurando»: o Muse fecha os olhos por metade do clipe** se o prompt diz «eyes blink slowly». Escrever: `her eyes stay open and look straight into the camera with a quick natural blink every few seconds`.
- **Meio a meio com clipe quadrado do Muse (960×960, topo do cabelo a ~1 %):** recorte `crop=960:853:0:0,scale=1080:960` (não precisa medir o cabelo); clipe quadrado do KIE (16:9 com a quadrada no centro): `crop=720:640:280:0`.
- **Conferir o 1º quadro × imagem de verdade (lado a lado) quando o RMSE passar de ~0,2:** o v5 saiu com RMSE 0,24 e era outra mulher; já o v3 com 0,23 estava certo. Número sozinho não decide.
- Muse pede 7 s e devolve 10 s com frequência: cortar pelo Scribe (1ª palavra − 0,2 s, última + 0,3 s), nunca confiar na duração pedida.
