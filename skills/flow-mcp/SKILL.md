---
name: flow-mcp
description: Gera vídeo/imagem no Google Flow (Omni Flash) pelo gerador do google-flow-mcp ligado a um PERFIL DO SISTEMA por conta (porta CDP própria), com `scripts/flow-gen.mjs`. Use sempre que for animar uma imagem de cena no Flow, gerar clipe de take/abertura, baixar clipe do projeto ou diagnosticar erro do Flow (UI_NOT_FOUND, atividade incomum, sem crédito, 403).
---

<!-- gate-anti-vazamento -->
> **🔒 GATE ANTI-VAZAMENTO (obrigatório, vale antes de qualquer passo desta skill).** Esta skill é **modelo** reutilizável e compartilhável: nada de oferta real entra nela nem sai dela para um pacote público. Isso inclui **imagem** (capa, mockup, story, print de página ou de checkout, foto de produto, depoimento, rosto de pessoa real, print de anúncio ou de vídeo de terceiros), **nome** (oferta, produto, marca, expert, mentor, concorrente, cliente), **preço, copy, domínio, conta e ID**. Em exemplo, use `Oferta Exemplo`, `nicho`, `Mentor`.
> **Onde esta skill pedir uma imagem de REFERÊNCIA:** use só (1) a que a **pessoa anexar nesta sessão** (fica na pasta da oferta dela, nunca em `skills/`), (2) uma **imagem gerada nova**, sem marca, sem nome e sem rosto real, ou (3) a **descrição escrita** em `low-ticket/references/REFERENCIAS-VISUAIS.md`: descreva à pessoa o que ela precisa trazer e **pergunte**, em vez de inventar ou de buscar em outra oferta. Se um passo citar um arquivo de imagem que não existe aqui, ele pertence a uma oferta real e foi retirado de propósito.
> Regra completa e checklist de saída: `low-ticket/references/GATE-ANTI-VAZAMENTO.md`.

# Google Flow — caminho único (reescrita 13/11/2026)

**Só existe UM jeito: o gerador `scripts/flow-gen.mjs` (código do `google-flow-mcp`) dirigindo o perfil de navegador do sistema da conta.**
O Chrome próprio do MCP (porta <PORTA>, `~/.google-flow-chrome`) e os scripts manuais `.cjs` por CDP 9333 foram **removidos** em 13/11/2026 (não funcionam mais;
backup em `~/.agent-profiles/_removidos-flow-mcp-chrome-2026-11-13/`). Não recriar, não usar as ferramentas `mcp__google-flow__*` nem `flow.sh`/gflow
(`flow-video-playwright` só como reserva, e dizer à pessoa). Texto antigo completo: `references/ARQUIVO-2026-11-13-caminho-antigo-9333.md` (só consulta de fatos).

Dado de conta/projeto NÃO mora aqui: perfil, porta, e-mail e URL do projeto de cada oferta ficam em `_memoria/contas-e-codigos.md` do LOW-TICKET
e no `CLAUDE.md`/`ATIVOS.md` da oferta. Abaixo, placeholders `<PERFIL>`, `<PORTA>`, `<N>`, `<ID>`.

## Várias contas do Google no Flow — troque sozinho (regra de 16/11/2026)
A pessoa tem **várias contas do Google com Flow**. Sem crédito (círculo laranja «i», banner «créditos acabando» seguido de falha, ou saldo insuficiente pro clipe): **NÃO pare e NÃO peça nada** — procure outra conta com saldo (perfis `flow-*` em `browsers.sh status`, seletor de conta do Flow, projetos já abertos), crie um projeto novo nela (**Novo projeto**, conferindo o e-mail), registre perfil/porta/`authuser`/URL do projeto em `_memoria/contas-e-codigos.md` e siga a geração. Só avise a pessoa se **nenhuma** conta tiver saldo. Login/senha é dela: se a conta pedir login que não está salvo, aí sim pede. Conta sem `/u/N` na URL = authuser 0 (não definir `FLOW_MCP_AUTHUSER`).

