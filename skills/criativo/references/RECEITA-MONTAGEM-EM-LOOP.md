# Receita: montar vários criativos em loop, um por vez, com pouca RAM

Regra (07/12/2026): quando as cenas já estão aprovadas, os criativos são **montados em sequência, um por vez, sem parar para perguntar**, sem deixar a memória engasgar e **acompanhados até o fim**. Teto de memória autorizado: **10 GB**.
Serve para qualquer pessoa ou agente. Caso real que gerou a receita: Oferta Exemplo E, 25 criativos (7 de material + 18 de expert) montados sem intervenção, após uma queda por falta de memória que foi diagnosticada e corrigida.

## Quando usar
- A pessoa disse «as cenas já estão prontas, só montar» (ou «monta tudo em loop»). Isso substitui o OK de grade, e o loop registra o fato em `APROVADO-PESSOA.txt`.
- Se as cenas **não** foram aprovadas, a trava de parada da skill vale: gerar grade, mostrar, esperar o OK. Esta receita só começa depois disso.

## O que você precisa antes
1. Um **montador por criativo** da oferta, que lê a pasta e gera o final com um comando só (ex.: `montar-material-pt.py <specs> <id> b`, `montar-expert-pt.py <id>`). Ele grava `CTV<nn>-<mercado>-v<N>.mp4` na pasta do criativo.
2. Chaves em `<COFRE-DE-CREDENCIAIS>` (o loop carrega por variável; nunca escrever chave em arquivo).
3. Caminhos com espaço sempre entre aspas.

## Passo a passo
1. **Copiar o modelo** para a pasta da leva e editar a lista:
   `cp _skills/criativo/scripts/modelo-loop-montagem.sh <pasta-da-leva>/loop.sh`
   Uma linha `montar "<pasta-do-criativo>" <comando do montador…>` por criativo. Ordem = a ordem da fila.
2. **Conferir o Remotion do montador:** a chamada `npx remotion render` precisa de
   `--concurrency=1 --offthreadvideo-cache-size-in-bytes=536870912 --offthreadvideo-threads=1`.
   Sem o limite do cache, o Remotion usa metade da RAM da máquina e estoura o teto.
3. **Lançar o loop com teto de memória, solto da sessão:**
   `_skills/criativo/scripts/rodar-baixa-memoria.sh <pasta-da-leva>/log-launcher.txt <pasta-da-leva>/loop.sh`
   Padrão: freia em 8 GB (`MAXHIGH`) e mata em 10 GB (`MAXMEM`), sem swap, `nice`/`ionice`. Sobrevive se o Claude Code fechar.
4. **Lançar o vigia** (relança o loop se cair; para no `FIM`):
   `setsid nohup _skills/criativo/scripts/vigia-relancar.sh <resumo.txt> loop.sh <log-launcher.txt> <loop.sh> > /dev/null 2>&1 < /dev/null &`
5. **Acompanhar com `Monitor` por polling a cada 30 s** (não `tail -F | grep`, que falhou em 07/12). Exemplo:
   ```
   seen=0; while true; do n=$(wc -l < resumo-montagem-loop.txt); [ "$n" -gt "$seen" ] && tail -n +$((seen+1)) resumo-montagem-loop.txt | cut -c1-90 && seen=$n; grep -q '^FIM' resumo-montagem-loop.txt && break; sleep 30; done
   ```
   O monitor expira em 30 min: rearmar até aparecer `FIM`. A cada aviso, informar à pessoa o que saiu, sem pausar o loop.
6. **No fim:** listar OK e FALHA, e conferir que cada pasta tem seu `CTV*-v*.mp4` e o `anuncio.md` completo (texto principal, título e descrição).

## O que o loop faz com cada criativo
pula se já tem final → espera `oc-mem-check` sair de STOP → grava `APROVADO-PESSOA.txt` → roda o montador → escreve `OK`/`FALHA` no resumo e segue. Relançar não refaz o que já saiu.

## Se der problema
| Sintoma | Causa provável | O que fazer |
|---|---|---|
| Loop sumiu e o resumo parou | OOM: `systemctl --user status <scope>` mostra `Result: oom-kill` | Achar o que estourou (no caso real, o cache do OffthreadVideo), corrigir e relançar. Só subir o teto não basta. |
| `pgrep` diz «rodando» mas nada renderiza | `pgrep -f` casou com a própria linha de comando | Usar `[p]adrão`; conferir a hora de modificação do log. |
| Monitor expirou sem avisos | `tail -F` + `grep` bufferizado | Trocar por polling do arquivo de resumo. |
| Uma peça FALHA | erro do montador | Ler `log-montagem-loop.txt`, corrigir a causa, relançar: só ela é refeita. |
| Uma peça FALHA no passo `clonar` (HTTP 403) | O montador clona e apaga a voz da ElevenLabs em cada criativo e cada clone/apagar conta como operação. O plano Starter tem **65 operações de voz por mês** (`status: voice_add_edit_limit_reached`, visível chamando `POST /v1/voices/add` com `curl`; o `subprocess` do montador esconde o corpo do erro). | Conferir antes do lote: operações restantes × (2 por criativo de expert). Sem saldo: reaproveitar uma voz já clonada da oferta (decisão da pessoa), esperar a renovação mensal ou subir o plano (decisão da pessoa). |
| Máquina lenta | Remotion com mais de 1 processo ou 2 renders juntos | `--concurrency=1`, um criativo por vez, nada em paralelo. |

## Nunca
- Montar dois criativos ao mesmo tempo.
- Parar o loop para perguntar entre criativos aprovados.
- Subir o teto acima de 10 GB sem a pessoa dizer.
- Colocar chave ou dado da oferta dentro de `scripts/` da skill (o modelo só tem placeholders).
