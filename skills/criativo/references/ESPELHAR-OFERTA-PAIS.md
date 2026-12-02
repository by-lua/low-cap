# ESPELHAR uma oferta de um país para outro (regra de 29/11/2026)

**Gatilho:** «espelha», «faz os mesmos do AR no PT», «mesmos criativos, mesmos conjuntos, outro país», «é o mesmo produto».
**Significado único:** mesmo produto, **mesmas peças**. A mãe já diz tudo. O agente **não decide estrutura**: copia e troca só o que o país pede.

## O que MUDA (só isto)
| Muda | Vem de |
|---|---|
| Idioma de fala, legenda, texto na imagem, anúncio | tradução 1:1 do texto da mãe |
| Preço e moeda | `OFERTA.md` do país |
| Expert (rosto) e voz | `ATIVOS.md` § 7 do país (nunca a do outro país) |
| Material em cena (capa, páginas, telas do painel) | material OFICIAL do país (`ATIVOS.md` § 1) |
| CTA e nome do botão | tradução da mãe |

## O que NÃO muda (copia da mãe, sem perguntar à pessoa)
- **Lista de peças, conjunto/ângulo, ID da mãe** (a mãe é a lista do `BIDCAP.md`; vendas dela mandam a ordem).
- **Tipo de abertura:** mãe abre com expert falando → clipe falado da expert; mãe abre com take de material → take de material; mãe abre com b-roll → o mesmo b-roll. **Nunca acrescentar expert onde a mãe não tem, nem tirar onde tem.**
- **Onde o gancho mora:** se a mãe fala o gancho por cima de um take (sem expert), o gancho é a **1ª frase da narração**; se é a expert quem fala, é o clipe falado.
- **Ordem e tipo dos takes do corpo** (mãe: ler `remotion/src/index.jsx` ou o vídeo), exatamente **1 cena de tela**, mesmo ritmo e mesma duração aproximada.
- Cena, enquadramento, pose, roupa, cenário e jeito de segurar o material de cada abertura.
- Formato (vídeo/imagem/animada), duração, trilha, fecho com card.

## Procedimento (nesta ordem; sem pular)
1. **Inventário da mãe:** peças do `BIDCAP.md` da oferta-mãe (conjunto, ID, vendas). Plano do espelho = esta lista, 1:1.
2. **Auditoria da abertura de TODAS as peças antes de gerar qualquer coisa:** extrair o quadro de 0,5 s e de 3 s de cada vídeo-mãe, montar folha de contato e classificar: (A) expert falando · (B) take de material sem pessoa · (C) b-roll/stock · (D) outro. Conferir também a contagem de palavras da narração PT (gancho + corpo) contra a da mãe (±10%). Script: `scripts/auditar-espelho.py`.
3. **Esqueleto/ficha PT derivados da auditoria**, nunca de um modelo fixo («abertura da expert em todas» foi o erro de 29/11).
4. **Texto:** tradução 1:1 do roteiro da mãe, **inclusive o gancho quando ele faz parte da narração**; título/descrição/prova social da mãe; só mudam produto, preço e idioma.
5. **Imagens iniciais (só onde a mãe tem pessoa):** prompt descreve em texto a cena da mãe (não anexar o quadro dela com rosto: copia a pessoa); rosto = expert do país; material oficial do país. Detalhe de capa: se a mãe usa uma capa que não é a oficial do país (ex.: capa escura × clara), vale a oficial do país.
6. **Storyboard lado a lado (mãe × nova)**, 4 pares por folha, aberto para a pessoa: `scripts/storyboard-espelho.py` (regra em `SKILL.md` § 3). Só depois, clipes.
7. **Clipes do Flow só onde a mãe tem expert falando**; take de material reaproveita o banco do país; b-roll/stock da mãe é neutro e pode ser o mesmo arquivo (sem texto nem oferta).
8. **Narração com a voz fixa do país**, gancho dentro quando a mãe é assim; **montagem copiando a ordem de takes da mãe**.
9. **QA lado a lado** (mãe × PT) por quadros: mesma estrutura, só mudam os itens da tabela «O que muda».

## Erros reais (<Oferta Exemplo> PT, 28-29/11/2026): não repetir
- Esqueletos gerados com «expert fala a abertura (Flow)» em **todas** as 27 peças; em 4 delas (CT16, CT17, T9-02, T9-03) a mãe abre com take de material/b-roll. Resultado: narração PT gerada **sem o gancho** (38 palavras contra 57 da mãe) e ficha pedindo imagem e clipe de uma expert que a mãe não tem.
- Falta da ordem dos takes da mãe nas specs (`takes_ar: null`) nas peças antigas: montagem teria sido improvisada.
- Perguntar à pessoa o que a mãe já responde («abre com expert ou material?», «reaproveita o b-roll?»). A mãe responde; só se pergunta o que NÃO existe nela.
- Auditar só no fim: a auditoria da abertura (passo 2) vem **antes** de narração, imagem e Flow.