## Voz dos clipes falados (regra de 17/11/2026) — o Flow muda a voz a cada clipe; a personagem tem UMA voz
O Flow gera uma voz diferente em cada clipe falado; por isso TODO clipe falado do Flow passa pela troca para a voz clonada da personagem (1 voz por gênero, por produto/idioma), e o corpo narrado usa essa mesma voz. Fluxo: 1) Tirar o áudio do clipe INTEIRO do Flow (`ffmpeg -i clipe.mp4 -vn -ac 1 -ar 44100 origem.wav`); 2) KikiVoice «Modificador de Voz»: `KIKI_CDP_PORT=9314 node ~/.claude/skills/ctv-edicao/scripts/kiki-trocar-voz.cjs origem.wav <trecho-do-nome-da-amostra-clonada> convertido.mp3` (a amostra do clone tem de estar «Em Uso»; vale 24 h; captcha é da pessoa); 3) devolver o áudio novo ao clipe inteiro (`ffmpeg -i clipe.mp4 -i convertido.mp3 -map 0:v -map 1:a -c:v copy -c:a aac -t <duração do clipe> clipe-vozclone.mp4`); o convertido sai do MESMO tamanho e ritmo do original, **sem encaixar, esticar nem cortar nada**; 4) só depois a montagem usa `clipe-vozclone.mp4` e recorta (campo `ate`). Conferir transcrição (Groq) e boca; arquivo novo, o clipe original do Flow fica guardado. Substitui a regra de 16/11 (manter a voz original do Flow), que vinha de testes com TTS+atempo e conversão com encaixe; o fluxo novo (converter o clipe inteiro, devolver e só então recortar) foi aprovado.
**Ao gerar clipe falado no Flow: o prompt segue pedindo a fala (a boca precisa dela); depois da geração aprovada, o clipe baixado passa por esse fluxo antes de entrar em qualquer montagem.** Detalhe: `ctv-edicao/references/VOZ-CLONAGEM.md`.

## Antes de TODO envio — checklist de 20 s (erro real 13/11/2026: perfil parado → `UI_NOT_FOUND` em loop)
1. `~/.claude/bin/browsers.sh status | grep flow-` → o `<PERFIL>` da oferta tem de estar `ATIVA`. Parada → `~/.claude/bin/browsers.sh <PERFIL>`.
   Lane da sessão: `~/.claude/bin/lane.sh take <PERFIL> <lane>`.
2. `agent-browser --session <PERFIL> --cdp <PORTA> set viewport 1920 993` e `navigate <FLOW_PROJECT_URL>`; conferir por `eval` o
   `aria-label^="Conta do Google"` (e-mail certo) e que a URL continua no projeto (não `/about`, não `/u/0/404?reason=project`). Deslogado ou conta errada = pedir à pessoa o login.
3. Créditos: botão `Iniciar geração` normal. Círculo laranja com "i" = **sem crédito**: parar e avisar (parece `REFERENCE_NOT_ATTACHED`).
4. Duração decidida ANTES, clipe a clipe: tempo que ele fica na tela + 1,5 s de respiro de corte, de 4 a 15 s (`criativo` § « Duração de cada clipe do Flow »), gravada em `dur-<id>.txt`.
5. Só então enviar. **2 `UI_NOT_FOUND` seguidos = parar** e refazer o checklist; nunca deixar o script insistir sozinho (cada tentativa recarrega e pode duplicar upload).

