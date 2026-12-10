# Passo 15 — Tráfego (Meta Ads): mapa do kit

Este arquivo só diz **a ordem e quem chamar** no tráfego. A regra de cada fase mora na skill indicada (uma regra, um lugar).
Sem dado pessoal aqui: conta, página, pixel, post ID e domínio ficam no arquivo da oferta (`OFERTAS/<slug>/trabalho/trafego-<data>/`).

Pré-requisito: `low-gates-no-ar` inteiro (ver SKILL.md § 3, «Tráfego só depois do gates»). Métodos ligados: `_memoria/METODOS-ATIVOS.md`.

## Fases

| Fase | O que é | Onde mora a regra |
|---|---|---|
| **T1 — Teste de criativo** | **Teste por ângulo (regra de 09/12/2026): 1-3-9 (3 conjuntos × 3 criativos de formatos diferentes, 1 ângulo e 1 página por conjunto) ou 3 × 1-1-5 (3 campanhas × 5 criativos, 1 ângulo e 1 página cada); ângulo validado = mãe + página + 5 remix.** Teste da comunidade 1-1-3 continua como mecânica de Meta | `criativo/references/TESTE-POR-ANGULO-ESTRUTURAS-1-3-9-E-1-1-5.md` · `gestao-de-trafego` |
| **T2 — Virar para BidCap** | Pixel com ~30–50 vendas; a melhor CBO vira BidCap; 1 BidCap por conta | `metodo-franklim-gui` › `references/estrutura-e-bidcap.md` |
| **T3 — Montar a BidCap** | **Receita obrigatória** (abaixo) | `metodo-franklim-gui` › `references/receita-montar-bidcap.md` |
| **T4 — Ler, cortar e escalar** | Corte por 3× o lance; leitura 30d + 7d; subir orçamento 1×/dia à meia-noite; criativo novo = conjunto novo | `metodo-franklim-gui` › `references/teste-corte-e-escala.md` |
| **Execução no Meta** | Pré-voo da conta, criar no rascunho, erros conhecidos (3858196, 3858211), MCP oficial × Ads CLI | `meta-ads-mcp` |
| **Dados de venda** | CPA, vendas aprovadas, linha «bons 7d» | `trackeador` (só leitura) |

## Receita BidCap — resumo (detalhe e fontes na receita; **skill `bidcap`** = orquestra tudo, chamar com `/bidcap <oferta>`)

1. **Ler a operação:** campanhas de teste ativas e desligadas; resultado **por post**, não por anúncio.
2. **Escolher criativos:** validados + antigos desligados que passam (vídeo; sinal de venda; não cortados por 3× o lance). **BidCap é só vídeo** (regra de 22/11/2026): imagem estática fica fora; o máximo é animar a imagem e subir o mp4.
3. **Estruturar:** 1 conjunto = 1 ângulo; preferir **2×5** (2×10 se houver volume); total de 10–15 criativos; criativo novo sempre em conjunto novo.
4. **Lance:** oferta que já vende = **CPA «bons 7d» do Trackeador**; para forçar gasto, **+20%**. Oferta sem venda = ticket do front × 1,3–1,5.
5. **Orçamento:** CBO; no BidCap quem limita é o lance (orçamento é teto).
6. **Ressalvas:** um link de destino por conjunto; CPA de origem acima do lance tende a não gastar; post repetido; pré-voo da conta (pagamento, página promovida, pixel, pagador/anunciante UE).
7. **Proposta antes de criar:** tabela (conjunto/ângulo, criativos, post IDs, lance, orçamento, ressalvas) para a pessoa aprovar.

## Regras fixas da pessoa (21/11/2026)

- **Sempre rascunho:** campanha montada por agente fica no rascunho do Ads Manager; publicar ou ativar (nem pausado) só com ordem explícita da pessoa.
- **Post existente:** no Ads Manager, o campo «ID da publicação» aceita só o ID do post; pela API, `object_story_id` = `<page_id>_<post_id>`.
- **Anunciante/pagador UE:** público na UE exige os dois campos. A Meta preenche sozinha com o nome do BM, e isso pode ser recusado (3858211). Anunciante = nome da oferta no idioma do país; pagador = nome legal de quem paga.

Exemplo real: `OFERTAS/<slug-da-oferta>/trabalho/trafego-2026-11-21/` (PROPOSTA-BIDCAP.md, RASCUNHO-CAMPANHA-NOVA.md).
