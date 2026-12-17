> **🔒 ORDEM DOS GERADORES DE CLIPE (Lua, 08/12/2026): 1º MUSE (`_skills/muse-video/SKILL.md`), depois o resto.** Para vídeo imagem→clipe o Muse é a primeira opção; KIE e Flow viram reserva (Flow continua para take do entregável com texto miúdo). O restante deste arquivo descreve as reservas.
> **Atualização (Lua, 10/12/2026): para IMAGEM o KIE continua o padrão (este arquivo vale). Para VÍDEO/CLIPE o padrão agora é o Muse (`muse-video`); as partes de vídeo deste arquivo (Omni Flash, Grok, preços por segundo) valem só como reserva.**

# GERADOR KIE — imagem e vídeo por API (CLI) · decidido pela pessoa em 03/12/2026

**Fonte única** dos modelos, parâmetros e preços do KIE (kie.ai). Skills `criativo`, `ctv-imagem`, `ctv-video` e `low-entregavel` apontam para cá.
**Atualizar sempre:** antes de gerar uma leva, rode `kie-cli.mjs list --q "<modelo>"` e `kie-cli.mjs price "<modelo>"`; se o modelo, o id ou o preço mudou, **corrija este arquivo na hora**.

## Ordem de gerador (regra de 03/12/2026)
1. **KIE com o CLI (este arquivo) é o PADRÃO para criativo-imagem e criativo-vídeo (regra de 04/12/2026). EXCEÇÃO (regra de 06/12/2026): ENTREGÁVEL em imagem com referência sai pelo GPT Playwright**; no KIE só se a pessoa pedir, avisando custo/erros, e então `gpt-image-2-5-flare-image-to-image` 2K (10 cr), nunca `gpt-image-2`. Ver `low-entregavel/SKILL.md`. o plano de custo/tempo/prancha de `PLANO-E-PRANCHA-KIE.md` vale para tudo.
2. Só se o KIE **não tiver o modelo** ou falhar, e **avisando a pessoa antes**, a reserva: o mais barato: **GPT via Playwright** (`gpt-imagem-playwright`, imagem) e **Flow** (`flow-mcp`, vídeo).

## Modelo por tipo de peça (regra de 03/12/2026)
| Peça | Modelo (id) | Resolução | Observação |
|---|---|---|---|
| **Criativo — imagem** (anúncio, cena, tela) | **GPT Image 2** (`gpt-image-2-image-to-image` com referência; `gpt-image-2-text-to-image` sem). **Padrão fixado pela pessoa em 04/12/2026** depois do teste do CTV 21 ES (texto das páginas legível a 1K, 6 cr). O 2.5 Flare foi o padrão até 04/12 e ficou como reserva | **sempre 1K** | referência em `input_urls` (até 16) |
| **Entregável** (página A4, mapa mental, folha de imprimir) | GPT Image 2 (`gpt-image-2-image-to-image`) | **sempre 2K; 4K só em página densa de texto; nunca 1K** | opção **em teste**; padrão segue GPT Playwright até a pessoa aprovar. Ver § Tamanho para impressão A4 |
| **Criativo — vídeo / cena** | **Gemini Omni Flash 1.2 (`google/gemini-omni-flash-1-2`, `first_frame_url`, `aspect_ratio` 9:16, `resolution` 720p, `duration` 3–15; 9 cr/s ≈ US$ 0,045/s) = PADRÃO desde 06/12/2026 (Lua).** Reserva: Grok Imagine Video 1.5 (`grok-imagine-video-1-5-preview`). Ritmo de fala, janela e corte do final: `PROCESSO-KIE-VIDEO-FALADO.md` § «Ritmo de fala POR MODELO». Script: `_lote-pt/kie-omni-pt.py` (modelo para copiar). Tabela do Grok, que segue como reserva: | **sempre 720p** (a API usa 480p se não mandar) | **duração = tempo que a cena fica na tela (regra de 04/12/2026)**: o KIE cobra **por segundo** (720p: tabela 4,5 cr/s, **cobrado de fato ~5,5 cr/s = US$ 0,0275/s**, medido em 8 clipes em 04/12/2026), aceita `"duration"` de 1 a 15 e **não tem o teto de 8 s do Flow**; ver `PLANO-E-PRANCHA-KIE.md` § 4. Imagem inicial em `first_frame_url`; também `image_urls` citadas no prompt como `@image1`. **Só depois do storyboard aprovado** (ver abaixo) |
| **Coisa mais fácil** (fundo de tela, peça simples sem texto crítico) | Flux 3 Klein (`flux-3/klein-edit-image` com referência, até 10 em `image_urls`; `flux-3/klein-text-to-image` sem). 1K US$ 0,008 · 2K US$ 0,0125 · 4K US$ 0,0325 | 2K para wallpaper 9:16 | **teste com 1 peça antes de qualquer lote.** Aceita `width`+`height` em pixel (256–4096) além de `aspect_ratio`; mandar `"enhance_prompt":false` para ele não reescrever o prompt. **Testado em 04/12/2026 com o fundo de tela #3 (roda dos nicho, ref. AR 1080×1920): 2,5 créditos, saiu 1536×2736. Layout, cores e ornamentos fiéis à referência, mas o TEXTO saiu errado** («Rueda del Sue», «Maboa», «Imhalc», «Beltare», «(22 di)»). **Usar só em peça SEM texto legível** (fundo liso, ornamento, cena); peça com texto/acento/data vai no GPT Image. Na 1ª tentativa deu 401 «not authorized» e na 2ª funcionou: se der 401, tentar de novo. O `--max-credits` falha neste modelo (sem preço verificado no catálogo): rodar sem a flag, com o custo dito antes |