## 🔒 CONFERÊNCIA DO COMPOSER ANTES DE TODO `send` — passo obrigatório (regra de 18/11/2026: «tem que checar tudo antes do envio, mesmo que o Flow atualize»)
Rode SEMPRE a prévia (sem `send`), abra o print e só envie se TODOS estes itens estiverem certos na tela do composer; faltou um = não envia, corrige e refaz a prévia:
1. **Exatamente UMA miniatura de referência, e é a imagem inicial CERTA** (a da cena do vídeo). Duas miniaturas, miniatura de outra cena ou nenhuma = errado: o composer guarda referências de tentativas anteriores. Remover as velhas com o X, deixar só a da cena e conferir de novo no print.
2. **Texto do prompt digitado** na caixa, com a fala exata entre aspas.
3. **Duração e modo** corretos no botão de configurações (conferir resolução, duração, 9:16 e <projeto-isolado> na prévia).
4. **Sem círculo laranja com «i»** (= sem crédito) e sem banner «créditos acabando». Laranja = trocar de conta com saldo ANTES (o envio fica «não aceito» e a tentativa pode duplicar upload).
5. Conta certa (e-mail) e projeto certo na URL.
6. Depois de gerar: o 1º quadro do clipe tem de bater com a imagem inicial (pessoa, roupa, cenário, material); clipe com pessoa/cena diferente = descartar, não montar.
O script avisa `reference-not-attached` ou `ref-not-in-picker` no print: tratar como bloqueio, nunca enviar assim. Erro real 18/11/2026 (<Oferta Exemplo>): composer com 2 miniaturas repetidas e círculo laranja; o envio do CT37 ficou «não aceito» e os primeiros clipes saíram com fala improvisada.

## ⛔ Prompt do Flow = UMA LINHA SÓ, sem quebra de linha (erro real 18/11/2026, <Oferta Exemplo>)
Enter no composer do Flow ENVIA a geração. Prompt com várias linhas sai em pedaços: a 1ª linha vai com a imagem (sem a fala, o Flow inventa «Hola a todos…») e o resto vai sozinho, SEM imagem (pessoa e cena completamente diferentes) — 2 gerações e crédito em dobro, até na «prévia». O `flow-gen.mjs` agora junta tudo em uma linha; prompt novo já nasce em um parágrafo único. Depois de qualquer envio: abrir o grid e conferir que apareceu **UMA** geração só, com a miniatura da imagem.

## Erros reais de 18/11/2026 (<Oferta Exemplo>) e a defesa de cada um — revisão pedida pela pessoa
| Erro que aconteceu | Defesa obrigatória |
|---|---|
| Prompt em várias linhas: cada Enter enviou um pedaço (1ª linha com imagem e sem fala, resto sem imagem). Flow inventou «Hola a todos…» e gerou outra mulher; crédito em dobro, até na «prévia» | Prompt = **UM parágrafo, uma linha** (o `flow-gen.mjs` já junta). Modelo de fala abaixo. Depois de qualquer envio, abrir o grid: tem de existir **UMA** geração, com a miniatura da imagem |
| Fala fora do prompt ou no fim: o Flow improvisa uma fala | A fala exata vai no meio do parágrafo no formato `SPOKEN DIALOGUE, exact words, <dialeto>: "..." She says ONLY this sentence, word for word. No greeting, no "hola", nothing improvised.` + TIMELINE (X = N − 1,5) |
| Composer com 2 miniaturas repetidas / referência velha | Conferir no print (ver CONFERÊNCIA DO COMPOSER): exatamente 1 miniatura e é a da cena. Projeto novo por clipe (botão «Novo projeto» na home da conta) evita lixo de tentativa anterior |
| Círculo laranja «i» / banner «créditos acabando»: envio «não aceito» em loop (`send not accepted yet, retrying`) | Antes de gerar: ler o saldo no menu do avatar (a conta aparece no menu «Conta do Google»), conta = `3 créditos × segundos de cada clipe`; **2 «não aceito» seguidos = parar**, trocar de conta. Saldo lido mudou muito entre duas leituras? Reler antes de confiar |
| Perfil `flow-<EMPRESA>` com várias contas: trocar conta | `flow.google.com/u/<N>/` (N = authuser); seletor de conta: clicar no elemento `[data-identifier="<email>"]` da tela «Escolha uma conta»; projeto novo = `Novo projeto` na home da conta certa; registrar perfil/N/URL em `_memoria/contas-e-codigos.md` |
| `pkill -f flow-lote` matou o próprio shell (código 144) | Nunca `pkill -f <palavra que está no próprio comando>`. Listar com `ps -eo pid,args \| awk '$2=="node" && /flow-gen/ {print $1}'` e `kill <pid>` |
| Clipes gerados do jeito certo, mas ouvidos só depois | Depois de baixar: `MONTAGEM/qa_clipe.py <clipe> "<fala>"` (fala «igual», folga ≥ 1,0 s) e 3 quadros (início/meio/fim) × imagem inicial |
| Ganchos escritos do zero, sem a regra do remix | Variação de vídeo vencedor só pelo remix (`criativo` § 3 🔒 e `VARIACAO-VIDEO-VENCEDOR.md`) |
| A pessoa prefere gerar na mão quando o fluxo falha | Montar a pasta `PARA-FLOW-MANUAL/<clipe>/` com `imagem-inicial.jpg`, `prompt-UMA-LINHA.txt` e `CONFERIR.txt` (modelo, 9:16, 720p, <projeto-isolado>, duração, conferir miniatura) |

