# Playbook — refazer uma leva de criativos num idioma novo (caso: Oferta Exemplo B IT a partir do Oferta Exemplo B AR, 16/11/2026)
Resultado aprovado pela pessoa («achei bem legal»): 5 vídeos 9:16 + 4 imagens 4:5 (2 animadas), tudo cena a cena com material do produto no idioma novo, personagens do elenco do idioma e voz única na narração. Vale como molde para qualquer produto/idioma. Dado de conta, e-mail e pixel ficam nos arquivos da oferta, nunca aqui.

## 0. Ordem (cada passo só começa com a saída do anterior)
1. **Abrir**: skill `low-ticket` (`abrir.py`) + `criativo` + `ATIVOS.md` da oferta nova. A leva modelo (AR) vira o «roteiro de cenas»; **nada do material dela entra** (páginas, capa, rosto, voz, texto).
2. **Elenco do idioma** (`ATIVOS.md` § 6/7): a pessoa traz/aprova as 2 faces (mulher e homem). Rosto do mercado antigo é descartado. Voz = «FALTA — sai do clipe do Flow».
3. **Ficha**: tabela peça × (modelo AR, takes que precisa, tela que precisa, estado). Texto: `anuncio.md` por peça = original traduzido fielmente (só idioma/produto/moeda), sempre com tradução PT por bloco.
4. **Imagem inicial de cada take no GPT** (antes de qualquer Flow): gerador por script que lê o prompt do take AR, aplica substituições de idioma, anexa **rosto base + capa/páginas reais do produto + imagem do AR só como composição**. Conferir cada imagem em zoom 1:1: sem texto do idioma antigo, nicho fechada sem título errado, 1 só caderno, sem mate, mãos/caneta corretas, página lida contra o arquivo real. Imagem sai pronta (4:5 = 1080×1350 medido; 9:16 sobe a 1080×1920 só no Flow).
5. **Pessoa aprova as imagens** → Flow.
6. **Flow** (`flow-mcp`): 1 clipe por vez, ≥ 2 min entre envios, prévia sem `send` antes, modo **Agente DESLIGADO** (conta nova abre ligado e o script trava em `settings-menu-backdrop`). Falou-se: abertura falada = gancho completo na fala; tempo = fala + 1,5 s de respiro.
7. **Voz**: a **abertura falada** (1º clipe da pessoa) define a voz → extrair wav → **pessoa ouve e aprova** → clonar no KikiVoice (Multilingual, **idioma e gênero sempre escolhidos**, `KIKI_LANG/KIKI_GENDER/KIKI_ACCENT`; sotaque só quando o idioma tem lista, ex. espanhol) → narração de cada vídeo numa geração (≤ 1000 caracteres, uma frase por linha) → `kiki-cortar.py` por frase com ASR do idioma. Clipes falados seguintes mantêm a **voz original do Flow**: trocar por clone (TTS+atempo) ou converter no «Modificador de Voz» foi testado e **reprovado** («horrível»).
8. **Telas do entregável por dentro**: a **pessoa** grava no celular (original 1080×2340, nunca versão do WhatsApp); nunca Flow, nunca gerado por browser. Na montagem corta barra de status/cabeçalho (`CROP_TELA`).
9. **Montagem** (`MONTAGEM-IT` = cópia do Remotion do AR): `montar.py` com mapa de cenas por vídeo (texto das cenas vem do roteiro de narração, fonte única), clipes no 24 fps como vieram, legenda karaokê no idioma (`align.py --lang ita`), trilha baixa, card final em silêncio com mockup oficial do plano Completo. Falta ≤ 1 s num clipe = congela o último quadro (`tpad`); falta mais = outra fonte. Render prévia com escala `0.6666667` (0.667 dá altura ímpar e o H.264 recusa), final escala 1, via `render-remotion.sh`.
10. **Imagens animadas**: estilos A/B/C (`ctv-formatos/formatos/imagem-animada.md`): só botão/seta/valor por código; páginas reais deslizando; trilha obrigatória; `finalizar-animada.sh`. Cena de vídeo nunca «animada por código».
11. **QA**: ver cada prévia inteira; folha de quadros a cada 3 s; italiano/idioma sem espanhol; preço/CTA/prova social conforme a oferta (ex.: «+35.000» só depois que a pessoa liberar para o idioma).

## 1. Erros reais e como evitar (16/11/2026)
- Prompt do GPT citando imagens não anexadas → cláusula de anexos depende da contagem real.
- Texto do idioma antigo vazando (título de nicho, ✓ em página) → bloco EXTRA no prompt + zoom 1:1 de toda imagem.
- Perfis de GPT deslogados → clonar de um perfil logado (rsync) em vez de refazer login; um perfil por vez.
- Modo Agente ligado no Flow → desligar na caixa de comando; 2 `UI_NOT_FOUND`/Timeout seguidos = parar e ver o print, não repetir.
- Mexer na ordem das contas Google do navegador muda o `/u/N`: reconferir e-mail e saldo antes de cada lote; saldo por conta lido no menu da foto da conta.
- Clipes na conta sem PLUS saem só 720p; pessoa aceitou. Clipes com a mesma imagem de partida (T4C/T4D/T4F) confundem o casamento automático 720↔1080: casar por duração/áudio.
- Falta de Pillow/numpy na máquina → ambiente virtual temporário (`python3 -m venv`), não instalar global.
- Script em segundo plano: `setsid` + log; **nunca** `pkill -f` com texto que está no próprio comando (mata o shell); matar por PID.
- Trocar de pessoa no KikiVoice exige botão `Usar` do cartão da amostra; amostra vale 24 h.
- Texto do alinhador: número («35.000») vai por extenso no idioma (`num2words`), sem isso o karaokê desalinha.
