---
name: ctv-video
description: Produz criativo de vídeo do sistema LOW-TICKET a partir da ficha da leva aprovada — cenas (Flow), narração (KikiVoice clonando a voz do Flow), gravações de tela do entregável, b-roll — e entrega pra edição. Use para gerar vídeo demonstrativo, UGC, expert, caixinha, POV.
---

<!-- gate-anti-vazamento -->
> **🔒 GATE ANTI-VAZAMENTO (obrigatório, vale antes de qualquer passo desta skill).** Esta skill é **modelo** reutilizável e compartilhável: nada de oferta real entra nela nem sai dela para um pacote público. Isso inclui **imagem** (capa, mockup, story, print de página ou de checkout, foto de produto, depoimento, rosto de pessoa real, print de anúncio ou de vídeo de terceiros), **nome** (oferta, produto, marca, expert, mentor, concorrente, cliente), **preço, copy, domínio, conta e ID**. Em exemplo, use `Oferta Exemplo`, `nicho`, `Mentor`.
> **Onde esta skill pedir uma imagem de REFERÊNCIA:** use só (1) a que a **pessoa anexar nesta sessão** (fica na pasta da oferta dela, nunca em `skills/`), (2) uma **imagem gerada nova**, sem marca, sem nome e sem rosto real, ou (3) a **descrição escrita** em `low-ticket/references/REFERENCIAS-VISUAIS.md`: descreva à pessoa o que ela precisa trazer e **pergunte**, em vez de inventar ou de buscar em outra oferta. Se um passo citar um arquivo de imagem que não existe aqui, ele pertence a uma oferta real e foi retirado de propósito.
> Regra completa e checklist de saída: `low-ticket/references/GATE-ANTI-VAZAMENTO.md`.

# ctv-video — vídeo

> **🛑 TRAVA DE PARADA (Lua, 06/12/2026): para gerar QUALQUER vídeo, primeiro gerar as IMAGENS, montar a GRADE (`GRADE*.jpg`, uma célula por imagem, legível), abrir com `xdg-open` e dizer o caminho. SÓ a comprovação humana da grade libera o vídeo.** Nada de animar por conta própria, nem «só os que parecem certos»; conferência do agente não é aprovação. O OK dela vira o arquivo `APROVADO-PESSOA.txt` na pasta do lote, junto da `GRADE*` que ela viu, e `scripts/kie-video.py` RECUSA gerar sem ele. Fluxo: imagens → **PARADA: mostrar + OK** → clipes. Violada em 06/12/2026 (13 takes animados sem mostrar).
> **Setup de geração (regra de 04/12/2026): padrão = KIE (imagem KIE, vídeo KIE, voz ElevenLabs); clássico = GPT Playwright + Flow + KikiVoice.** Regra, pergunta na 1ª instalação e custo do ElevenLabs: `criativo/references/SETUP-GERACAO.md` · vídeo com expert falando: `criativo/references/PROCESSO-KIE-VIDEO-FALADO.md`. **Trechos abaixo sobre Flow/KikiVoice/voz salva no Kiki valem só no setup clássico.**
> **Gerador alternativo (regra de 03/12/2026): KIE por CLI, primeiro; depois o mais barato (GPT Playwright / Flow).** Criativo-imagem = GPT Image 2 sempre 1K (fixado em 04/12/2026); criativo-vídeo/cena = Gemini Omni Flash 1.2 (`google/gemini-omni-flash-1-2`, modo primeiro quadro, 720p, 9 cr/s) — PADRÃO desde 06/12/2026 (Lua); Grok Imagine 1.5 só como reserva, sempre 720p, **duração do clipe = o tempo que a cena fica na tela (KIE cobra por segundo, 1–15 s; não é teto de 8 s como o Flow)**. Modelos, ids, preços e como chamar: `_skills/criativo/references/GERADOR-KIE.md` (manter atualizado). **Vídeo só depois do storyboard em imagem (um take ao lado do outro, prancha única) aprovado; duração do take = tempo que a cena fica na tela (1–15 s, cobrado por segundo), sem gerar 2 takes só para segurar a cena. SEMPRE dizer custo no KIE (clipes × créditos = US$, saldo) e tempo antes de gerar.** 
> **PLANO + imagens juntas + storyboard (regra de 04/12/2026): antes de gerar QUALQUER imagem ou vídeo no KIE, passar o plano (o que gera, o que não gera, créditos × US$, saldo, tempo); gerar as imagens ANTES do vídeo e mostrá-las juntas numa folha de contato (aberta na tela dela, com o caminho) para aprovar; criativo em vídeo = storyboard por criativo, cena a cena, imagem em cima e embaixo «VAI GERAR» / «JÁ EXISTE, NÃO REGENERA» / «MOTION». Regra completa: `criativo/references/PLANO-E-PRANCHA-KIE.md`.**