Modelo de prompt de clipe falado (copiar, trocar só os campos; **uma linha**):
**Pessoa segurando material (regra de 29/11/2026):** não existe `<gesto leve>`; usar `She looks at the camera; the material stays completely still in her hands, no swaying, no tilting, no lifting.` e fechar o prompt com `The hands only hold the material, never turn a page, never write.` Erro no clipe se corrige no prompt ou na imagem inicial, nunca colando camada por cima.
`Selfie-style video of the same woman from the start image (same place, same clothes, same <material>). <gesto leve>. SPOKEN DIALOGUE, exact words, Argentine Rioplatense Spanish: "<fala exata>" She says ONLY this sentence, word for word. No greeting, no "hola", no other words before or after, nothing improvised. Natural warm voice, lips perfectly synced. TIMELINE (<N> s): 0-0.7 s silent soft smile · 0.7-<N-1,5> s she says the sentence · <N-1,5>-<N> s silent, mouth closed, soft smile, holding still. Camera fixed. LIGHTING: keep exactly the exposure and colors of the start image from the first to the last frame; no brightening, no exposure or white balance change, no added light, no glow, no bloom; skin, light clothes and the cover keep their texture, no blown-out highlights. NO background music at all: no soundtrack, no melody, no humming, only her natural voice and quiet room tone. NO subtitles, no captions, no words overlaid.`

Pessoa em cena: a luz se resolve já na **imagem inicial** (bloco `LIGHTING:` do GPT em `criativo/references/LUZ-PESSOA-EM-CENA.md`, pessoa 29/11/2026); imagem estourada não se anima.

## PRÉ-VOO obrigatório (regra de 13/11/2026)
Todo envio passa pelo PRÉ-VOO de 6 itens da skill `criativo` (§ PRÉ-VOO): imagem × prompt lado a lado, duração clipe a clipe com respiro (4-15 s), fala exata, proibições, PRÉVIA sem `send` e conferência do print, um por vez. Lote (`flow-lote`, `regen-*.sh`) só roda depois de cada item ter passado por isso. Crédito gasto em geração errada é perda direta.

Em cena com pessoa segurando material, aplique a **Conferência das mãos em cena com material** de `criativo` § 3 na imagem inicial e no clipe inteiro antes de liberar a montagem.

## Rodar (uma geração)
```
cd ~/.local/share/google-flow-mcp
FLOW_MCP_AUTHUSER=<N> FLOW_MCP_CDP_PORT=<PORTA> FLOW_PROJECT_URL=https://flow.google.com/u/<N>/project/<ID> DURATION=<s> \
  node ~/.claude/skills/flow-mcp/scripts/flow-gen.mjs "<prompt.txt>" "<imagem.jpg>" "<pasta-saida>" [send]
```
- Sem `send` = **prévia**: abre, anexa, digita e para na tela pronta (0 crédito, ~80 s). Com `send` = gera (~2,5 min; 6 s = 18 créditos, 8 s = 24, 10 s = 30).
- Caminhos sempre entre aspas (pasta de projeto tem espaço). Imagem: `magick in.png -strip -quality 92 up/in.jpg` (< 1 MB, sem metadados).
- **(Atualizado 12/12/2026: a imagem agora entra COLANDO no composer, ver seção «Anexar a imagem = COLAR»; o fluxo de Elementos/seletor abaixo é o antigo, reserva.)** Referência entra como **Elementos** (não Frames). Modelo: Omni Flash (a conta mostra "Omni 1.2 Flash"; não trocar por Veo sem a pessoa pedir). Conferir resolução e <projeto-isolado> na prévia.
- Saída: `flow_*.mp4` na pasta (h264 720×1280, 24 fps, faixa aac) → renomear `<id>-flow-v<N>.mp4`.
- Lote: `scripts/flow-lote.modelo.sh` (copiar para a pasta da oferta; ids, `dur-<id>.txt`, `prompt-<id>.txt`, `up/<id>.jpg`; 100-120 s entre envios; aborta em atividade incomum/sem crédito).
- Baixar tudo que já existe no projeto (sem crédito): `scripts/flow-dl-all.mjs <pasta-saida>` (mesmas variáveis). **Antes de gerar de novo um clipe que "faltou", conferir o grid: se há tile de vídeo, é só baixar.**

