---
name: low-funil
description: Regras do funil (usadas na E2, quando o FUNIL.md é desenhado junto da ficha) e Etapa E7 do sistema LOW-TICKET — produz as peças do funil (bônus, order bump, upsell, downsell, upgrade Essencial→Completo, combo, ofertas de membro, ferramenta/microSaaS) a partir da ficha da oferta. Use para "monta o funil", "order bump", "upsell", "combo", "upgrade".
---

# low-funil — regras do funil (E2) e produção das peças (E7)

**O desenho do funil NÃO é aqui:** o `FUNIL.md` nasce na E2 (`low-ficha-oferta`), antes da página, usando as regras abaixo.
**Entrada (E7):** `FUNIL.md` aprovado · entregável principal pronto.
**Saída (E7):** entregável de cada peça + card no `/painel` + peça pronta pro checkout.
**Checklist do produto inteiro (fonte única, com prova por passo):** `low-ticket/references/CHECKLIST-PRODUTO-NOVO.md` — peça nova (bump/upsell/downsell/final/app) refaz os passos 2, 4, 5, 6 e 9 dele.

## Regras
- **Escada pós-compra = regra Escada (regra de 22/11/2026):** U1 **abaixo do front** → U2 (só quem comprou o
  U1) → oferta final; downsell **só** para quem recusa o U1 (quem recusa o U2 vai direto à oferta final);
  teto **2 upsells + 1 downsell + 1 oferta final**; app/assinatura fica **fora do grafo**. Detalhe:
  `low-ticket/references/PECAS-DO-FUNIL.md` §0.
- **Montar upsell/downsell/oferta final: seguir o playbook** `_skills/low-upsell-app/references/PLAYBOOK-FUNIL-Escada.md` (escolha do produto, preço relativo, 4 modelos de página em `low-upsell-app/modelos/modelo-funil-Escada/`, oferta de membro, gateway, medição).
- **Próxima dor:** cada peça resolve a dor que o principal NÃO resolve. Sem sobreposição entre peças.
- **Bônus nunca vira produto no checkout** (bônus mora dentro do principal/plano).
- **Bônus mata objeção, não é brinde solto:** antes de fechar a lista de bônus no `FUNIL.md`, lista as objeções
  que travam a compra desse avatar (preço alto pro que entrega? vai dar trabalho aplicar? serve pro meu caso
  específico? e se eu não conseguir usar?) e liga cada bônus a UMA objeção que ele mata. Bônus sem objeção
  clara atrás = corta ou funde com outro antes de aprovar o funil. Isso já sai pronto pra E3 (badge/card usam
  o nome oficial e a contagem real direto do `FUNIL.md` — ver `low-pagina` § sincronia de bônus).
- **Funil no gateway: ativar em TODAS as ofertas de entrada** — básico, completo, upgrade, saída e qualquer
  checkout comprável; **cada oferta tem o seu funil** e esquecer uma = comprador pula o pós-compra. Depois de
  ativar, listar os funis: um por oferta de entrada, todos Ativos (regra de 23/11/2026). **Oferta de membro abaixo
  do preço base:** o gateway pode recusar editar a existente — criar oferta nova (novo código), trocar site/área
  e só depois desativar a antiga. Como fazer: `hotmart-produto-playwright`.
- **Preços:** degraus, piso e oferta de membro em **`low-ticket/references/ESCADA-DE-PRECO.md`** (fonte única);
  tabela BR em `low-ticket/references/PECAS-DO-FUNIL.md` §4 e `_memoria/empresa.md`. Nada de preço inventado.
- **Toda peça que entra na área de membros nasce com oferta de membro** (regra de 10/11/2026): bump, upgrade, upsell,
  downsell, oferta final, combo, app. Preço pela `ESCADA-DE-PRECO.md` §5 (sempre a mais barata do item). Card
  bloqueado + modal + checkout de membro próprio.
- **Upgrade Essencial → Completo:** produto próprio, obrigatório como 1º order bump, desmarcado, nos checkouts do Básico e da Saída que entrega o Básico. Exiba o bump apenas quando o comprador ainda precisa liberar os bônus do Completo. O checkout do Completo e qualquer checkout que já entregue esses bônus ficam sem esse bump. Vale em qualquer gateway. Em checkout próprio, use o SKU `ob-upgrade` com `soloPlanes: ['basico','saida']` (inclua planos equivalentes aplicáveis), filtre no servidor e na tela e conceda somente os bônus adicionais do Completo. Preço conforme `ESCADA-DE-PRECO.md` §4b. Ofertas de membro e upsell no topo da área: `area-membros-netflix` › REGRA FIXA 10/11/2026. **Capa de upgrade/combo
  é regerada no GPT** com o título integrado (nunca colar texto em mockup pronto) — `banner-checkout-gpt`
- **Todo order bump tem PREÇO ÂNCORA + DESCRIÇÃO (regra de 12/11/2026), em qualquer gateway.** Bump sem os dois = checkout incompleto.
  - **Âncora (preço "de", riscado):** bump até 3,90 → **de 9,90**; bump 4,90–5,90 → **de 12,90**; bump acima de 5,90 → ~2× o preço, terminando em ,90. Mesma moeda do checkout. Se o gateway não tiver campo de preço "de", a âncora vai escrita no título ou no início da descrição (« De 12,90 € par 5,90 € », no idioma do checkout).
  - **Descrição:** 1–2 frases no idioma do checkout dizendo O QUE A PESSOA RECEBE (conteúdo concreto, não só o nome). **Bump do app/microSaaS:** a descrição traz o que a página de upsell promete — o que o app faz e o que ele personaliza para a pessoa (ex.: avisos com o nome/data dela, lembretes no celular, o que muda no dia a dia). Copiar a promessa da página de upsell da oferta, não inventar.
  `references/CAPA-PRODUTO-UPGRADE-COMBO.md`.
- Ferramenta/microSaaS como peça: `PECAS-DO-FUNIL.md` §3.
- **Antes de escolher upsell/bump/downsell:** rodar a pesquisa de mercado comprador (prova de compra) e só então o teste das 3 perguntas: `low-ticket/references/PESQUISA-MERCADO-COMPRADOR.md`.
- **Upsell = web app de assinatura (PWA, push+e-mail, trial, 1 clique):** skill `low-upsell-app` (caso da oferta piloto).
- Entregável de cada peça segue a `low-entregavel` (imagem A4, página separada pra imprimir).

## Passos
1. Conferir o `FUNIL.md` aprovado na E2 (mudou algo? pessoa aprova de novo). Upsell/downsell/final: executar o `PLAYBOOK-FUNIL-Escada.md`.
2. Entregável de cada peça (`low-entregavel`), card no `/painel` (`area-membros-netflix`).
3. Cadastro no gateway e webhooks → `low-checkout`.

Detalhe completo: `low-ticket/references/PECAS-DO-FUNIL.md` e skill `mvt-funil` (mecânica de funil, ativa).
