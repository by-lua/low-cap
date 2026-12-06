# TAKES-ENTREGAVEL ao espelhar uma oferta para outro mercado (regra de 06/12/2026)

**Toda oferta tem `criativos/TAKES-ENTREGAVEL/`** (banco de takes do entregável: stills em `gerados/`, clipes em `clipes/`). Oferta espelhada (idioma/mercado novo) **não inventa takes: parte do banco da origem**.

## Regra
1. **Base = banco de takes da origem** (ex.: FR → PT/ES). Lista os takes MUDOS: material em mesa e expert segurando o material sem falar. Takes FALADOS ficam de fora (fala nova = outro fluxo, `PROCESSO-KIE-VIDEO-FALADO.md`).
2. **Take COM personagem:** troca a pessoa pela expert da oferta nova (rosto da pessoa/expert do mercado como ref) E troca o material (capa e páginas no idioma novo). Roupa, pose e cenário ficam como no take da origem.
3. **Take SÓ de material:** troca só o material (capa/páginas no idioma e mercado novos). Mãos, mesa, props, luz e enquadramento ficam como na origem.
4. **Tudo gerado por IA (GPT Playwright, padrão do entregável/takes de imagem inicial):** ref 1 = cena da origem (`gerados/takeN-….png`), refs seguintes = páginas/capa no idioma novo, última ref = rosto (só take com pessoa). Prompt: «mantém a primeira imagem exatamente; a única mudança: a página/capa é a imagem anexada; nenhuma outra palavra». Script modelo: `LOW-<ORGANIZAÇÃO>-NOVA/oferta-exemplo-e-pt/produto/takes-pt/preparar.py` + `rodar.sh`.
5. **Antes de gerar, inventário de mercado** (`low-ticket/references/ADAPTACAO-CULTURAL-MERCADO.md` PASSO 0): capa, hemisfério, meses, idioma, moeda, mão/anel; o que o destino não tem, REMOVE.
6. **Onde salvar:** `<oferta>/criativos/TAKES-ENTREGAVEL/gerados/takeN-<descrição>.png` (nome da origem, mesmo número) e, depois do OK da pessoa, `clipes/` (Flow, imagem → clipe; o take aprovado nunca se regenera, regra `criativo` § 3). Oferta que já tinha takes soltos em `produto/` migra para cá (copiar, não apagar).
7. **Páginas e capa usadas nos takes precisam existir no idioma novo antes** (capa nova: gerar e aprovar primeiro; take com página não aprovada será refeito se ela mudar).
8. Conferir letra por letra o texto visível de cada take (OCR «sem alarme» ≠ aprovação).