## Regras
1. **Imagem da cena SEMPRE antes do vídeo; mostrar à pessoa antes do clipe** (`criativo`). Um frame por cena, caminho local absoluto.
2. **Ritmo da conta:** um envio por vez, ≥ 2 min entre envios, no máx. 8 em 30 min. Nunca dois geradores ao mesmo tempo na mesma conta.
3. **Nunca reenviar do zero uma geração que caiu**: conferir o grid (o vídeo às vezes existe mesmo com card de falha). Reenvio = crédito em dobro.
4. **"Notamos uma atividade incomum" / reCAPTCHA:** recarregar e tentar no máx. 2×; persistindo, parar, `flow.sh bloqueio` (resfria 45 min) e avisar.
5. **Aviso "Direitos de uso desta imagem" (1º upload de cada conta):** pessoa autorizou sempre clicar **Concordo** para imagens NOSSAS; avisar depois. Imagem de terceiro: nunca aceitar em nome dela.
6. **Prompt:** por segundo, com linha do tempo na MESMA duração do slider; fala exata entre aspas (UGC/selfie: « lips perfectly synced, Argentine Rioplatense Spanish, natural voice », proibir música de fundo (frase explícita `NO background music at all…`), texto e legenda, NÃO escrever "no speech"); mãos/objeto sem fala fecham com « No speech, no music, no new text, no captions »; câmera fixa. Uma mão, uma caneta (`ctv-imagem` § Mãos e PEN RULE). Sem takes de escrever/marcar na página.
7a. **Abas (regra de 13/11/2026):** cada vídeo novo usa UMA aba; as anteriores são fechadas. O `flow-gen.mjs` já fecha as abas de Flow que sobraram ao começar e fecha a própria ao sair (inclusive se o `timeout` matar). Script novo que abre aba (`newPage`) fecha a aba no fim; nunca terminar com `process.exit` sem fechar.
7. **Sem `pkill -f flow-lote`** dentro de comando que contém essa palavra (mata o próprio shell, código 144): usar `TaskStop` ou `pgrep` + `kill`.
8. Depois de gerar: `ffmpeg -af silencedetect=noise=-35dB:d=0.15` (fala termina ≥ 1,0 s antes do fim, alvo 1,5 s de respiro parado para o corte; menos = regerar mais longo, `criativo` § Duração), transcrição (Groq whisper) contra o roteiro, 4 frames `fps=0.5,tile` para gesto/texto do impresso.