## Processo obrigatório antes de gerar (regra de 03/12/2026)
> **Regra de 04/12/2026, vale acima dos itens abaixo: `PLANO-E-PRANCHA-KIE.md`** (plano com custo/tempo antes de gerar; imagens juntas na folha de contato antes de qualquer vídeo; storyboard por criativo com «VAI GERAR» / «JÁ EXISTE, NÃO REGENERA» / «MOTION»; script `scripts/storyboard-kie.py`). Os itens 1 a 3 abaixo são o resumo antigo.
1. **Referência visual aprovada primeiro, quando for o caso.** Antes de um lote, gerar **1 peça de teste** com a referência visual e mostrar à pessoa; só gerar o lote depois do «aprovado». Modelo novo ou peça nova sempre precisa desse teste.
2. **Dizer o custo e o tempo ANTES de começar — SEMPRE, em todo lote de entregável E de criativo (regra de 04/12/2026), mesmo que o gerador do dia seja o GPT Playwright/Flow (aí mostrar o preço que seria no KIE ao lado, para ela comparar)**, e esperar o sinal: nº de peças × créditos por peça = créditos e US$, saldo atual (`balance`), tempo estimado (imagem ≈ 4 min por peça em fila; vídeo: medir no 1º clipe), modelo e resolução. Depois do lote, registrar o gasto real.
3. **Vídeo: storyboard em imagem ANTES de gerar o vídeo.** Gerar com GPT Image 2 (1K) **uma imagem por take** da cena (ex.: a mulher da cena), **take 1 = abertura com o tema/gancho, take 2 = a sequência**, e montar **as imagens lado a lado numa prancha só** (um take ao lado do outro, com o número do take e a fala embaixo), para a pessoa ver o criativo inteiro de uma vez. Só vídeo depois da prancha aprovada. Cada imagem aprovada vira o `first_frame_url` do seu take.

