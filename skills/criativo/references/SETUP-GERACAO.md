# SETUP DE GERAÇÃO — KIE (padrão) × CLÁSSICO (regra de 04/12/2026)
> **Atualização (Lua, 10/12/2026): no setup padrão a IMAGEM sai pelo KIE e o VÍDEO/CLIPE sai pelo Muse (`muse-video`).** Onde este arquivo e os outros dizem «vídeo KIE», lê-se Muse; o KIE de vídeo vira reserva. Take do entregável com texto miúdo continua Flow 720p.
O kit tem **dois setups**. A escolha vale para imagem, vídeo e voz juntos e fica registrada em **`_memoria/SETUP-GERACAO.md`** (dado local, não vai em skill).
| | **KIE (padrão, custo baixo)** | **Clássico** |
|---|---|---|
| Imagem | KIE: GPT Image 2 1K (criativo) · GPT Image 2 2K (entregável) | GPT Playwright (ChatGPT, skill `gpt-imagem-playwright`) |
| Vídeo | **Muse (skill `muse-video`), padrão desde 10/12/2026**; KIE (Omni Flash 1.2 / Grok 1.5, 720p) só de reserva | Google Flow (skill `flow-mcp`) |
| Voz | **ElevenLabs por API** (principal) | KikiVoice |
| Voz salva da expert | clone no ElevenLabs (por criativo, ver abaixo) | **voz da expert salva no KikiVoice: só vale neste setup** |
| Processo | `PROCESSO-KIE-VIDEO-FALADO.md` · `PLANO-E-PRANCHA-KIE.md` · `GERADOR-KIE.md` | `ctv-video`, `ctv-edicao/references/VOZ-CLONAGEM.md`, `flow-mcp` |
**Padrão e primeira instalação:** o setup padrão é o gravado em `_memoria/SETUP-GERACAO.md`. **Se o arquivo não existe (kit instalado pela primeira vez), perguntar à pessoa qual é o padrão** (AskUserQuestion: KIE ou Clássico) e gravar a resposta. **Nesta pasta já está gravado: KIE.**
**Trocar de setup só com aviso**: o que o KIE não fizer pode ir pelo outro setup, dizendo à pessoa antes (regra de `GERADOR-KIE.md`). A voz do KikiVoice (amostra da expert) não se mistura com a do ElevenLabs no mesmo vídeo.
**Voz no setup KIE:**
- **Criativo SEM expert falando na abertura** (só material, narração em off): gerar a voz **direto no ElevenLabs**, com uma voz já salva (clone ou da biblioteca) — sem clipe do Grok.
- **Criativo COM expert falando na abertura:** o Grok gera a fala (áudio ligado) e o clone dessa voz narra o resto (`PROCESSO-KIE-VIDEO-FALADO.md`).
## Custo do ElevenLabs (plano Starter da pessoa: 40.000 caracteres/mês, 10 vagas de voz, clone instantâneo incluído)
- **Clone instantâneo não gasta caracteres**; só ocupa 1 vaga. Fala gasta caracteres, igual para qualquer voz.
- **MODELO PADRÃO DE VOZ = `eleven_v4_turbo` (regra de 04/12/2026, escolhido de ouvido numa comparação com 4 modelos; custo 0,5 por caractere).** Sempre ele, salvo ordem nova da pessoa. Ele fala ~10% mais devagar que o `multilingual_v2` (a mesma frase dura ~1 s a mais); o CTV 4 ES aprovado foi montado com o `multilingual_v2`.
- Modelos de voz: multiplicador de custo **1,0** em `eleven_multilingual_v2`, `eleven_v3`, `eleven_v4`; **0,5** em `eleven_v4_turbo`, `eleven_flash_v2_5`, `eleven_turbo_v2_5` (metade dos caracteres, qualidade menor: testar de ouvido antes de usar em lote).
- Fala em espanhol ≈ 14 a 15 caracteres/s. Narração total de um criativo: ~350 (34 s com abertura falada pelo Grok) · ~420 (30 s só off) · ~650 (45 s) · ~850 (60 s). Com o `eleven_v4_turbo` (0,5 por caractere) e 20% de refação: **~190 · ~160 · ~100 · ~78 criativos por mês**, respectivamente (40.000 ÷ (caracteres × 0,5) ÷ 1,2). No `multilingual_v2`/`v4` (1,0) seria a metade.
- O contador da API (`GET /v1/user/subscription`) ficou abaixo do enviado no 1º teste (140 contados para 347 enviados); conferir o saldo antes de lote grande e não tratar o contador como exato.