## Se a tela é assim, faça assado
| Você vê… | Faça… |
|---|---|
| `flow.google.com/about` ou `/u/0/404?reason=project` | perfil parado ou conta/login errado: checklist acima; login é da pessoa |
| Painel "Sessão sem título"/Agente à direita | fechar (X), clicar **Agente** da caixa de comando para DESLIGAR (cinza = modo direto), janela 1920×993, fechar modal "Começar" |
| Popover com **Frames** (`Início`/`Fim`) | é para primeiro/último quadro; para animar a imagem da cena usar **Elementos** |
| Upload falha / `REFERENCE_NOT_ATTACHED` | reexportar o jpg; se várias seguidas, conferir o botão laranja "i" (sem crédito) |
| `UI_NOT_FOUND` | checklist; se o perfil está ok, o Flow mudou um texto: comparar `details` com `~/Developer/google-flow-mcp/src/flow/labels.ts`, acrescentar o pt-BR, `npm run build` |
| `GENERATION_TIMEOUT` | olhar o grid e baixar (`flow-dl-all.mjs`); não reenviar |
| `POLICY_BLOCKED` | reescrever o prompt |
| Log `download retry later … HTTP 403` e "SEM ARQUIVO" | conta é a 2ª do perfil: faltou `FLOW_MCP_AUTHUSER=<N>` (anexa `?authuser=N`); o vídeo existe no projeto: `flow-dl-all.mjs` |
| Várias contas no mesmo perfil | URL `flow.google.com/u/<N>/project/<ID>`; projeto novo = "Novo projeto" na home da conta certa (conferir o e-mail); URL de projeto de outra conta redireciona para a home |
| Banner "créditos acabando" | conferir saldo antes de lote; sem crédito a recarga é da pessoa |

## 🔒 TRAVAS DO FLOW (erros reais de 29/11/2026 — pessoa: «mesmo vídeo 2x, por quê?»)
1. **`references_attached: 1` do gerador NÃO prova que a imagem é a certa.** O seletor de mídia do Flow abre com o item **mais novo já marcado**; o gerador anexava a referência da peça ANTERIOR (ou as duas) e o clipe do CT38 saiu com a mulher e a cena do CT23. Foi gerado, baixado, transcrito (a fala bateu, porque vem do prompt) e só a pessoa viu o erro, na grade. A conferência «uma miniatura, a imagem certa» é sobre a IMAGEM, não sobre a contagem.
2. **Um PROJETO NOVO por clipe** (clicar `New project`/`Novo projeto` na home da conta; ~10 s; a conta mantém o modo direto, sem painel do agente): biblioteca vazia, nada pré-marcado, 1 miniatura certa. É o que o `lote-flow.sh` faz. Projeto reaproveitado com várias gerações = referência errada.
3. **Trava automática depois de gerar, antes de baixar/gastar mais:** `python3 -I scripts/comparar-quadro.py <clipe.mp4> <imagem-inicial.jpg>` (diferença média do 1º quadro × imagem; certo ≈ 14, errado ≈ 38; limite 28; sai com código 3 se acima). Falhou = descartar o clipe, parar o lote e olhar a prévia.
4. **Conferir o QUADRO de todo clipe, inclusive os gerados à mão** (item 6 da conferência do composer). Transcrição certa não prova cena certa.
5. **Duração:** O rótulo do controle, quando aparece, é `Length` na UI em inglês (o gerador só achava `Dura`/`Duration`; `Length` foi acrescentado). Conferir sempre `duração gerada ≥ pedida − 0,6 s` e silêncio final ≥ 1,0 s (`scripts/conferir-clipe.py <clipe> "<fala>"`).
7. **Nunca reenviar a mesma peça sem decisão da pessoa (regra de 29/11/2026: «tá enviando a mesma imagem 2 vezes há algum tempo»):** o mesmo CT foi gerado 3 vezes em uma tarde (a 1ª com a referência errada, a 2ª à mão, a 3ª no lote), gastando crédito. Antes de enviar: ver se já existe clipe/kit da peça na pasta e na grade; o lote grava cada envio em `enviados.log` (id, hora, projeto) e **recusa reenviar id já registrado** sem `FORCE=1`. Causa do «mesma imagem 2×»: seletor de mídia com o item mais novo pré-marcado (regra 1) + repetição às cegas depois de «enviado sem vídeo» (regra 6).
8. **KIT MANUAL SEMPRE PRONTO na pasta de cada peça (regra de 29/11/2026: «deixa sempre a imagem do Flow da cena, txt com prompt e tempo; eu gero à mão se quiser e te aviso»):** `CTxx-…/nossa/flow-manual/` com `imagem-inicial.jpg` (a aprovada, < 1 MB), `prompt-flow.txt` (um parágrafo, fala exata, timeline, sem música, LIGHTING), `tempo.txt` e `CONFERIR.txt` (ajustes do composer e conferências). Toda peça com abertura/take do Flow ganha o kit **ao ser aprovada a imagem inicial**, antes de qualquer envio automático; a pessoa pode gerar à mão e avisar, e o agente segue dali (baixar, conferir quadro/fala, montar). Gerador: `gerar-prompts-flow.py` da pasta das aberturas da oferta.
6. **«Enviado» sem vídeo e sem cobrança** (CT18 ×3, CT38, CT40): olhar a grade e o saldo antes de repetir; não repetir às cegas. Com projeto novo por clipe não voltou a acontecer nos testes de 29/11 (ainda em observação).