## Tamanho para impressão A4 (medido em 03/12/2026, proporção 3:4)
| Resolução | Pixels | Qualidade impressa em A4 (11,69 pol de altura) | Créditos |
|---|---|---|---|
| 1K | 880×1184 | ~100 dpi: **borrado, não usar em página impressa** | 6 |
| **2K** | 1536×2048 (medido 04/12 em 6 páginas; no teste de 03/12 saiu 1776×2368) | **~175–200 dpi: bom, padrão do entregável** | 10 |
| 4K | ~3552×4736 (estimado, não medido) | ~300 dpi: ideal para página densa (mapa mental, tabela pequena) | 16 |
- Referência: 150 dpi já imprime bem; 300 dpi é o ideal. O 1K só vale para criativo de tela/anúncio e fundo de tela.
- Proporção: o A4 (1:1,414) não existe no KIE. Mais perto: `2:3` (6% mais alta que o A4) e `3:4` (6% mais larga). Qualquer uma imprime em A4 ajustada à página, com uma sobra de ~6% nas laterais ou em cima/baixo; o prompt deve pedir A4 e margem de segurança.
- Fundo de tela é o que menos importa: 9:16 em 1K já serve.

## Preço verificado no catálogo (03/12/2026; 1 crédito ≈ US$ 0,005; tarefa que falha não gasta crédito)
- GPT Image 2 (e 2.5 Flare), por imagem: 1K = 6 créditos (US$ 0,03) · 2K = 10 (US$ 0,05) · 4K = 16 (US$ 0,08).
- Grok Imagine Video 1.5: **preço não confirmado** (o comando `price` não devolveu linha em 03/12). Conferir com `kie-cli.mjs price "grok imagine"` antes da leva e registrar aqui.

## Como usar (CLI)
- Instalado global em 03/12/2026 (`npx skills add https://kie.ai -g`). CLI: `node ~/.agents/skills/kie-models/scripts/kie-cli.mjs <comando>`; comandos: `list`, `price`, `balance`, `doc <modelo>`, `run <modelo> --input '{...}' [--max-credits N] [--out arq]`, `status <task_id>`.
- Chave: variável `KIE_API_KEY` em `<COFRE-DE-CREDENCIAIS>` (`set -a; source <COFRE-DE-CREDENCIAIS>; set +a`). Nunca escrever o valor em arquivo de projeto, skill ou chat.
- **Sempre `--max-credits`** (imagem 1K: 8; vídeo: o teto do catálogo) e `balance` antes de uma leva.
- Erro `429 call frequency too high` = esperar alguns segundos e repetir; não paralelizar além disso.
- **Nunca gerar em dobro (regra de 13/12/2026).** Erro ou timeout NÃO prova que não gerou/cobrou: conferir `balance` antes e depois e a lista/saída antes do retry; só repetir se o saldo não caiu e o arquivo não existe. **Não disparar 2 clipes ao mesmo tempo:** no UK, 2 Omni em paralelo deram `402 Credits insufficient` na 2ª (o desconto da 1ª ainda não tinha entrado); rodar um por vez. Omni `generate task timeout` não cobra (saldo igual): no ct33 UK falhou 4× com 7 s e saiu com 8 s; ao falhar, variar a duração (+1 s) antes de desistir. Voz do Kiki: `ctv-edicao/references/VOZ-CLONAGEM.md` § NUNCA GERAR EM DOBRO.
- **Referência = URL, não arquivo.** Subir antes: `POST https://kieai.redpandaai.co/api/file-base64-upload` (Bearer `KIE_API_KEY`; JSON `{"base64Data":"data:image/png;base64,...","uploadPath":"images/user-uploads","fileName":"x.png"}`; até 10 MB) e usar o `downloadUrl` devolvido em `input_urls`/`first_frame_url`. É CDN temporária de terceiro: só subir arte nossa, nunca dado pessoal.
- Campo certo da referência no GPT Image é `input_urls`; `image_urls` devolve imagem mas **ignora a referência**.
- O CLI não tem proporção A4: `aspect_ratio` aceita 1:1, 3:2, 2:3, 4:3, 3:4, 5:4, 4:5, 16:9, 9:16 etc.

## Teste do entregável (03/12/2026) — resultado parcial
Uma página (`norte-cal-02`, calendário de fevereiro, Oferta Exemplo E) com a referência de janeiro, `gpt-image-2` image-to-image, 3:4, 2K: **aceitou a referência**, saiu em 1776×2368, ~4 min, 10 créditos. Texto e layout bons; **deslize de acento** ("Énergías" no título do painel, deveria ser "Energías") — o mesmo tipo de erro do GPT no chat, então a revisão ortográfica continua obrigatória. Falta testar 2.5 em 1K, vários meses em sequência e o A4 (sem proporção A4 no CLI).

