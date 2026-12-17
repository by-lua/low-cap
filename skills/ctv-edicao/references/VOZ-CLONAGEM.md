# Voz do criativo — clonar e narrar (principal: KikiVoice) — decisão da pessoa, 13/11/2026
> **Escopo (regra de 04/12/2026): este fluxo (KikiVoice + voz da expert salva no Kiki) vale só no SETUP CLÁSSICO (GPT Playwright + Flow + KikiVoice). No setup KIE a voz é ElevenLabs: `criativo/references/SETUP-GERACAO.md`.**

## Regra de voz (atualizada 14/11/2026)
Cada vídeo usa UMA voz do começo ao fim: a voz do clipe de abertura gerado no Flow (a pessoa falando o gancho) é clonada e narra o resto.
**Uma voz fixa por PRODUTO + IDIOMA**, registrada no `ATIVOS.md` § 7 da oferta com nome/clone e arquivo de amostra. Não se troca a voz por leva, por peça nem por formato; voz de outra oferta nunca vale, mesmo no mesmo idioma. Produtos diferentes (ou o mesmo produto em outro idioma) têm vozes diferentes.
A abertura mantém a voz original do Flow; a clonada entra só depois dela. **Antes de gerar qualquer narração, abrir o `ATIVOS.md` § 7 e usar a voz registrada**; sem registro = `FALTA — pessoa define`, não gera. Abrir `criativo` + `ctv-edicao` ANTES de montar; regra completa em `criativo/references/PERSONA-EXPERT-VOZ-POR-PRODUTO.md`.

## 🔒 ANTES DE QUALQUER GERAÇÃO NO KIKIVOICE: SUBIR A AMOSTRA DA EXPERT E CONFERIR «EM USO» (regra de 18/11/2026: «você não subiu o áudio de referência antes de clonar, tá errado»)
Gerar texto no KikiVoice sem passar por isto usa a voz que SOBROU na página (no <Oferta Exemplo> saiu com uma amostra da Fish, não a da expert). Obrigatório, nesta ordem, em TODA narração e em toda troca de voz de clipe:
1. Abrir `ATIVOS.md` § 7 da oferta e pegar o arquivo de amostra da expert (AR: `criativos/_refs/elenco/voz-ref.wav`).
2. No KikiVoice (Clonagem de Voz): **Carregar Áudio** → subir a amostra → dar um **nome claro** (ex.: `nicho-expert-voz-ref`) → **Próximo Passo**.
3. Conferir na lista «Meus Carregamentos»: o cartão com esse nome está **«Em Uso»** (a amostra vale ~24 h; passou, sobe de novo).
4. Só então rodar o script com `KIKI_AMOSTRA=<esse nome>`: o `kiki-gerar.cjs` RECUSA gerar se a amostra não estiver Em Uso. Para troca de voz de clipe, o alvo do `kiki-trocar-voz.cjs` é esse mesmo nome.
5. Narração gerada sem este passo = descartar e refazer. Idioma, sotaque e gênero continuam preenchidos (nunca automático).

## 🔒 NUNCA GERAR EM DOBRO: erro do script ≠ geração que falhou (regra de 13/12/2026: «geração em dobro é ridículo»)
Caso real (UK ct33): o `kiki-gerar.cjs` gerou o áudio no site mas disse `ERR sem resultado` (não detectou/baixou); foi rodado de novo às cegas e o Kiki gerou o 2º áudio igual. Regras:
1. **`ERR` depois de «Clonar Voz Agora» NÃO significa que nada foi gerado.** Antes de repetir qualquer geração (Kiki, KIE, ElevenLabs, Muse, Flow), conferir na própria página/lista de resultados se já saiu; só repete se a lista estiver sem ele.
2. O script agora faz essa checagem sozinho: se o resultado mais novo da lista já é deste texto e modelo, **baixa sem gerar** (`KIKI_REGERAR=1` força nova geração de propósito). A mensagem de erro manda não rodar de novo.
3. Rodar UMA geração por vez e esperar o resultado; comando que vai para segundo plano continua rodando: não disparar outra cópia enquanto ele não terminar.
4. Vale para todo gerador pago ou com cota: erro/timeout → conferir saldo e lista antes do retry (KIE: `balance` antes e depois; timeout sem cobrança pode repetir).