## 🔒 Sem crédito pra 720p: gerar 360p, BAIXAR 360p, upscale local (regra de 29/11/2026)
Baixar o tamanho original (360×640). **Não** usar o «720p Upscaled» (`flow-dl-720.cjs`, regra revogada no mesmo dia: estoura e redesenha detalhes). Fluxo completo: `~/.claude/skills/ctv-edicao/references/UPSCALE-360-NATURAL.md`.

## 🔒 QUALIDADE: gerar 720p e baixar 720p, SEM upscale (regra de 29/11/2026)
Padrão de todo criativo: **gerou em 720p = baixa o 720p «Tamanho original» e usa como veio, SEM upscale** (nem «1080p Aprimorada», nem «720p Upscaled» do Flow, nem o upscale local). Salvar como `nossa/flow-manual/abertura-flow-720-nativo.mp4`. É o que o `flow-gen.mjs` (e o MCP) já baixam; no menu da página do clipe (`/edit/<id>`) o item é `720p Tamanho original`. Conferir com `ffprobe`: 720×1280. A montagem final continua 1080×1920 (só o enquadramento da composição; nenhum passo de upscale no clipe).
**Revogado:** «baixar sempre 1080p Aprimorada» (13/11) e o uso de `flow-dl-1080.cjs` / `flow-casar-1080.py` / `flow-dl-720.cjs` em criativo. Só voltam se a pessoa pedir.

## Código do gerador
Fork `github.com/by-lua/google-flow-mcp`, branch `pt-br-labels`, em `~/.local/share/google-flow-mcp` (`npm ci && npm run build`). Não trocar pelo pacote do npm (não lê o Flow em português).
Composer direto (botão `Gatilho de configurações`, `Iniciar geração`), faz até 3 tentativas com recarga, baixa 720p original pelo `…=mm,22,15`, age em ritmo humano (`src/flow/human.ts`).
Se o `dist/` não existir, `cd ~/.local/share/google-flow-mcp && npm ci && npm run build`.

