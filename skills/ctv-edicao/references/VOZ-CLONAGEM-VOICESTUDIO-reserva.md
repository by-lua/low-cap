> **REBAIXADO em 13/11/2026 — não é mais o caminho principal.** Roda em CPU (RTF ~17, ~15 min por voz), trava o Overclock e a máquina da pessoa; só serve de reserva
> (à noite, sem uso do PC). Principal = KikiVoice: `VOZ-CLONAGEM.md`. Fatos de licença/API abaixo seguem valendo.

# Voz: clonar a voz do Flow com o VoiceStudio (aprendido em 12-13/11/2026)

## Regra
Cada vídeo usa UMA voz do começo ao fim. A voz é a do clipe de abertura gerado no Flow (a pessoa falando o gancho): clonar essa voz e narrar o resto do roteiro com ela. **Uma voz de homem e uma de mulher por leva**: todo criativo de homem usa a mesma voz de homem (inclusive os que começam sem rosto, só mãos, e as histórias); todo de mulher usa a mesma de mulher. O Flow inventa uma voz diferente por clipe: a pessoa OUVE as candidatas (`criativos/VOZES/<abertura>-voz.wav`, `ffmpeg -vn -ac 1 -ar 24000`) e escolhe qual vira a oficial de cada gênero. Amostra limpa e curta (5-10 s), sem música. Aberturas do Flow podem trazer sílaba solta no fim ("Yabelia"): cortar na edição.

## Ferramenta: VoiceStudio (local, grátis)
- AppImage `~/Applications/VoiceStudio/VoiceStudio-*-linux-x64.AppImage`. Subir com `--remote-debugging-port=9401` para dirigir a tela com `agent-browser --session vs --cdp 9401 …`.
- 1º uso: tela "Instalar ambiente local" (≈9 GB: Python, PyTorch, uv; leva alguns minutos; tem ≥10 GB livres). Depois o motor sobe sozinho.
- **API local `http://127.0.0.1:3900`** (OpenAPI em `/openapi.json`, `/docs`). Usar `python3 urllib` (o `curl` no shell é redirecionado pelo hook). Principais: `GET /setup/status`, `GET /models` (lista, tamanho, instalado), `POST /models/install {"repo_id": …}`, `GET /models/licenses/acceptance/<repo>` (categoria e aceite), `GET /engines/tts`, `POST/GET /profiles` (perfil de voz clonada; `PUT /profiles/{id}/audio` troca a amostra), `POST /generate` (gera fala), `POST /v1/audio/speech` (compatível OpenAI), `GET /history`, `GET /audio/{id}.ogg`.
- **LICENÇA — checar antes de gerar para anúncio:** `k2-fsa/OmniVoice` é **CC-BY-NC + Higgs Audio 2 + Meta Llama 3 = NÃO COMERCIAL** e exige aceite da pessoa; **não usar em criativo pago**. Comerciais (Apache-2.0, sem aceite): **CosyVoice 3** (`FunAudioLLM/Fun-CosyVoice3-0.5B-2512`, 9,8 GB, PyTorch CPU; versão GGUF `Lourdle/Fun-CosyVoice3-0.5B-2512-GGUF`, 0,9 GB) e **VoxCPM2** (`openbmb/VoxCPM2`, 5 GB, 30 idiomas, clonagem e design de voz). Nunca aceitar licença em nome da pessoa.
- Estado no lua-pc (13/11): ambiente instalado; CosyVoice 3 GGUF baixado, mas o runtime `audio.cpp` falhou no "device check" (Vulkan/AMD RX 6600) → plano B: VoxCPM2 ou CosyVoice 3 completo em CPU (28 núcleos, 31 GB RAM). Ainda NÃO clonou voz nenhuma; testar com a amostra escolhida e mostrar 2-3 frases à pessoa antes de narrar a leva.

## Fluxo
1. Pessoa escolhe a voz de homem e a de mulher entre as aberturas do Flow.
2. Criar perfil de voz (`POST /profiles` com a amostra) no motor comercial instalado.
3. Gerar a narração do roteiro (frases em espanhol rioplatense, voseo) e conferir: sotaque, gênero, naturalidade, sem robô.
4. Medir (`volumedetect`), mixar com a trilha (EDICAO-PADRAO § 6) e substituir o áudio do clipe só depois da abertura; abertura mantém a voz original do Flow.
5. Um arquivo de voz por leva em `criativos/VOZES/`; nunca dados da oferta dentro da skill.