## Fluxo da voz (regra de 16/11/2026) — vale pra todo produto e idioma novo
1. **Primeiro o clipe de abertura no Flow** com a pessoa do elenco falando o gancho (a voz nasce aqui).
2. **Extrair a voz do clipe** (`ffmpeg -vn -ac 1 -ar 44100`, arquivo `VOZES-<mercado>/<id>-voz-flow-v1.wav`) e **passar à pessoa** (arquivo + transcrição conferida).
3. **Pessoa diz OK** → só então clona no KikiVoice e narra. Pessoa não aprovou = não clona, regera o clipe.
4. **Clonar no KikiVoice com idioma, sotaque e gênero SEMPRE preenchidos, nunca em «automático»** (a detecção automática erra idioma e sotaque). O `kiki-gerar.cjs` agora EXIGE as variáveis `KIKI_LANG` (trecho do nome na lista: `Ital`, `Spanish`, `French`…), `KIKI_GENDER` (`Male`|`Female`) e `KIKI_ACCENT` (código da lista de sotaque regional, ex. `AR` para espanhol argentino; `nenhum` só quando o idioma não mostra lista, como o italiano). Sem elas o script para com erro. O corte usa `KIKI_ASR_LANG=<es|it|fr…>` (idioma da transcrição Groq).
   Ex. IT: `KIKI_CDP_PORT=9314 KIKI_LANG=Ital KIKI_GENDER=Female KIKI_ACCENT=nenhum node scripts/kiki-gerar.cjs texto.txt completo.mp3 Multilingual` e depois `KIKI_ASR_LANG=it python3 scripts/kiki-cortar.py completo.mp3 linhas.json <pasta>`.
5. Amostra nova: o modal só libera `Próximo Passo` na 1ª tentativa; se a UI mudou de layout (cartões menores depois do 1º upload), clicar em `Carregar Áudio` pelo cartão visível, fechar o modal (X) e subir de novo se o botão ficar cinza.

## 🔒 Clipe falado do Flow: troca para a voz clonada (regra de 17/11/2026) — fluxo aprovado
**Voz da personagem = SEMPRE a clonada (regra de 17/11/2026, aprovou o fluxo: «a partir de agora esta personagem sempre vai ter esta voz»).** O Flow gera uma voz diferente em cada clipe falado; por isso TODO clipe falado do Flow passa pela troca para a voz clonada da personagem (1 voz por gênero, por produto/idioma), e o corpo narrado usa essa mesma voz. Fluxo: 1) Tirar o áudio do clipe INTEIRO do Flow (`ffmpeg -i clipe.mp4 -vn -ac 1 -ar 44100 origem.wav`); 2) KikiVoice «Modificador de Voz»: `KIKI_CDP_PORT=9314 node ~/.claude/skills/ctv-edicao/scripts/kiki-trocar-voz.cjs origem.wav <trecho-do-nome-da-amostra-clonada> convertido.mp3` (a amostra do clone tem de estar «Em Uso»; vale 24 h; captcha é da pessoa); 3) devolver o áudio novo ao clipe inteiro (`ffmpeg -i clipe.mp4 -i convertido.mp3 -map 0:v -map 1:a -c:v copy -c:a aac -t <duração do clipe> clipe-vozclone.mp4`); o convertido sai do MESMO tamanho e ritmo do original, **sem encaixar, esticar nem cortar nada**; 4) só depois a montagem usa `clipe-vozclone.mp4` e recorta (campo `ate`). Conferir transcrição (Groq) e boca; arquivo novo, o clipe original do Flow fica guardado. Substitui a regra de 16/11 (manter a voz original do Flow), que vinha de testes com TTS+atempo e conversão com encaixe; o fluxo novo (converter o clipe inteiro, devolver e só então recortar) foi aprovado.