## Catálogo comparado (preço do catálogo em 03–04/12/2026; conferir com `price` antes de usar)
| Modelo | Tamanho | Por imagem | Quando |
|---|---|---|---|
| **GPT Image 2** (padrão de criativo em 1K) / 2.5 Flare (reserva) | 1K · 2K · 4K | US$ 0,03 · 0,05 · 0,08 | padrão: texto, acento, referência |
| GPT Image 1.5 | medium · high | US$ 0,02 · 0,11 | **não usar**: só 1:1, 2:3, 3:2 (sem 4:5, 3:4, 9:16) e sem campo de resolução |
| Flux 3 Klein | 1K · 2K · 4K | US$ 0,008 · 0,0125 · 0,0325 | só peça sem texto legível |
| Nano Banana 2 | 1K · 2K · 4K | US$ 0,04 · 0,06 · 0,09 | não testado |
| Nano Banana edit (image-to-image) | — | US$ 0,02 | não testado |
| Flux 2 Flex (image-to-image) | 1K · 2K | US$ 0,07 · 0,12 | mais caro que o GPT Image 2: não vale |
| Qwen z-image (text-to-image) | — | US$ 0,004 | só texto, sem referência; não testado |
- **Várias referências:** GPT Image aceita até 16 em `input_urls` (Flux 3 Klein até 10 em `image_urls`). No prompt, dizer o papel de cada uma («a 1ª imagem é o layout, a 2ª é o personagem»). Só testado com 1 referência.
- **Tempo medido:** GPT Image 2, uma página 2K ≈ 4 min por chamada; Flux 3 Klein ≈ menos de 1 min. Medir o vídeo no 1º clipe.
- **Não testado (conferir antes de depender):** Grok Imagine Video 1.5 com **fala/lip-sync**. A abertura de expert que FALA o gancho continua pelo Flow até o Grok provar que faz fala sincronizada.
- **Pastas:** ofertas da <ORGANIZAÇÃO> moram em `OFERTAS-<ORGANIZAÇÃO>-NÃO-APAGUE/<slug>/` desde 04/12/2026; scripts antigos que citam `OFERTAS/<slug>` precisam do caminho novo.
- **Prompt de texto na imagem (regra de 04/12/2026):** idioma/variante dito de forma afirmativa no começo, cada texto exato entre aspas, só a forma certa (nunca «escreva X, não use Y»). Vale para qualquer gerador. Regra completa: `low-entregavel/SKILL.md`.

## Lições do 1º entregável gerado no KIE (Oferta Exemplo E, 04/12/2026)
- **Funciona para página A4 de texto denso:** 7 peças (agendas, bônus, capa) com texto e acento certos; `GPT Image 2` image-to-image, referência única em `input_urls`. Custo real 10 créditos (US$ 0,05) por peça em 2K, **menos de 4 min por peça**, 4 em paralelo sem `429`.
- **Tamanhos medidos (2K):** 3:4 → 1536×2048 · 9:16 → 1440×2560 (fundo de tela passa dos 1080×1920; o GPT no navegador entregou 941×1672, abaixo do pedido) · 1:1 → 2048×2048. 
- **Chave do KIE (erro 10/12/2026, `KeyError: 'KIE_API_KEY'`):** cada chamada de Bash é um shell novo, então a chave não fica entre comandos. Carregar na MESMA linha do runner: `set -a; source <COFRE-DE-CREDENCIAIS>; set +a; python3 -I kie-gerar.py ...`.
- **Runner pronto:** `_skills/criativo/scripts/kie-gerar.py <prompt.txt> <ref> <saida.png> <3:4|9:16|1:1> <1K|2K|4K> <max-creditos>` (lê `KIE_API_KEY` do ambiente, sobe a referência, roda `gpt-image-2-image-to-image` com `--max-credits`, tira do prompt a linha `IMAGE SIZE:` porque o tamanho vai pelo parâmetro). Rodar com `setsid nohup ... &` para a fila sobreviver; a geração roda no KIE mesmo se a sessão cair (só o download depende da máquina ligada).
- **Palavra de layout vaza para a imagem.** Marcador do texto de origem («Recuadro», «(casillas)», «(tres líneas cortas)») impresso como conteúdo. Reescrever a linha só com o texto final e pôr a instrução de layout numa frase à parte (ver regra do texto exato em `low-entregavel`).
- **Voseo/erro pode voltar mesmo com «tú» no prompt** (`tenés` no título de uma página): conferir cada página e refazer só a que falhou, **sem** acrescentar «nunca use X» ao prompt.
- **Capa/arte com fundo recortável:** pedir fundo magenta chapado e recortar com `_skills/low-entregavel/scripts/recortar-magenta.py`; para qualquer 1:1 a 2K saem 2048×2048.
- **Armadilha de shell:** `for p in $lista` não separa palavras em zsh; use array ou `${=lista}` (um lote inteiro rodou como 1 item).