> **Regra (09/11/2026) — adaptar = refazer cena a cena com o NOSSO material:** cada cena/take do original vira referência de composição e é refeita com o nosso produto oficial do mercado (ATIVOS.md) e texto no idioma do mercado; vídeo = imagem do take no GPT → clipe no Flow com o mesmo movimento; fala, legenda e anuncio.md adaptados; pessoa = elenco do produto+idioma de destino (`ATIVOS.md` § 7) — se ainda não existir, criar e registrar; nunca puxar pessoa/expert/voz de outro produto. Nunca reaproveitar cena com produto/texto de outro idioma ou oferta. Texto completo: skill `criativo` § 3.

**Entrada:** linha aprovada da `FICHA-LEVA` com o **roteiro completo** (gancho + desenvolvimento + CTA) ·
`OFERTA.md` · material do entregável (`criativos/MATERIAL-ENTREGAVEL/`, gravações de tela).
**Saída:** `criativos/<MERCADO>/CRIATIVO-N/` — vídeo final 9:16 + `anuncio.md`; intermediários em `intermediarios/`.

> **🔒 Flow (regra de 29/11/2026):** **gerou em 720p = baixa o 720p «Tamanho original» e usa como veio, SEM upscale** (nem «1080p Aprimorada», nem «720p Upscaled» do Flow, nem o upscale local). Salvar como `nossa/flow-manual/abertura-flow-720-nativo.mp4`.
> **🔒 Sem crédito pra 720p no Flow (regra de 29/11/2026):** imagem GPT em alta qualidade → Flow 360p → upscale natural local → montagem. Ler `ctv-edicao/references/UPSCALE-360-NATURAL.md`.

## Passos
1. **Mapear todos os assets** da oferta antes de montar (gravações, takes, b-roll): cada vídeo usa um pouco de cada.
2. **Cenas de pessoa** (UGC, expert, POV): Flow (`flow-mcp`; reserva `flow-video-playwright`) — pessoa segurando o material real,
   criada a partir de referência real do país (regra abaixo).
3. **Cenas de mesa/demonstração:** 1-2 aparelhos + 3-4 folhas impressas, página diferente em cada; câmera 100% parada
   (tripé, sem zoom/push-in/pan; regra `criativo/SKILL.md` § 3), gesto padrão = apontar.
4. **Voz da personagem = SEMPRE a clonada (regra de 17/11/2026, aprovou o fluxo: «a partir de agora esta personagem sempre vai ter esta voz»).** O Flow gera uma voz diferente em cada clipe falado; por isso TODO clipe falado do Flow passa pela troca para a voz clonada da personagem (1 voz por gênero, por produto/idioma), e o corpo narrado usa essa mesma voz. Fluxo: 1) Tirar o áudio do clipe INTEIRO do Flow (`ffmpeg -i clipe.mp4 -vn -ac 1 -ar 44100 origem.wav`); 2) KikiVoice «Modificador de Voz»: `KIKI_CDP_PORT=9314 node ~/.claude/skills/ctv-edicao/scripts/kiki-trocar-voz.cjs origem.wav <trecho-do-nome-da-amostra-clonada> convertido.mp3` (a amostra do clone tem de estar «Em Uso»; vale 24 h; captcha é da pessoa); 3) devolver o áudio novo ao clipe inteiro (`ffmpeg -i clipe.mp4 -i convertido.mp3 -map 0:v -map 1:a -c:v copy -c:a aac -t <duração do clipe> clipe-vozclone.mp4`); o convertido sai do MESMO tamanho e ritmo do original, **sem encaixar, esticar nem cortar nada**; 4) só depois a montagem usa `clipe-vozclone.mp4` e recorta (campo `ate`). Conferir transcrição (Groq) e boca; arquivo novo, o clipe original do Flow fica guardado. Substitui a regra de 16/11 (manter a voz original do Flow), que vinha de testes com TTS+atempo e conversão com encaixe; o fluxo novo (converter o clipe inteiro, devolver e só então recortar) foi aprovado. Clonagem: idioma, sotaque e gênero SEMPRE preenchidos no KikiVoice, nunca automático (`ctv-edicao/references/VOZ-CLONAGEM.md` § Fluxo da voz); KikiVoice: catálogo, Multilingual, 1.000 caracteres por criativo, aviso do captcha; voz fixa da leva;
   **conferir o gênero** da voz antes de gravar.
