# GERADOR KIE — imagem e vídeo por API (CLI) · decidido pela pessoa em 03/12/2026

**Fonte única** dos modelos, parâmetros e preços do KIE (kie.ai). Skills `criativo`, `ctv-imagem`, `ctv-video` e `low-entregavel` apontam para cá.
**Atualizar sempre:** antes de gerar uma leva, rode `kie-cli.mjs list --q "<modelo>"` e `kie-cli.mjs price "<modelo>"`; se o modelo, o id ou o preço mudou, **corrija este arquivo na hora**.

## Ordem de gerador (regra de 03/12/2026)
1. **KIE com o CLI** (este arquivo).
2. Depois, o mais barato: **GPT via Playwright** (`gpt-imagem-playwright`, imagem) e **Flow** (`flow-mcp`, vídeo).

## Modelo por tipo de peça (regra de 03/12/2026)
| Peça | Modelo (id) | Resolução | Observação |
|---|---|---|---|
| **Criativo — imagem** (anúncio, cena, tela) | GPT Image 2.5 (`gpt-image-2-5-flare-image-to-image` com referência; `-text-to-image` sem). `sunburst` é a variante irmã, mesmo preço; Flare é o padrão | **sempre 1K** | referência em `input_urls` (até 16) |
| **Entregável** (página A4, mapa mental, folha de imprimir) | GPT Image 2 (`gpt-image-2-image-to-image`) | **sempre 2K; 4K só em página densa de texto; nunca 1K** | opção **em teste**; padrão segue GPT Playwright até a pessoa aprovar. Ver § Tamanho para impressão A4 |
| **Criativo — vídeo / cena** | Grok Imagine Video 1.5 Image-to-Video (`grok-imagine-video-1-5-preview`) | **sempre 720p** (a API usa 480p se não mandar) | **take de cena = no máximo 8 s** (`"duration":8`; aceita 1–15, padrão 8). Imagem inicial em `first_frame_url`; também `image_urls` citadas no prompt como `@image1`. **Só depois do storyboard aprovado** (ver abaixo) |
| **Coisa mais fácil** (fundo de tela, peça simples sem texto crítico) | Flux 3 Klein (`flux-3/klein-edit-image` com referência, até 10 em `image_urls`; `flux-3/klein-text-to-image` sem). 1K US$ 0,008 · 2K US$ 0,0125 · 4K US$ 0,0325 | 2K para wallpaper 9:16 | **teste com 1 peça antes de qualquer lote.** Aceita `width`+`height` em pixel (256–4096) além de `aspect_ratio`; mandar `"enhance_prompt":false` para ele não reescrever o prompt. **Em 03/12/2026 a chave atual deu 401 «not authorized to use this model»** e o `--max-credits` também falha (preço não verificado no catálogo): conferir/liberar o modelo no painel do KIE antes de usar |

## Processo obrigatório antes de gerar (regra de 03/12/2026)
1. **Referência visual aprovada primeiro, quando for o caso.** Antes de um lote, gerar **1 peça de teste** com a referência visual e mostrar à pessoa; só gerar o lote depois do «aprovado». Modelo novo ou peça nova sempre precisa desse teste.
2. **Dizer o custo e o tempo ANTES de começar**, e esperar o sinal: nº de peças × créditos por peça = créditos e US$, saldo atual (`balance`), tempo estimado (imagem ≈ 4 min por peça em fila; vídeo: medir no 1º clipe), modelo e resolução. Depois do lote, registrar o gasto real.
3. **Vídeo: storyboard em imagem ANTES de gerar o vídeo.** Gerar com GPT Image 2.5 (1K) **uma imagem por take** da cena (ex.: a mulher da cena), **take 1 = abertura com o tema/gancho, take 2 = a sequência**, e montar **as imagens lado a lado numa prancha só** (um take ao lado do outro, com o número do take e a fala embaixo), para a pessoa ver o criativo inteiro de uma vez. Só vídeo depois da prancha aprovada. Cada imagem aprovada vira o `first_frame_url` do seu take.

