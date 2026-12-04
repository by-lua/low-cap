# VOZ COM ELEVENLABS NO LUGAR DO KIKIVOICE — em TESTE (regra de 04/12/2026)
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
- **Clone de voz da expert e conversão do áudio do clipe** dependem da **conta/API própria do ElevenLabs** que a pessoa vai comprar. Quando ela entregar a chave: gravar em `<COFRE-DE-CREDENCIAIS>` como `ELEVENLABS_API_KEY` (nunca o valor aqui nem em skill), registrar o ID de cada voz em `ATIVOS.md` § 7 da oferta (elenco) e criar o script de conversão (ElevenLabs *Voice Changer*/clone) nesta pasta.
- Regras do fluxo antigo que continuam valendo: converter o clipe **inteiro**, devolver o áudio ao vídeo sem esticar nem cortar, só depois recortar; conferir a transcrição e a boca; guardar o clipe original; idioma, sotaque e gênero sempre explícitos (nunca automático).
- Dado de conta, e-mail e chave só em `_memoria/` local e no `<COFRE-DE-CREDENCIAIS>`.