5. **B-roll — cenas reais orgânicas do TikTok primeiro** (muito melhores que Pexels/banco):
   - **3-4 termos em inglês** da cena de cada frase (ex. idosos: "dementia activities", "memory care", "ot elderly",
     "cognitive games"; nicho: "learning nicho beginner", "nicho cards on table");
   - rodar `python3 scripts/broll-tiktok.py --out <midia>/VIDEOS-REFERENCIA/<SLUG>-broll-tiktok "termo 1" …`
     (~1 min por termo: busca no perfil `tiktok2`, filtra ≥50 mil views e ≤90 s, baixa em paralelo, folha de contato
     de 4 quadros + `ORIGEM.md`) e criar o symlink em `criativos/`;
   - escolher olhando as `.sheet.jpg`: **sem texto queimado** na parte usada (ou recortar fora dele);
   - `get-brolls` só pra fonte que o script não cobre (YouTube, Wikimedia, NASA, print de notícia) — é lento.
6. **Montar:** regras da `ctv-edicao` (todas). Mecânica de render: `criativo`.

**Pessoa em cena (UGC, expert, POV, foto com gente) — PROTOCOLO FIXO, 4 passos, nenhum pulável (pessoa,
01/11/2026, reescrito explícito 05/11/2026 depois de repetir a explicação várias vezes — ler isto inteiro
antes de gerar qualquer persona, não decidir por conta):**

**Passo 1 — referência da pessoa (SEMPRE obrigatório, nunca pula).** Uma foto real de alguém, usada só
como referência de ESTILO (pele, cabelo, roupa, idade, vibe do país) — nunca a pessoa final, nunca o rosto
final. Três formas de conseguir, qualquer uma serve:
  - **(a) Eu busco no Pinterest** (perfil `pinterest`, porta <PORTA>: `~/.claude/bin/browsers.sh pinterest` →
    `agent-browser --session pinterest`) com termo do país/cena: "mulher brasileira dirigindo carro",
    "mujer argentina en la cocina", "american woman 50s kitchen". Baixo 2-3 fotos em
    `midia/CRIATIVOS-CONCORRENTES/<SLUG>-pessoas-ref/`.
  - **(b) A pessoa manda a foto** (print, link, Pinterest, qualquer imagem de uma pessoa real).
  - **(c) A pessoa pede pra eu achar** — mesma busca do (a), mas ela escolhe entre as opções antes de eu usar.
  Sem foto de referência não se gera persona nenhuma — perguntar à pessoa antes de inventar do zero.

**Passo 2 — gerar a PERSONAGEM NOVA (Imagem 1), sem material, uma vez só por leva.**
  GPT image, 1 anexo (a ref do Passo 1): pedir pessoa NOVA, mesmo jeito real (pele, cabelo, roupa, luz,
  cenário) da ref, mas rosto e traços DIFERENTES — nunca a mesma pessoa da foto. Mãos livres, nada na mão.
  Salvar em `nossa/persona/personagem-base.png`. Essa imagem é a personagem fixa da leva inteira — gerada
  uma vez, reusada em toda cena nova dela.

**Passo 3 — personagem segurando O NOSSO material (Imagem 2), uma vez por cena/CT.**
  > **Antes do prompt, preencher a ficha de cena (local · roupa · pose · câmera · material · luz) e variar entre peças; ângulo selfie converte mais; banco em `_banco-cenas/BANCO-CENAS.md`. Regra: `criativo/references/PERSONA-EXPERT-VOZ-POR-PRODUTO.md` § Ficha de cena (regra de 16/11/2026).**
  GPT image, 2 anexos: Imagem 1 (`personagem-base.png`, pra manter a mesma pessoa) + a capa/mockup REAL do
  nosso produto (livro, caderno, tablet, postal — o que fizer sentido pra cena). Pedir a MESMA pessoa da
  Imagem 1, agora segurando/mostrando o material real na pose da cena (abrindo, exibindo a capa pra câmera
  etc). Nunca volta a usar a foto do Pinterest aqui — só a Imagem 1. Aprovar visual com a pessoa antes de
  seguir. Salvar em `nossa/persona/cena-<nome-da-cena>-<idioma>-aprovada.png`.