Histórico (não usar): em 16/11 a pessoa reprovou (a) TTS por texto + atempo sobre clipe mudo (a boca não casa) e (b) a conversão quando a voz clonada era encaixada/esticada no tempo; em 17/11 testou a conversão do áudio do clipe inteiro, devolvida ao clipe sem encaixe (duração e início da fala batem em centésimos de segundo) e aprovou. `trocar-voz-clipe.py` (encaixe/atempo) ficou desnecessário.

## Catálogo das opções (conferido em 12-13/11/2026)
| Opção | Clona? | Veredito |
|---|---|---|
| **KikiVoice** (kikivoice.ai/br, "Clonagem de Voz por IA") | SIM, testado, voz argentina fiel | **PRINCIPAL.** Grátis, sem cadastro, 80.000 créditos, rápido (~1-2 min por áudio), 3 modelos, até 1.000 caracteres por geração. Procedimento abaixo. |
| **Fish Audio** (fish.audio/pt/app/text-to-speech) | SIM (clonagem própria) + biblioteca de vozes prontas | **BOA OPÇÃO, indicada pela pessoa 13/11/2026.** Navegador com login da pessoa. Duas formas: (a) voz pronta da biblioteca (ex.: «Voz Femenina Español · Carla Santos», espanhol, feminina, jovem — a descrição em inglês da página é de outro modelo, escute a amostra antes) ou (b) clonar a voz da abertura. Limite por geração: 500 caracteres (a caixa mostra «0 / 500»; pessoa confirmou 500 em 13/11/2026), então dividir o roteiro em blocos nas fronteiras de frase; cada geração devolve 2 takes (escolher/baixar o melhor). Usar quando o vídeo não tem abertura falada para clonar (ex.: abertura só com a mão) ou quando o KikiVoice não servir. Perfil de navegador, porta e conta: `_memoria/contas-e-codigos.md` (seção Fish Audio). |
| LoveVoice (lovevoice.ai) | só texto-fala confirmado | Reserva de texto-fala; clonagem não verificada. |
| Speechma (speechma.com) | SIM | Reserva: anúncio diário + código digitado por pessoa (pessoa rejeitou: quer automático). Regra do anúncio em `VOZ-CLONAGEM-VOICESTUDIO-reserva.md`. |
| VoiceStudio local (VoxCPM2 / CosyVoice 3) | SIM | **Rebaixado:** CPU lenta (~15 min por voz de ~50 s), trava o Overclock e o PC. Só à noite, sem uso. Detalhes: `VOZ-CLONAGEM-VOICESTUDIO-reserva.md`. |
| Hub / TTS (`narracao-tts`) | NÃO (só vozes prontas) | **Inutilizável** (sem cota/qualidade; pessoa 13/11). Não usar. |
| NaturalReader | — | Reprovado pela pessoa (09/11): "não natural". |
| OmniVoice | SIM | NÃO COMERCIAL: nunca em anúncio. |
| MiniMax (`minimax-tts`), ElevenLabs, fal.ai | SIM, pagos | Só se a pessoa pedir e fornecer conta/chave. |
Ordem: KikiVoice → (se fora do ar) VoiceStudio à noite → pedir à pessoa. Perfil de navegador, porta e resultados de teste: `_memoria/contas-e-codigos.md` (seção KikiVoice).