## Antes de montar qualquer vídeo (regra de 13/11/2026)
Abrir a skill `criativo` (e `ctv-edicao`) ANTES de começar a montar: regras de abertura, takes, duração, voz única, fecho, prova social e QA moram lá.

## Quem clona voz (conferido em 13/11/2026)
| Ferramenta | Clona? | Notas |
|---|---|---|
| **VoiceStudio local + VoxCPM2** | SIM (testado) | Instalado e funcionando em CPU (28 núcleos): ~150-280 s para ~9 s de áudio; perfil `POST /profiles` com `ref_audio` + `ref_text` + `language=es`; motor ativo via `POST /engines/select {"family":"tts","backend_id":"voxcpm2"}` (o padrão do app vem como `omivoice`, NÃO comercial: trocar). Transcrição do teste saiu certa em espanhol. Licença Apache-2.0 (comercial). Lento para narração longa. |
| **Speechma** (speechma.com/voice-cloning) | SIM, grátis, **mas NÃO é automático** (anúncio diário + código de verificação digitado por pessoa; a pessoa rejeitou em 13/11: quer automático) | Amostra de 5-30 s, 10 idiomas incluindo espanhol, até 1.000 caracteres por geração, a página lista "Commercial use" e diz que o upload não fica guardado. Mais rápido que a CPU local; conferir os termos antes de usar em anúncio. |
| **LoveVoice** (lovevoice.ai) | Só TTS confirmado | ~300 vozes, 70+ idiomas, inclui "Spanish (Argentina)"; há menu "Voice cloning", mas a página que abri é o gerador de texto-fala comum; planos pagos têm uso comercial. Clonagem não verificada. |
| **MiniMax** (skill `minimax-tts`) | SIM via API (paga) | Amostra < 8 s (mp3/m4a/wav), voz temporária de 7 dias (vira fixa se usar no T2A), cobrança no 1º uso; espanhol e uso comercial a conferir nos termos. Não é o padrão. |
| **Hub/TTS** (`narracao-tts`) | NÃO | Só vozes prontas. |
| **OmniVoice (dentro do VoiceStudio)** | SIM, mas NÃO COMERCIAL | Não usar em anúncio. |
Perfis criados no VoiceStudio em 13/11: «Voz Mulher AR» (amostra = abertura do CT5) e «Voz Homem AR» (amostra = abertura do CT2). Teste em `criativos/VOZES/teste-clone/` + `OUVIR-CLONES.html`.

## Speechma — anúncio diário (regra de 13/11/2026)
- Na **primeira vez do dia** que se abre o Speechma é preciso abrir/liberar um **anúncio** (ad) para destravar o uso. Quem automatiza: subir o perfil (`browsers.sh speechma`, porta <PORTA>), abrir a página e **AVISAR A PESSOA para liberar o anúncio**; só depois do aviso de que liberou, usar a ferramenta (clonar, gerar, baixar). Nunca clicar no anúncio nem tentar contornar.
- Depois de liberado no dia, o mesmo perfil segue destravado; não precisa repetir.
- Clonagem: enviar amostra (5-30 s, `input[type=file]`), escolher Language = Spanish, texto até 1.000 caracteres, gerar e baixar; mostrar à pessoa antes de narrar a leva.

## Decisão de 13/11/2026: tem que ser AUTOMÁTICO (sem anúncio, sem código de verificação)
- Speechma e qualquer site com captcha/anúncio ficam fora da rotina. Automático = **VoiceStudio local (VoxCPM2)**: grátis, licença comercial, sem passo humano, roda em segundo plano (RTF ~17 em CPU: ~50 s de fala levam ~15 min por voz). Fila em lote, enquanto a edição segue.
- Alternativa rápida paga, só se a pessoa quiser e fornecer conta/chave: **ElevenLabs** (Starter ~US$5/mês, clone instantâneo, licença comercial, API) ou **fal.ai** pay-per-use (Zonos2 ~US$0,01/min, Lux TTS, Dia clone US$0,04/1.000 car., MiniMax clone US$1,5 por voz); conferir idioma espanhol e licença de cada modelo antes de usar. Nenhuma chave dessas existe hoje em `<COFRE-DE-CREDENCIAIS>`.