**Passo 4 — Flow: imagem da cena (Passo 3) + A FALA EXATA no prompt, numa chamada só.**
  `flow-mcp` (`flow_generate_video` com a Imagem 2 do Passo 3 em `reference_images`; reserva `flow-video-playwright` `video i2v --initial-frame`). O prompt de movimento TEM que
  incluir a fala exata que a pessoa vai dizer, entre aspas, no idioma certo — o Flow já sincroniza boca e
  gera a voz sozinho, não precisa de narração em cima depois. Nunca manda o Flow sem a fala: sem isso ele
  inventa uma fala genérica por conta própria (já aconteceu, fala saiu errada/fora do roteiro). Pegar a fala
  do roteiro aprovado (`FICHA-LEVA` ou plano da peça), nunca inventar.
  Exemplo de prompt: `"<pessoa e pose>, talking directly to camera, lips synced saying in <idioma>: \"<fala
  exata>\". <resto da cena>."`

Isso é tudo — 1 ref, personagem, personagem+material, Flow com a fala. Repetir o Passo 3+4 pra cada cena nova
da mesma personagem (reusando `personagem-base.png` do Passo 2, sem regerar a pessoa).
Objetivo: gente com cara de gente daquele país, não de IA.

Formato e roteiro: `ctv-formatos` + `ctv-copy`. Fecho: → `ctv-revisor`.

**Levar take que já existe pra outro mercado/idioma/produto (regra, 07/11/2026) — 3 passos, nada mais:**
1. Pegar o **frame/imagem da cena do take original** (ex.: `FLOW-TAKES/<take>/frame.png`). Não montar cena do zero.
2. **GPT image** (`gpt-imagem-playwright`), anexo = esse frame. O prompt diz SÓ o que muda: idioma (traduzir todo
   texto pra X)? produto (anexar a capa/página real do produto novo)? preço (anexar/escrever o preço novo)? O resto
   fica igual. Anexo extra só quando muda produto ou preço; mesmo produto em outro idioma = só o frame.
3. **Flow** (`flow-mcp`): anima essa imagem nova com o mesmo prompt de movimento do take original.
**Passo 3 no Flow (regra, 07/11):** `flow_generate_video` com `reference_images` reenvia o arquivo a cada
tentativa e falha com `REFERENCE_NOT_ATTACHED`, deixando cópias duplicadas no projeto (4 do mesmo frame). Fazer
assim: (a) subir o frame UMA vez (a 1ª chamada já sobe, mesmo falhando); (b) `flow_project_open` pra limpar o
composer; (c) `flow_inspect` clicar no "+" do composer → escolher o asset já enviado na lista → "Incluir no
comando" → esperar o seletor fechar; (d) só então `flow_generate_video` **sem** `reference_images`, só o prompt
(preview `auto_confirm=false`, depois `true`). Nunca reenviar o mesmo arquivo. Antes de subir, olhar a lista de
recentes: se o asset já existe, usa ele. Sem a imagem anexada no composer, não gera.
Mostrar a imagem do passo 2 à pessoa antes do passo 3. Erro real (07/11, nicho FR→AR): mandei 5 anexos (páginas AR +
capa) direto no Flow pra "recriar" a cena — ruído, composer travou. Imagem é no GPT, não no Flow.

**Catálogo de takes de demonstração:** antes de inventar uma composição, consultar `criativo/references/takes-mesa-real.md` (catálogo A–O). Take J = TV com página inteira e caneta apontando + zoom orgânico; pode variar mão pela direita/esquerda e usar outra página REAL. Impresso = D/I/O. Não rolar para inventar conteúdo: regra `flow-video-playwright` § Conteúdo de tela fechado.