## KikiVoice — como usar (scripts em `ctv-edicao/scripts/`)
1. Subir o perfil de navegador do KikiVoice (`~/.claude/bin/browsers.sh <perfil>`; `KIKI_CDP_PORT=<porta>`), abrir `https://kikivoice.ai/ai-voice-cloning/br`.
2. **Voz-amostra:** `Carregar Áudio` → `input[type=file]` com a wav da abertura do Flow (5-30 s) → `Próximo Passo`. Ela aparece em "Meus Carregamentos" como **Em Uso** (válida 24 h; trocar de homem/mulher = botão `Usar` da outra).
3. **Caixa de direitos** ("você confirma que tem os direitos de usar as amostras"): só marcar com amostra NOSSA (voz gerada por nós no Flow). Nunca com voz de terceiro.
4. **Modelo = Kiki Multilingual.** Teste de 13/11 com a mesma frase afirmativa: Core e Pro devolveram entonação de PERGUNTA («¿Fue creado…?»); Multilingual saiu afirmativo e com o tom mais próximo da amostra (f0 114 Hz × 118 Hz da amostra). Os três modelos acertam o texto e o timbre (correlação ~1,0).
5. **Texto de UM criativo inteiro numa geração só** (limite **1.000 caracteres**; CT de ~100-150 palavras cabe): uma frase por linha. Passou de 1.000 → dividir em blocos nas fronteiras de frase.
   `KIKI_CDP_PORT=<porta> node scripts/kiki-gerar.cjs <texto.txt> <completo.mp3> Multilingual` (seleciona o cartão do modelo da coluna da direita, cola o texto, marca a caixa, gera, pula a oferta "Continuar com Todos os Modelos", baixa o resultado do topo da lista).
6. **Cortar por frase:** `python3 scripts/kiki-cortar.py <completo.mp3> <linhas.json> <pasta-saida>` (alinha o roteiro à transcrição, exige ≥ 90% das palavras casadas; imprime a palavra final de cada trecho). Conferir: «fim» = palavra final do roteiro em todas as frases.
7. **Baixar na hora:** os resultados expiram em 30 min.
8. Conferir antes de montar: transcrição igual ao roteiro, gênero certo, sotaque rioplatense, sem pergunta no lugar de afirmação; mostrar 1 frase à pessoa na 1ª vez da leva.

## KikiVoice sem ElevenLabs — receita de 07/12/2026 (CTV 22 PT, plano ElevenLabs sem saldo de operações de voz)
1. `~/.claude/bin/browsers.sh kiki` (porta <PORTA>). 2. **Subir a amostra:** `KIKI_CDP_PORT=9314 node scripts/kiki-subir-amostra.cjs <amostra.wav> <nome-claro>` (confere «Em Uso»; vale ~24 h). 3. **Gerar:** `KIKI_CDP_PORT=9314 KIKI_AMOSTRA=<nome> KIKI_LANG=Portug KIKI_GENDER=Female KIKI_ACCENT=PT node scripts/kiki-gerar.cjs <linhas.txt> <completo.mp3> Multilingual` (PT-PT = idioma `Portug` + sotaque `PT`). 4. **Verificação de segurança:** aparece uma vez por perfil/sessão; se o modal mostrar «Verification successful», clicar em «OK - Continuar Clonagem». Se pedir quebra-cabeça, é da pessoa. 5. **Não abrir outra conexão CDP no mesmo navegador enquanto o `kiki-gerar.cjs` roda:** o arquivo temporário do download some e o script termina com `ENOENT` / `sem resultado`. Se isso acontecer, o áudio JÁ está em «Resultados Gerados» (expira em ~30 min): baixar o 1º cartão pelo botão `Download` com `page.waitForEvent('download')` + `saveAs`, sem gerar de novo. 6. **Cortar por frase:** `kiki-cortar.py` (alinha por ASR) falha com «nicho» ouvido como «sábados» ou número por extenso lido como dígito (`alinhamento fraco`); usar `python3 scripts/cortar-por-silencio.py <completo.mp3> <N> <pasta>` (corta nas N-1 maiores pausas; conferir os tempos). 7. **Montador de expert da oferta:** `VOZ_PRONTA=1` com `vo/l1.mp3..lN.mp3` prontos pula a clonagem da ElevenLabs.