## Take de entregável derivado de outra oferta (ES a partir do AR, 04/12/2026)
- **Receita da imagem inicial:** `kie-gerar.py prompt.txt "<take-da-oferta-mae.png>,<pagina-nossa.png>[,<outra.png>]" saida.png 9:16 2K 12` (várias referências separadas por vírgula, 10 créditos). O prompt abre com «mantém a 1ª imagem exatamente: mesma mesa, objetos, mãos, luz, enquadramento» e diz **só o que muda**: «a página impressa é exatamente a 2ª imagem anexada (mês X, em espanhol)» / «a capa diz exatamente '...' e a fita '...'». Funcionou em 9 de 9 takes de material (calendário, agenda, capa, duas pranchetas), com a página real do entregável legível.
- **Quais takes reaproveitar:** os de **material** (sem pessoa) da oferta-mãe; take com pessoa só se a expert da nova oferta já existe. Sem referência a país/hemisfério na capa («Rueda del Sur»).
- **Duração:** entregável 4 a 6 s (padrão 5 s), ver `PLANO-E-PRANCHA-KIE.md` § 4; para saber o uso real dos takes da oferta-mãe: `scripts/medir-uso-takes.py <pasta-criativos>`.
- **Loop de página (hero/mid-pitch)** sai da montagem desses takes (ffmpeg, 0 crédito), nunca de geração própria.
- **Mostrar à pessoa:** folha de contato e storyboard com `xdg-open` (ela não vê o que só aparece na minha ferramenta) + caminho do arquivo.

## Voz (ElevenLabs no KIE, 04/12/2026)
TTS ElevenLabs está no KIE (v4 11,2 cr/1000 car.; v4-turbo 5,6; multilingual v2 12; turbo 2.5 6; dialogue v3 14). Em teste no lugar do KikiVoice: `ctv-edicao/references/VOZ-ELEVENLABS.md`.


## Lição CTV 21 ES (04/12/2026): imagem com pessoa segurando caderno aberto
- `criativo` 1K deixou as páginas ilegíveis; **2K (`kie-gerar.py ... 2K 12 entregavel`, 10 créditos) deixou calendário e agenda legíveis.** Imagem que mostra página/texto legível = 2K. **(Superado em 04/12/2026, mais tarde no mesmo dia: o GPT Image 2 em 1K, 6 cr, deu texto legível com o prompt descrito; ver Rodada 2.)**
- 4 referências (composição, rosto, 2 páginas) funcionaram em 2K quando o prompt trouxe o **mapa de mãos mão por mão**; sem ele o modelo inventou a mão de baixo. Regra e molde: `MAOS-E-REFERENCIA-EM-OUTRO-IDIOMA.md`.
- Quadro-mãe com páginas em outro idioma anexado como composição faz layout e dias vazarem (calendário de 6 semanas, dias «33»/«39»): ver § 2 do mesmo arquivo.
- **Teste aprovado (04/12/2026): imagem com pessoa e caderno aberto = prompt que descreve a cena, a espiral e o mapa de mãos, anexando só rosto + páginas; padrão final: GPT Image 2 em 1K (6 cr).** Espiral sempre descrita (meio em dupla, direita em página única).