## Tamanho para impressão A4 (medido em 03/12/2026, proporção 3:4)
| Resolução | Pixels | Qualidade impressa em A4 (11,69 pol de altura) | Créditos |
|---|---|---|---|
| 1K | 880×1184 | ~100 dpi: **borrado, não usar em página impressa** | 6 |
| **2K** | 1776×2368 | **~200 dpi: bom, padrão do entregável** | 10 |
| 4K | ~3552×4736 (estimado, não medido) | ~300 dpi: ideal para página densa (mapa mental, tabela pequena) | 16 |
- Referência: 150 dpi já imprime bem; 300 dpi é o ideal. O 1K só vale para criativo de tela/anúncio e fundo de tela.
- Proporção: o A4 (1:1,414) não existe no KIE. Mais perto: `2:3` (6% mais alta que o A4) e `3:4` (6% mais larga). Qualquer uma imprime em A4 ajustada à página, com uma sobra de ~6% nas laterais ou em cima/baixo; o prompt deve pedir A4 e margem de segurança.
- Fundo de tela é o que menos importa: 9:16 em 1K já serve.

## Preço verificado no catálogo (03/12/2026; 1 crédito ≈ US$ 0,005; tarefa que falha não gasta crédito)
- GPT Image 2 e 2.5, por imagem: 1K = 6 créditos (US$ 0,03) · 2K = 10 (US$ 0,05) · 4K = 16 (US$ 0,08).
- Grok Imagine Video 1.5: **preço não confirmado** (o comando `price` não devolveu linha em 03/12). Conferir com `kie-cli.mjs price "grok imagine"` antes da leva e registrar aqui.

## Como usar (CLI)
- Instalado global em 03/12/2026 (`npx skills add https://kie.ai -g`). CLI: `node ~/.agents/skills/kie-models/scripts/kie-cli.mjs <comando>`; comandos: `list`, `price`, `balance`, `doc <modelo>`, `run <modelo> --input '{...}' [--max-credits N] [--out arq]`, `status <task_id>`.
- Chave: variável `KIE_API_KEY` em `<COFRE-DE-CREDENCIAIS>` (`set -a; source <COFRE-DE-CREDENCIAIS>; set +a`). Nunca escrever o valor em arquivo de projeto, skill ou chat.
- **Sempre `--max-credits`** (imagem 1K: 8; vídeo: o teto do catálogo) e `balance` antes de uma leva.
- Erro `429 call frequency too high` = esperar alguns segundos e repetir; não paralelizar além disso.
- **Referência = URL, não arquivo.** Subir antes: `POST https://kieai.redpandaai.co/api/file-base64-upload` (Bearer `KIE_API_KEY`; JSON `{"base64Data":"data:image/png;base64,...","uploadPath":"images/user-uploads","fileName":"x.png"}`; até 10 MB) e usar o `downloadUrl` devolvido em `input_urls`/`first_frame_url`. É CDN temporária de terceiro: só subir arte nossa, nunca dado pessoal.
- Campo certo da referência no GPT Image é `input_urls`; `image_urls` devolve imagem mas **ignora a referência**.
- O CLI não tem proporção A4: `aspect_ratio` aceita 1:1, 3:2, 2:3, 4:3, 3:4, 5:4, 4:5, 16:9, 9:16 etc.

## Teste do entregável (03/12/2026) — resultado parcial
Uma página (`norte-cal-02`, calendário de fevereiro, Oferta Exemplo E) com a referência de janeiro, `gpt-image-2` image-to-image, 3:4, 2K: **aceitou a referência**, saiu em 1776×2368, ~4 min, 10 créditos. Texto e layout bons; **deslize de acento** ("Énergías" no título do painel, deveria ser "Energías") — o mesmo tipo de erro do GPT no chat, então a revisão ortográfica continua obrigatória. Falta testar 2.5 em 1K, vários meses em sequência e o A4 (sem proporção A4 no CLI).