## Captcha do KikiVoice — gerar TUDO de uma vez e avisar a pessoa (regra 13/11/2026)
- Na primeira geração aparece o "Verificação de Segurança Rápida" (quebra-cabeça de deslizar, Geetest; o site diz que é **único**). **Nunca resolver captcha nem contornar**: é da pessoa.
- Por isso: **antes de gerar, avisar a pessoa** que vai aparecer um quebra-cabeça na janela do KikiVoice e que ela precisa resolver (deslizar + `OK - Continuar Clonagem`) enquanto o script roda. Preparar TODOS os textos da leva (um arquivo por criativo) e rodar a fila inteira em segundo plano numa tacada: `for ct …; do node scripts/kiki-gerar.cjs …; python3 scripts/kiki-cortar.py …; done`.
- O `kiki-gerar.cjs` imprime `CAPTCHA: aguardando…` e ESPERA (até 15 min) sem abortar; quem acompanha o log avisa a pessoa na hora que a linha aparecer. Depois de resolvido, a fila segue sozinha.
- Se o captcha voltar em outro dia/sessão, repetir o aviso. Solução definitiva (sem passo humano) fica em aberto: é o ponto a decidir com a pessoa.

## Erros reais (13/11/2026) e como o script já se protege
- **Modelo errado:** o rótulo "Kiki Multilingual" também aparece na lista de resultados (esquerda); clicar o primeiro rótulo seleciona nada. O script clica o cartão da coluna da direita e confere `Modelo Kiki Multilingual:` no painel.
- **Resultado errado baixado:** o contador "Expira em 30m" muda sozinho e parece "resultado novo". O script só aceita cartão cujo texto começa igual ao enviado.
- **Clique em "Clonar Voz Agora" ignorado** (botão animado): usa clique forçado.
- **Números:** "16", "73" viram palavras na transcrição; o corte usa alinhamento tolerante (difflib), não contagem de palavras.


## Armadilhas reais de 13/11/2026 (sessão CTV 10)
- **KikiVoice, subir amostra:** `Carregar Áudio` → `Carregar Arquivo` → `upload 'input[type=file]'` com a wav → esperar o botão `Próximo Passo` liberar (campo «Nome da Voz» já vem preenchido). **Não clicar em refs do modal nem editar o nome** (um clique errado apagou o nome e o botão ficou desabilitado); se o botão não liberar em ~15 s, fechar o modal e carregar o arquivo de novo. Clique em `Próximo Passo` por `eval` (`button` com o texto) quando o ref falhar. Resultado: voz «Em Uso», gênero detectado.
- **`kiki-gerar.cjs` pode dar `ERR sem resultado` na 1ª vez:** repetir uma vez (a 2ª passou em ~27 s) antes de investigar.
- **Fish Audio:** a busca da biblioteca abre em português e ignora o idioma da URL; a voz certa é a que a pessoa favoritou e deixa selecionada na página `app/text-to-speech` (botão da voz no painel). Texto: clicar no editor, `Control+a`, `Delete`, `keyboard inserttext`; ≤ 500 caracteres; `Gerar fala`; cada geração devolve 2 takes («Descarregar»). Confirmar que o áudio baixado é novo (md5/duração ≠ do bloco anterior).
- **Shell (zsh):** guardar `agent-browser --session X` numa variável com espaços NÃO funciona (`command not found`); escrever o comando completo ou usar função.
- Juntar blocos: `ffmpeg … apad=pad_dur=0.35 … concat` e alinhar o texto inteiro (alinhador `spa`/`fra`, exige mesmo nº de palavras; números por extenso no `tts`).

