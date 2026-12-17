---
name: low-ticket-salvar
description: Fecho de sessão do sistema LOW-TICKET — grava o estado antes de sair. Use ao terminar qualquer trabalho low ticket ou quando a pessoa disser "salva", "salva e sai", "grava o que a gente conversou", "/salvar".
---

# low-ticket-salvar — fecho de sessão

Raiz: `<RAIZ-DO-KIT>`. Cirúrgico: só a linha nova, nunca reformatar arquivo.

1. **Oferta mexida** → `OFERTAS/<slug>/STATUS.md`: "Atualizado em", etapa atual (E1–E9 / C1–C7), o que ficou pronto
   Oferta de Portugal mexida em preço/bump/oferta/checkout: colar no STATUS a saída do `_skills/low-checkout/scripts/gate-pt-hotmart.py` (falhas/avisos) e o que ficou pendente (Hotmart ao vivo, upsell, webhook de medição). Sem a saída do gate, a sessão não fecha como «checkout pronto».
   Mexeu em preço, oferta, bump, funil, link, página ou webhook → regerar o `MAPA-CHECKOUT.md` da oferta (`trabalho/mapa-<data>/gerar-mapa.py`) antes de fechar; link novo sem linha no mapa = sessão não fecha.
   (com prova: arquivo, link, saída de gate), pendências da pessoa, próximo passo.
1b. **`OFERTAS/<slug>/ATIVOS.md`** (sempre que a sessão gerou, aprovou, descartou ou recebeu arquivo): conferir as 4 seções —
   NOSSO oficial/em teste · DESCARTADO (movido para `_descartado/`, não na pasta de uso) · CONCORRENTE (só em `pesquisa/referencia/`)
   · peças de criativo com estado. Arquivo da sessão sem dono no `ATIVOS.md` = classificar antes de fechar.
1c. **`OFERTAS/<slug>/BIDCAP.md`** (sempre que a sessão subiu, tirou, cortou ou planejou criativo na BidCap): linha na § 4 (peça, balde, mãe, post ID, conjunto, estado), § 3 (conjunto/lance/link), § 5 (fila) e § 6 (decisão da pessoa com data). `ATIVOS.md` § 4 da peça ganha estado `na bid · conj. X`. Sem `BIDCAP.md` e houve BidCap → criar de `MODELOS/_MODELO-BIDCAP.md`.
2. **Mudou o que a oferta é** (público, preço, funil, o que NÃO é) → `OFERTAS/<slug>/OFERTA.md`.
3. **Regra nova da pessoa** → perguntar "salvo isso pra não repetir?" e gravar num lugar só:
   do negócio → `_memoria/` · de uma oferta → "Memória da oferta" no `CLAUDE.md` dela ·
   de execução de uma skill → na filha que executa (`_skills/<nome>/SKILL.md`).
4. **Arquivo novo de memória** → 1 linha no `INDICE.md`. O `CLAUDE.md` da raiz e as mães não crescem.
5. **Fato operacional novo** (gateway, código, webhook, domínio) → `_memoria/contas-e-codigos.md`, no mesmo dia.
6. Devolver à pessoa: o que foi gravado e onde (lista curta).