## Regras novas (regra de 12/11/2026) — ver também `criativo` § 4
- **Persona base = só o rosto.** No Passo 3, anexar a base como referência de rosto e descrever roupa, objetos e cenário NOVOS da cena; colar, fundo e roupa da base não valem. A pessoa pode entregar a base pronta (homem e/ou mulher): então pular os Passos 1 e 2.
- **Abertura de pessoa segurando o material** (preferência, só quando ela pedir; não é obrigatória; vale quando o original não tem): imagem 9:16 no GPT com anexos = rosto base + capa real (recorte plano rente, full-bleed) + 2 páginas reais; prompt repete a forma física do material (`ATIVOS.md` seção 5) e os proibidos de cena. Mostrar a imagem à pessoa; aprovada, subir a 1080×1920 e só então animar/falar no Flow.
- **Takes de demonstração:** gravação de TELA do celular (screen record vertical) do produto em todos os vídeos e criativos que mostram o material; filmagem de notebook/TV com a câmera (qualidade baixa) só 1-2 soltas; Flow é a prioridade (5-6 takes, até 9) e ocupa quase todo o corpo; gravação de tela = minoria (1-2 cortes). Takes de material do Flow que já existem na oferta são reaproveitados; take novo só para cena muito específica (regra completa: `ctv-edicao` bloco 2, 21/11/2026). Animação do take = só apontar (caneta, dedo, mão passando por cima); nunca folhear nem mexer página.
- **Cena de dor com nicho/livro folheando ou objeto do nicho:** buscar referência de movimento em banco/Pinterest (termos ES e EN na ficha), mas gerar/refazer com texto no idioma do mercado; vídeo com texto de outro idioma não entra como está.

- **Takes de mão (Flow e imagem de partida):** usar a regra de mãos da `ctv-imagem` (§ Mãos, caneta e marcas à mão): uma mão só, caneta preta, sem relógio duplicado. No prompt de movimento do Flow repetir «one hand only» para o gerador não inventar a segunda. **Caneta (13/11/2026):** uma caneta, uma ponta, sempre PAIRANDO acima da página, nunca tocando; conferir a imagem de partida com zoom na ponta antes do Flow (regra `PEN RULE` em `ctv-imagem`). Clipe com 2ª ponta/marca na página = regerar só aquela cena. **Caneta que vira no meio do clipe (09/12/2026):** conferir o clipe em movimento (quadros a cada 0,5 s, `criativo/scripts/qa-take-quadros.sh`); se a caneta inverter de lado/orientação, cortar antes do salto e registrar a janela segura (regra completa em `ctv-imagem` § Mãos, caneta e marcas à mão). Preferir dedo apontando. **Duração (13/11/2026): decidir ANTES de gerar** pelo tempo que o take fica na tela (fala: `0,7 + palavras/3`; material: o trecho de narração que cobre) + 1,5 s de respiro de corte, teto 15 s; não há duração fixa ou pelo gesto; 6 s fixo cortou a fala. Conta e gate pós-geração: `criativo` § « Duração de cada clipe do Flow ».

- **Cauda da abertura:** a abertura termina no fim da fala (+ ≤ 0,5 s), nunca no fim do clipe do Flow; o sorriso parado depois da fala é cortado. Regra e conferência em `ctv-edicao` bloco 2 (21/11/2026).
- **Duração dos clipes de Flow:** a regra antiga « sempre 4-6 s, abertura cabe em ~6 s » (12/11) foi REVOGADA em 13/11/2026 — gerou O1/O2/O3 do Oferta Exemplo B AR com a fala colada no último quadro e o corte comendo a palavra final. Vale `criativo` § « Duração de cada clipe do Flow »: 4-15 s, tamanho = tempo que o clipe fica na tela + 1,5 s de respiro de corte; narração gerada e medida ANTES dos takes de material.

- Tabela de duração dos takes: `criativo/SKILL.md` § "Duração dos takes no Flow".

- **Voz do vídeo (regra de 13/11/2026):** a voz do Flow na abertura é clonada e vai até o fim; mesma voz de homem para todo criativo de homem e mesma de mulher. Receita: `ctv-edicao/references/VOZ-CLONAGEM.md`. Antes de montar, abrir `criativo` + `ctv-edicao`.

## 🔒 Material em cena = caderno espiral físico (regra de 22/11/2026 — padrão geral de toda oferta, sem registro por oferta)
Toda cena da expert, ou em que o material aparece, mostra o material como **objeto físico encadernado em espiral** (regra geral; exceção só em cena muito específica declarada na ficha, ex.: várias páginas espalhadas) (regra completa e erro real: `criativo/SKILL.md` § 4). Prompt: `a physical spiral-bound notebook with a metal coil binding along the edge, real thickness, the real pages inside; NOT loose sheets of paper, NOT a single printed page`. Takes de material: reaproveitar os que a oferta já tem; gerar só cena nova da expert segurando o material e no máximo 1 cena com gravação de tela.

> **Voz (regra de 04/12/2026): ElevenLabs em TESTE no lugar do KikiVoice** (já há TTS ElevenLabs no KIE; clone/troca de voz quando a conta/API dela chegar). Kiki fica como reserva até ela aprovar. `ctv-edicao/references/VOZ-ELEVENLABS.md`.