## Lições da leva <Oferta Exemplo> (22/11/2026, 9 clipes falados) — cada linha é um fato medido
- **Duração do clipe falado:** a 1ª palavra entra aos 0,9–1,3 s e o Flow fala ~2,5 palavras/s. Use `1,2 s + palavras ÷ 2,5 + 1,5 s de respiro` (17 palavras → **10 s**). Com 8 s, 17 palavras reprovaram 2× (a fala invadiu o respiro, folga ≤ 0 s); com 10 s passaram com folga de 2–3 s. Tabela completa em `criativo` § «Duração de cada clipe do Flow».
- **Gate automático (sem ouvir):** extrair o áudio do clipe (`ffmpeg -vn -ac 1 -ar 16000`) e transcrever no Groq (`whisper-large-v3`, `language=fr`, `timestamp_granularities=word`; chave em `~/.config/watch/.env`; **usar Python/urllib, o hook bloqueia `curl`**). Aprova se: palavras ≥ esperadas−2, 1ª palavra ≥ 0,5 s e `duração − fim da última palavra ≥ 1,0 s`. Reprovou → regera 1× com +1 a +2 s; reprovou de novo → parar e avisar. Modelo pronto: `OFERTAS/<slug-da-oferta>/criativos/leva-2026-11-22/loop.py` (imagem GPT → clipe Flow → gate, idempotente, 1 clipe por vez; ~2,5 min por clipe de 8–10 s).
- **Saldo de créditos sem abrir a conta:** na página do projeto, clicar o botão `aria-label^="Conta do Google"` e ler o texto «N créditos do Google Flow» (`eval` no `body.innerText`). Medido: 9 clipes de 8–10 s (+2 regerações) gastaram ~333 créditos (≈ 3 créditos/s, um pouco abaixo na prática).
- **`/u/N` muda quando se troca de conta no perfil:** conferir sempre o e-mail em `Conta do Google` antes de enviar (em 22/11 `u/0` = Lead Go, `u/1` = suporteonestreamtv, `u/2` = americaassistenciape; era diferente em 16/11). Mapa atual de contas e projetos: `_memoria/contas-e-codigos.md`.
- **`flow-dl-1080.cjs` achava 0 tiles (corrigido 22/11):** o filtro exigia miniatura > 100×150 px e `left > 200`, mas a grade do Flow usa miniaturas de ~85×152 px; o script agora usa `> 60×100`, `left > 100` e fixa o viewport 1920×993 na aba nova. Se voltar a dar «tiles na grade: 0», medir as miniaturas com `getBoundingClientRect` antes de culpar login. O download passa por TODAS as miniaturas (~45 s por vídeo, imagens puladas): rodar com o Flow ocioso (nada gerando ao mesmo tempo).
- **Prévia (`flow-gen.mjs` sem `send`):** o print do composer sai em `~/.google-flow-mcp/screenshots/…_video-ready.png`. No `send` o log mostra «reference file chosen» **duas vezes** e mesmo assim o composer fica com **1** miniatura: não é duplicação; conferir pelo print/1º quadro do clipe.
- **Conferência do 1º quadro:** 3 quadros (0 s, meio, fim) lado a lado com `ffmpeg … hstack`; no fim do clipe a boca está fechada e a pessoa parada (respiro).
- **«Falha ao baixar a mídia» no 1080p (22/11/2026, conta Lead Go, clipes novos):** o menu mostra `270p · 720p · 1080p Aprimorada · 4K (upgrade)`; ao clicar `1080p` o Flow responde com o aviso «Falha ao baixar a mídia» e o script estoura 240 s esperando o `download` (nenhum arquivo cai). É erro do lado do Flow. Antes de culpar o script: abrir 1 clipe em `/edit/<id>`, clicar `download` → `1080p` e **ler o aviso na tela**. Tentar de novo depois de alguns minutos e em outra conta; se persistir, seguir com o 720p (montagem sobe para 1080×1920) e registrar «1080p indisponível» no `BIDCAP.md`.

## 🔒 Anexar a imagem = COLAR no campo de prompt (Lua, 12/12/2026) — vale no Flow como no Muse
**Não abrir seletor de mídia, não subir para a biblioteca e depois escolher como Elemento.** Faz como no chat do Muse: clicar no campo de prompt do composer, **colar a imagem** (`ClipboardEvent("paste")` com `DataTransfer` contendo o `File` JPG ≤ 1 MB: `~/.claude/skills/muse-video/scripts/colar-imagem.js`, trocando `__B64__` pelo base64 do JPG). Colar já faz o upload e a miniatura já fica anexada no composer; em seguida só digitar o prompt (uma linha). Passos: 1) JPG da cena (`magick in.png -strip -quality 92 up/in.jpg`, < 1 MB); 2) colar no composer; 3) conferir UMA miniatura (a da cena) no print; 4) digitar o prompt; 5) conferir 720p · duração · 9:16 · <projeto-isolado> e enviar. Se a colagem não anexar (nenhuma miniatura), aí sim cair no seletor antigo e avisar. **O `scripts/flow-gen.mjs` ainda anexa pelo seletor de mídia (fluxo antigo): enquanto ele não for trocado pela colagem, a colagem manual no composer (agent-browser) é o caminho preferido; o gerador antigo fica de reserva.** Conferir sempre o 1º quadro do clipe × imagem (`comparar-quadro.py`).