## Comparativo de modelos de imagem, mesmo prompt e mesmas 3 referências (CTV 21 ES, 04/12/2026)
Pasta com as 4 saídas, folha de comparação e script: `Oferta Exemplo E/criativos/CTV-21-ugc-chegou-o-momento-es/intermediarios/comparar-modelos/` (`comparar.py`, caminhos por argumento).
- **O catálogo já tem GPT Image 2.6** (`gpt-image-2-6/flare-image-to-image`, `sunburst-`, `economy-`). O 2.6 Flare tem o campo **`quality`** (`low|medium|high|xhigh|max|auto`, padrão `medium`); o `kie-gerar.py` usa o 2.5 Flare sem esse campo. Preço do Flare/Sunburst é por token (5400 créditos por milhão de tokens de saída); o `--max-credits` do CLI bloqueia se o teto do catálogo passar do limite (foi preciso `5400` para liberar; o custo real de 1 imagem 1K high foi ~18 créditos).
- **Resultado (texto das páginas, calendário, espiral, mãos, rosto da expert):** 1º **GPT Image 2.6 Flare, 1K, quality high** (~18 cr, texto e painéis legíveis, rosto fiel) · 2º GPT Image 2 em 2K (10 cr, já usado, legível) · 3º GPT Image 2.6 Economy 1K (~11 cr, painel lateral cortado/borrado) · 4º Seedream 5.5 2K (~17 cr, texto legível mas rosto e cabelo diferentes da expert) · **Nano Banana edit reprovado** (~10 cr, páginas misturadas e texto sem sentido).
- Custos medidos por diferença de saldo; outra sessão pode usar a mesma chave, então podem vir inflados. Preço de catálogo para conferir: Seedream 5.5 i2i 1K 3,6 · 2K 6,3 · 3K 14,2 cr; nano banana edit 4 cr; economy 1K 5 cr.
- **Rodada 2 (04/12/2026, mesmo prompt, 3 referências):** **GPT Image 2 em 1K (`gpt-image-2-image-to-image`, `resolution: "1K"`, 6 cr, US$ 0,03, 768×1344, ~3,5 min)** saiu com o texto das duas páginas legível, calendário certo, espiral única no centro, uma mão (com 2 anéis dourados inventados); melhor relação qualidade/preço do teste, igual ou melhor que o 2K e o 2.6 Flare `high` em texto. **Nano Banana 2.1 em 2K (`nano-banana-2-1`, campo `image_input`, 6 cr, US$ 0,03, 1536×2752, ~4 min)** saiu com texto deformado nas duas páginas e na faixa («Que mie pasos…», «Bi deseo para nocoa»): reprovado para peça com texto. Amostra de 1 imagem por modelo; o `kie-gerar.py` ainda restringe `entregavel` a 2K/4K e `criativo` ao 2.5 Flare 1K: avaliar um tipo novo `gpt-image-2` 1K antes de usar em lote.

## Teste do entregável PT (agenda de abril, 06/12/2026): modelos do KIE comparados com o ChatGPT
Mesma página da ES de ref e mesmo prompt longo. `gpt-image-2` (10 cr): 4 rótulos em espanhol. `nano-banana-2` 2K (12 cr, pedido simples): «Preguntas» + 2 palavras. **`gpt-image-2-5-flare-image-to-image` 2K (10 cr, 1776×2368): rótulos certos; erra o í de «saíres», deixa resíduo de letras, não redesenha ícones.** ChatGPT (GPT Playwright, 0 cr): rótulos certos, ícones redesenhados, 2 acentos errados, 1055×1491. `*-text-to-image` não recebem referência. Entregável fica no GPT Playwright; KIE = flare 2.5.

