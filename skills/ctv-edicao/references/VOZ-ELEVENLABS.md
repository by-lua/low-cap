# VOZ COM ELEVENLABS — PRINCIPAL NO SETUP KIE (aprovado pela pessoa em 04/12/2026, CTV 4 ES)
> **Modelo de voz padrão: `eleven_v4_turbo` (regra de 04/12/2026).** Aprovado no CTV 4 ES: clone da voz do clipe do Grok + narração + EQ de presença. Processo: `criativo/references/PROCESSO-KIE-VIDEO-FALADO.md`; scripts `criativo/scripts/voz-elevenlabs.py`. KikiVoice só no setup clássico (`criativo/references/SETUP-GERACAO.md`).
A pessoa quer **testar o ElevenLabs no lugar do KikiVoice** e vai comprar o acesso (API/conta). Até o teste ser aprovado por ela, o KikiVoice (`VOZ-CLONAGEM.md`) continua como reserva; depois do «aprovado» o ElevenLabs vira o padrão de voz e o Kiki sai.

## O que já dá para testar sem comprar nada: ElevenLabs dentro do KIE (créditos do KIE)
| Modelo KIE | Preço | Para quê |
|---|---|---|
| `elevenlabs/text-to-speech-v4` | 11,2 cr / 1000 caracteres (US$ 0,056) | narração de melhor qualidade |
| `elevenlabs/text-to-speech-v4-turbo` | 5,6 cr / 1000 car. (US$ 0,028) | narração rápida e barata (teste) |
| `elevenlabs/text-to-speech-multilingual-v2` | 12 cr / 1000 car. (US$ 0,06) | multilíngue |
| `elevenlabs/text-to-speech-turbo-2-5` | 6 cr / 1000 car. (US$ 0,03) | barato |
| `elevenlabs/text-to-dialogue-v3` | 14 cr / 1000 car. (US$ 0,07) | diálogo entre vozes |
Conferir `kie-cli.mjs list --q eleven`, `price`, `doc <modelo>` antes de usar (campos, vozes disponíveis). Plano de custo e tempo à pessoa ANTES de gerar (`criativo/references/PLANO-E-PRANCHA-KIE.md`).

## Teste proposto (1 fala, antes de qualquer lote)
1. Pegar 1 fala curta real de criativo (ex.: uma linha do roteiro do ES, idioma e variante afirmativos no texto), gerar em `v4-turbo` e `v4` (uns 1 cr cada por frase curta) e mostrar os dois áudios à pessoa (abrir no player dela).
2. Comparar com o que o KikiVoice entrega (naturalidade, sotaque, ritmo, boca sincronizada com o clipe).
3. Aprovou → ElevenLabs padrão; reprovou → Kiki segue e registra o motivo aqui.

## Voz clonada e troca de voz do clipe (o que o Kiki fazia)
- **Clone de voz da expert e conversão do áudio do clipe** dependem da **conta/API própria do ElevenLabs** que a pessoa vai comprar. Chave entregue em 04/12/2026 (já gravada). Próximo: gravar em `<COFRE-DE-CREDENCIAIS>` como `ELEVENLABS_API_KEY` (nunca o valor aqui nem em skill), registrar o ID de cada voz em `ATIVOS.md` § 7 da oferta (elenco) e criar o script de conversão (ElevenLabs *Voice Changer*/clone) nesta pasta.
- Regras do fluxo antigo que continuam valendo: converter o clipe **inteiro**, devolver o áudio ao vídeo sem esticar nem cortar, só depois recortar; conferir a transcrição e a boca; guardar o clipe original; idioma, sotaque e gênero sempre explícitos (nunca automático).
- Dado de conta, e-mail e chave só em `_memoria/` local e no `<COFRE-DE-CREDENCIAIS>`.

## Duas formas de usar o ElevenLabs direto (chave própria entregue em 04/12/2026) — qual é a melhor
Instalados em 04/12/2026: CLI `elevenlabs` (global, `npm i -g @elevenlabs/cli`), chave em `ELEVENLABS_API_KEY` no `<COFRE-DE-CREDENCIAIS>` (`set -a; source <COFRE-DE-CREDENCIAIS>; set +a`), plugin `elevenlabs@elevenlabs` do Claude Code (skills + servidor MCP; o login do MCP é no navegador pela pessoa: `claude mcp login plugin:elevenlabs:elevenlabs`, depois `/reload-plugins`).

| | API / CLI (padrão da casa) | MCP (plugin) |
|---|---|---|
| Para quê | **narração de criativo e de entregável, em lote**; clone e troca de voz de clipe; reproduzível | testar voz ou frase solta, explorar a biblioteca de vozes, **dentro da conversa** |
| Como | script em `_skills/` lê o texto, chama a API ou `elevenlabs text-to-speech ...` (conferir `--help`) e salva o `.mp3` na pasta do projeto | ferramentas `mcp__plugin_elevenlabs_*` na sessão (só depois do login e do reload) |
| Plano de custo e tempo | sai ANTES de gerar (caracteres × tarifa, saldo antes/depois), como no KIE | menos claro; confira o saldo antes |
| Roda em script/lote | sim | não |
| Precisa de login no navegador | não (chave) | sim |

**Qual é melhor: API/CLI para produzir; MCP só como atalho de teste.** Um áudio que entra em criativo ou no entregável sai sempre de script na pasta do projeto, para poder repetir e auditar. O MCP não substitui o script.

**Escolha entre ElevenLabs direto × ElevenLabs dentro do KIE:** o teste de 2 frases (acima) pode sair pelo KIE (sem tocar na cota própria) ou direto; **clone e troca de voz exigem o ElevenLabs direto** (o KIE só tem texto para voz). Conferir saldo de caracteres da conta (`GET /v1/user/subscription`) antes de lote.

## Caso à parte: clipe falado gerado no KIE (regra de 04/12/2026)
**O fluxo de voz não muda** (`VOZ-CLONAGEM.md`: o clipe falado é gerado, passa pela troca para a voz clonada da personagem, e só depois entra na montagem). Só muda a ferramenta, e só neste caso:
- **Gerador do clipe:** KIE (Grok Imagine, com a fala em espanhol no prompt e o áudio ligado) no lugar do Flow.
- **Troca de voz:** ElevenLabs Voice Changer (modelo `eleven_multilingual_sts_v2`) no lugar do KikiVoice, com a voz clonada da expert (clone instantâneo). Extrair o áudio do clipe, trocar, devolver ao vídeo **sem esticar nem cortar**, só depois recortar.
- Clipe **sem boca** (mão, produto, tela, b-roll) continua mudo, com narração em off.
- **Ainda sem teste:** custo da troca por minuto (a API não informa) e sotaque que o clipe herda da fala original. Testar 1 clipe de 5 s e registrar aqui antes de usar em lote. Reserva se não servir: `kling/ai-avatar` ou `volcengine/video-to-video-lip-sync` (preço não lido).