## Lições KikiVoice (<Oferta Exemplo>, 22/11/2026)
- **Dois recursos, comportamento diferente:** o **gerador** (`kiki-gerar.cjs`, página Clonagem) funcionou sem problema; o **modificador/troca de voz** (`kiki-trocar-voz.cjs`, página `ai-voice-changer`) é o que abre o modal «Verificação de Segurança Rápida» (Click to verify → OK - Continuar) e trava até a pessoa passar o captcha (o script espera até 15 min; `pos.py` do <Oferta Exemplo> perdeu 25 min em timeout). Quando o captcha estiver falhando: montar com a voz original do Flow na abertura, **marcar PROVISÓRIO** (`SEMTROCA=1 python3 -I pos.py N`, arquivo `-PROVISORIO-vozflow`) e trocar a voz depois.
- **Sotaque:** francês mostra lista regional (`BE`, `CA`, `CH`, `FR`): `KIKI_LANG=French KIKI_GENDER=Female KIKI_ACCENT=FR`. Sem `FR` o script aborta («este idioma tem lista de sotaque regional»).
- **Página certa antes de gerar:** o `kiki-trocar-voz` deixa a aba em `/ai-voice-changer/br`; o `kiki-gerar` só funciona em `/ai-voice-cloning/br`: navegar antes (`agent-browser --session kiki --cdp 9314 navigate https://kikivoice.ai/ai-voice-cloning/br`) ou dá «cartão do modelo Multilingual não achado».
- **Só UMA amostra «Em Uso» por vez:** trabalhar uma oferta/idioma por lote (<Oferta Exemplo> e nicho AR não se misturam na mesma sessão); ao trocar de oferta, subir a amostra dela e conferir «Em Uso». Upload por `agent-browser upload 'input[type=file]' <caminho absoluto>`, nome claro no campo «Nome da Voz» e `Próximo Passo`.
- **Corpo de 5 linhas (~330 caracteres) = 1 geração por peça** (limite 1000); o `montar_v2.py` alinha e legenda sozinho a partir do `vo.wav`.

## 🔒 Voz trocada tem que entrar JUNTO com a boca (regra de 22/11/2026: «a voz e a fala no começo não batem, a voz está começando muito cedo»)
- **Causa:** o «Modificador de Voz» do KikiVoice devolve o áudio SEM o silêncio do começo. O clipe do Flow tem ~0,9–1,2 s de sorriso mudo antes da fala; o áudio convertido começa quase em 0 s e o `trocar-voz-flow.sh` antigo só completava o FIM com silêncio. Medido na leva <Oferta Exemplo>: voz adiantada em **0,14 s (CTV 38), 0,48 s (CTV 41), 0,52 s (CTV 44)**; muda de clipe para clipe, por isso nem toda peça destoa.
- **Correção embutida (a partir de 22/11/2026):** `scripts/trocar-voz-flow.sh` agora chama `scripts/sync-onset-voz.py`, que mede **sem API** o 1º instante em que a energia passa de 25 % do pico (janela de 20 ms) no clipe original e no áudio convertido, e devolve o mesmo silêncio inicial (`adelay`) antes de recolocar o áudio no clipe. Imprime «alinhamento do começo da voz: Xs». Requer `numpy`: usa o python do venv `~/Developer/legenda-karaoke/.venv/bin/python` (o python do sistema não tem). Desligar só para teste: `SEM_SYNC=1`.
- **Gate (obrigatório):** depois da troca, conferir que a 1ª palavra do áudio trocado cai no mesmo instante da boca do clipe original (diferença ≤ 0,04 s): `onset(original)` × `onset(trocado)`; o método local bate com a transcrição do Groq a ~0,01 s (41: 0,94 × 0,46 s). Clipe trocado ANTES desta regra: `ctv-edicao`/oferta `sync_local.py` (modelo em `OFERTAS/<slug-da-oferta>/criativos/leva-2026-11-22/sync_local.py`) refaz a partir do bruto, sem Kiki.
- **Não usar a transcrição (Groq) para medir isso em lote:** bate no limite de requisições (HTTP 429).