## ⛔ Grok vídeo: SEMPRE 720p; nenhuma geração sem a autorização da pessoa (regra de 06/12/2026)
- **Vídeo (Grok Imagine Video 1.5 image-to-video) é SEMPRE 720p.** Nunca 1080p, nunca 480p, a menos que a pessoa peça 1080p com todas as letras. O KIE também recusa 1080p em imagem→vídeo («1080p is only supported for text-to-video…»), então teste de 1080p é crédito e tempo jogados fora.
- **Nada é gerado sem a pessoa mandar**: nem imagem, nem clipe, nem «teste rápido», nem comparação de resolução/modelo para «entender um problema». Pergunta de diagnóstico («o que houve?») se responde olhando os arquivos que já existem. Qualquer geração nova: dizer custo e tempo e esperar o «pode».
- Texto pequeno de página some no clipe do Grok (o modelo refaz cada quadro): isso é limitação conhecida, não motivo para subir a resolução. Soluções (cortar no começo do clipe, colar o still por cima das páginas) são decisão dela.

## ✅ ATUALIZAÇÃO (Lua, 12/12/2026): clipe de take do entregável = KIE (Gemini Omni Flash 1.2, 720p, 5–7 s, câmera travada) — substitui «Flow» abaixo
Testado no UK (takes 1, 3, 4, 9, 12, 14): enquadramento e texto das páginas ficam intactos. **Divisão de gerador de vídeo da Lua:** KIE só para **take do entregável** (material em mesa / expert segurando o material, mudo); **todo o resto de criativo = Muse** (`muse-video`). Muse NÃO serve para take de material (zoom + redesenha texto miúdo). Script: `scripts/kie-omni-take.py`. Flow vira reserva se o KIE falhar. O texto antigo abaixo fica só como histórico.

## ⛔ Take do entregável = Flow 720p, 5 a 7 s (Lua, 06/12/2026)
**Take do entregável (material em mesa, expert segurando o material, tela do painel) = SEMPRE Flow em 720p, de 5 a 7 s, nunca Grok/KIE (Lua, 06/12/2026).** São poucos takes e o nível de detalhe do material (texto miúdo das páginas) é alto: o Grok deforma o texto no movimento (medido em 06/12/2026 nos takes 9, 10, 11 e 13 da Oferta Exemplo E), o Flow segura. Duração do take: 5 a 7 s (a cena só mostra o material e a mão; sem fala, sem respiro de fala). Gera em 720p e baixa o «720p Tamanho original» sem upscale (`flow-mcp`). Imagem inicial aprovada antes (GPT, grade vista pela pessoa), um projeto novo do Flow por clipe, prévia sem `send` antes de gastar crédito, conferir o 1º quadro × imagem inicial e 3 quadros (início/meio/fim) com o texto das páginas legível. O Grok/KIE segue valendo só para o que NÃO é take do entregável (imagem animada, cena simples sem texto crítico). **Take com MUITO TEXTO (página densa: agenda, calendário, qualquer página com texto miúdo) — câmera 100% parada (Lua, 06/12/2026):** a cena acontece normal (a mão aponta, desliza e pousa, a chama da vela tremula), mas a câmera fica fixa como num tripé, com o enquadramento idêntico ao da imagem inicial do 1º ao último quadro. Sem push-in, sem zoom, sem pan, sem travelling, sem inclinar: qualquer movimento de câmera faz o modelo redesenhar a página e deformar o texto. No prompt escrever de forma afirmativa: `The camera is completely locked off on a tripod, the framing stays identical to the start image from the first frame to the last; only the hand and the candle flame move.` Erro real 06/12/2026 (Oferta Exemplo E, takes 11 e 13): o prompt pedia «very slow subtle push-in» e o texto saiu pior.


## Clipe de vídeo pelo KIE: script único (12/12/2026)
`scripts/kie-omni-take.py <prompt> <imagem> <saida.mp4> [dur]` = Gemini Omni Flash 1.2, 720p, 9:16. Upload nomeado pelo hash da imagem (dois clipes em paralelo nunca trocam de imagem) e checagem do 1º frame × imagem de origem. Não subir imagem à mão com nome fixo.
