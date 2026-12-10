---
name: low-ticket
description: Porta de entrada e orquestradora do sistema LOW-TICKET (ofertas low ticket). Abre a sessão (índice, métodos ativos, oferta) e diz qual etapa e qual filha usar, da escolha da oferta até a entrega pronta. Use SEMPRE no começo de qualquer trabalho low ticket — "abrir", "retomar", "onde paramos", "vou mexer na oferta X", "achei uma oferta na Biblioteca", "modelar essa oferta", página, entregável, área de membros, funil, checkout. Criativo de anúncio vai pra skill `criativo`.
---

# low-ticket — orquestradora (índice)

Esta skill só diz **a ordem e quem chamar**. Regra de execução mora na filha/skill da etapa.
Raiz: `<RAIZ-DO-KIT>` (fonte desta skill: `_skills/low-ticket/`).
**Ofertas moram em DOIS lugares (regra de 06/12/2026):** `OFERTAS/<slug>/` (da pessoa) e `LOW-<ORGANIZAÇÃO>-NOVA/<slug>/` (<ORGANIZAÇÃO>). O `abrir.py` lê as duas; a lista real é o disco, nunca lista escrita.

## 1. Abrir — sempre primeiro

> **Delegação (regra de 10/11/2026):** quem delega trabalho desta pasta a outro agente (pane, worker, subagente, Codex, DeepSeek) põe no INÍCIO do prompt a ordem de abrir esta skill (`abrir.py "<oferta>" "<etapa>"`), ler o RECIBO, o `INDICE.md` e o `CLAUDE.md` da oferta antes de executar. Sem isso o worker trabalha sem as regras da casa.
> **Trabalho delegado em branch própria desde o início (regra de 23/11/2026):** cada worker/ajudante cria e trabalha numa **branch própria** desde o primeiro commit — nunca direto na branch principal. Ajudante que para sem entregar não pode deixar trabalho solto na principal; o que ficou a meio fica na branch dele, e o orquestrador decide o merge. Sem branch própria, a delegação está errada.
```
python3 "<RAIZ>/_skills/low-ticket/scripts/abrir.py" "<oferta>" "<etapa ou tarefa>"
```
Imprime o `INDICE.md`, a chave `_memoria/METODOS-ATIVOS.md` e os arquivos da oferta. Devolva o **RECIBO** à pessoa antes
de agir. **Método com Ativo = não não se usa**, mesmo que a skill exista.

## 2. Passo a passo (siga na ordem; cada passo só começa com a saída do anterior)
**Como ler:** 🛑 = **pare e pergunte à pessoa** (texto por extenso no chat, tradução PT de todo texto estrangeiro,
depois a pergunta) e **espere a resposta**. ✅ = arquivo que prova que o passo terminou. Faltou o ✅ do passo
anterior → volte e faça, avisando a pessoa. Nunca pule passo, nem quando é "só levar a oferta pra outro país".
Tudo que a pessoa disser vai **literal** em `pesquisa/da-pessoa/<data>-<assunto>.md` no momento em que ela disser.

**PASSO 1 — Referência** (`low-referencia`)
- Entrada: link (Biblioteca e/ou página) + o que a pessoa explicou (país-alvo, se disse).
- Faço: salvo o pedido literal → crio `OFERTAS/<slug>/` → leio a página até o checkout (preço, planos, bumps,
  gateway) → baixo todas as imagens → baixo os vídeos dos anúncios (midia) → escrevo a referência.
- ✅ `pesquisa/REFERENCIA.md` + `pesquisa/referencia/imagens-origem/` + `pesquisa/da-pessoa/…`
- 🛑 Mostro o resumo (o que é, preço, funil, anunciante, dias no ar) e pergunto:
  *"Você quer **modificar** a oferta (outro produto/público/ângulo/formato) ou **só melhorar esta** e levar pro
  país X?"*

**PASSO 2 — Raio-X + SpyX** (`low-modelador`, modo LOCAL — `references/PROMPTS-MODELADOR.md`; SpyX: `metodo-spyx`)
- Sempre rodo os dois, nos dois casos:
  - **Raio-X:** 6 pilares + motor + comprador. Se ela quer **modificar** → também as **10 propostas**.
  - **SpyX:** comprador cético por etapa · notas das 4 alavancas · a mais fraca e a não tocada · furos.
- 🛑 Mostro por extenso (propostas, alavancas, furos). Se houve 10 propostas, ela **escolhe uma**; se é "só
  melhorar", ela confirma.
- ✅ `pesquisa/modelador-<data>-raiox.md` + `pesquisa/modelador-<data>-spyx.md` + escolha dela em `da-pessoa/`.

**PASSO 2b — Rastreamento** ([adstrackeador.com](https://adstrackeador.com))
- Entrada: modelagem escolhida no Passo 2.
- Faço: conta no Trackeador (plano gratuito pra começar, sem precisar pagar UTMify) → crio o dashboard da oferta →
  ligo a conta de anúncios e o pixel. A página (Passo 7) já nasce com o pixel dele e o checkout (Passo 12) já nasce
  com o webhook ligado, então cada venda volta pro anúncio que a gerou.
- 🛑 Peço pra criar a conta (ou confirmar a que já existe) antes de seguir.
- ✅ `pesquisa/RASTREAMENTO.md` (dashboard · pixel · o que falta ligar no checkout).

**PASSO 3 — Validação** (`low-validar`)
- Faço: termos de busca prontos (PT/ES/EN + idioma do país-alvo), um por linha.
- 🛑 Pergunto: *"Busca manual (você) ou automática (eu)?"* — padrão dela = **manual**. Digo o que ela traz:
  tem/não tem concorrente · links dos anunciantes · quais quer de **referência de criativo/página/funil**.
- A busca responde, no idioma-alvo **e** em outros idiomas: tem demanda? · alguém já anuncia a **mesma** oferta no
  idioma-alvo (→ **mais modelagem**: volta ao Passo 2 pra diferenciar antes do Passo 4)? · ofertas parecidas em
  outros idiomas e outros anunciantes que servem de referência?
- Faço: abro os links, completo a tabela, funil dos 2-3 melhores, orgânico, veredito 🟢🟡🔴.
- 🛑 Ela decide seguir ou não.
- ✅ `pesquisa/VALIDACAO-<data>.md` (quem buscou · concorrentes · referências escolhidas · decisão).

**PASSO 4 — Ficha, valores, funil e plano da página** (`low-ficha-oferta` + regras `low-funil`)
- Checklist completo (9 itens): `low-ficha-oferta` 2a — título · copy · objeções · bônus (manter/melhorar/criar/cortar) ·
  bumps (igual/melhorar/cortar/virar upsell) · **upsell = microSaaS do produto, com a copy** (padrão: `low-upsell-app` MODO TESTE + modelo curto, escada 7,90/5,90/3,90 com 2 dias grátis) · upgrade/saída · valores e
  checkout · furos do SpyX + plano da página.
- **Upsell/funil pós-compra (escada Escada, 22/11/2026): seguir o playbook** `_skills/low-upsell-app/references/PLAYBOOK-FUNIL-Escada.md` (pesquisa de comprador → escolha → preço → entregável → 4 páginas do `modelos/modelo-funil-Escada/` → oferta de membro → gateway → medição).
- **Todo produto/bump/upsell que entra na área de membros nasce com oferta de membro** (pessoa, regra 10/11/2026) → `area-membros-netflix` › REGRA FIXA 10/11/2026.
- Faço, nesta ordem: objeções do comprador (5-8) → **furos do SpyX aplicados** (tabela furo → correção → onde)
  → peças do original revisadas (manter/melhorar/cortar; acrescentar só onde sobrou objeção) → **planos e
  valores** (moeda do país) → bumps, upgrade, downsell/saída, upsell/microSaaS → **checkout** (gateway e conta
  conferidos em `_memoria/contas-e-codigos.md` · moeda · métodos de pagamento do país · modelo: checkout do
  gateway ou `checkout-premium` (padrão = visual do checkout <Oferta Exemplo>) · o que aparece nele: banner, bumps, garantia 7d BR/15d fora, timer 10 min, ícone preto+texto Privacidade/Compra segura/Conteúdo aprovado na caixa de segurança) → **plano da página** (títulos,
  seções manter/reordenar/cortar/acrescentar, popup, CTAs, desktop+mobile).
- **Elenco do produto (14/11/2026):** definir quem é o EXPERT, o UGC e a voz de narração **deste produto neste
  idioma**, com referência e voz (nome/clone + amostra), e gravar no `ATIVOS.md` § 7 (`low-ficha-oferta` 2d). Sem
  elenco, nenhuma leva de criativo começa.
- 🛑 **Pergunta fixa (regra de 02/12/2026): « Quantos planos (1 ou 2) e a saída será popup com desconto normal ou ROLETA? »** Sugestão padrão: **1 plano → roleta (prêmio = o plano único)**; **2 planos → popup de saída normal (Básico com desconto)**; roleta nos 2 planos só se ela pedir (prêmio = o Básico). Registrar a resposta em `OFERTA.md`/`FUNIL.md` (valor da saída incluso) e no plano da página. Variantes: `low-pagina/modelos/modelo-padrao/variantes/` (regras 23-24 do README).
- 🛑 Mostro tudo por extenso e pergunto cada pendência (valores, checkout, garantia, bônus, título, elenco).
- ✅ `OFERTA.md` + `FUNIL.md` com "aprovada em AAAA-MM-DD" + `ATIVOS.md` § 7 · `CLAUDE.md` + `STATUS.md` da oferta.

**PASSO 5 — Visual** (`low-pagina` § 2a · `gpt-imagem-playwright` em **chat temporário**)
- 🛑 Pergunto: *"Mantemos o visual dele ou mudamos um pouco (cor e toque leve, mesma essência)?"*
- Mudar → ofereço **3 variações de paleta** (mesmos elementos dele, fundo claro) por extenso → opção de gerar
  as 3 **em cima do mockup do plano completo dele** → 🛑 ela escolhe.
- ✅ `DESIGN-SYSTEM.md` (tokens, fontes, **imagem-guia**, "Aprovado pela pessoa: data").

**PASSO 6 — Copies da modelagem** (`low-modelador` etapa 2, local: prompts 2A/2B/2C)
- Só depois do Passo 4 aprovado. Direção = tudo da `OFERTA.md`/`FUNIL.md` (planos, valores, bônus, plano da página).
- Faço: oferta modelada · **página seção a seção (copy final)** · **banco de ângulos e ganchos** · copies de anúncio
  (texto principal + título) · comprador reagindo à nossa. Base: ficha/funil/plano aprovados + anúncios do original
  já lidos. **Roteiros e peças da leva NÃO saem aqui** — saem no Passo 14 (`criativo` C2), depois da página e do MVP
  (o demonstrativo precisa do produto real), com as referências de criativo escolhidas no C1.
- 🛑 Mostro por extenso, com tradução PT.
- ✅ `pesquisa/modelador-<data>-etapa2.md`.

**PASSO 7 em diante — Produção** (um por vez, mesma regra de ✅)
| Passo | O quê | ✅ | Skill |
|---|---|---|---|
| 7 (E3) | Página com o visual do Passo 5 e o plano do Passo 4 | `site/` no ar **+ `qa-layout.js` ok + `qa-performance.js` APROVADO colado no `STATUS.md`** (página sem prova de velocidade não é ✅) | `low-pagina` (9b, 9c) |
| 8 (E4) | Entregável: texto inteiro → primeiras páginas → 🛑 aprova → MVP | `produto/` | `low-entregavel` |
| 9 (E5) | Imagens da página: lote com a imagem-guia anexada | imagens plugadas | `imagens-pagina-low` |
| 10 (E6) | Área de membros | `/painel` + PDF | `area-membros-netflix` |
| 11 (E7) | Peças do funil (upsell/downsell/final: **playbook Escada** `low-upsell-app/references/PLAYBOOK-FUNIL-Escada.md`) | peças no `/painel` | `low-funil` · `low-entregavel` |
| 12 (E8) | Checkout — **produto + oferta de membro separada no mesmo ato**, links registrados na oferta e ligados na área (checklist: `references/CHECKLIST-PRODUTO-NOVO.md`, passos 4–6) | oferta no gateway + tabela `peça · produto · oferta funil · oferta membro · checkout · preço` | `low-checkout` |
| 13 (E9) | Gates no ar (eventos, **performance**, download, checkout) | prova no `STATUS.md` | `low-gates-no-ar` |
| 14 | Criativo — começa SEMPRE pelo **C0** da `criativo` (mostra banco do Passo 6 + criativos do original + refs de outros → 🛑 usar o quê / buscar novos com termos por idioma → 🛑 por anúncio: modelar o vídeo ou entender o padrão) | `criativos/FONTES-<data>.md` → leva aprovada | `criativo` |
| 15 | Tráfego: teste (1-1-3) → **BidCap pela skill `bidcap`** (`/bidcap <oferta>`: validados + antigos <3× o lance + remix/variações novas, 1 conjunto = 1 ângulo ~5 criativos, meta 30–35, **só vídeo**, lance «bons 7d» +20%) → corte/escala. **Sempre no rascunho.** Mapa: `references/TRAFEGO.md` | proposta aprovada → rascunho montado **+ `OFERTAS/<slug>/BIDCAP.md` atualizado** | `bidcap` · `gestao-de-trafego` · `metodo-franklim-gui` · `meta-ads-mcp` · `trackeador` |

## 2b. Classificar tudo que for salvo — NOSSO × DESCARTADO × CONCORRENTE (regra fixa, 05/11/2026)
Causa de erro real: um agente usou a capa azul (descartada, igual à da concorrente) num take porque o arquivo se chamava
`capa` e estava na pasta de uso. Nada dizia qual era a oficial. Por isso, **todo arquivo que a sessão cria, recebe ou
muda tem um dono**, e o dono fica escrito em `OFERTAS/<slug>/ATIVOS.md` (modelo: `MODELOS/_MODELO-ATIVOS.md`):
| Dono | Onde fica | Pode virar produto/referência? |
|---|---|---|
| **NOSSO** (oficial ou em teste) | pastas de uso (`produto/`, `site/`, `criativos/`…) + linha na seção 1 do `ATIVOS.md` | só se `OFICIAL` |
| **DESCARTADO** | `_descartado/AAAA-MM-DD-<motivo>/` na raiz da oferta, ou apagado — **nunca na pasta de uso** | nunca |
| **CONCORRENTE** | só `pesquisa/referencia/` ou `criativos/**/ref-original/` | só como referência de composição/ideia, nunca como arte nossa |
Regras:
1. **Antes de anexar/usar** capa, mockup, imagem-guia, persona ou página como referência: ler `ATIVOS.md`. Item fora da seção 1
   como `OFICIAL` = não usa. **Nunca escolher arquivo pelo nome** (`capa`, `guia`, `kit`, `v1`).
2. **Pessoa aprovou algo novo** (nova capa, persona, visual) → mesma resposta: grava na seção 1 (`OFICIAL`, data) e move o antigo
   para a seção 2 (+ `_descartado/`). Gerou e ainda não aprovou = `EM TESTE`.
3. **Pessoa descartou** → move/apaga na hora e registra motivo. Descartado que ficou na pasta de uso é defeito.
4. **Material do concorrente** entra na seção 3 (quem, link, o que pegamos, o que não) e nunca fora de `pesquisa/referencia/`.
5. **Criativo**: cada peça tem linha na seção 4 (modelada de qual item da seção 3, estado, arquivo final). Gerou take → registra
   `gerando`/`aprovada`/`reprovada` junto com a aprovação da pessoa, não depois.
6. Sem `ATIVOS.md` na oferta → o `abrir.py` avisa; criar a partir do modelo ANTES de gerar qualquer imagem do produto.
7. Imagem que mostra o produto = conferida contra o `OFICIAL` (cor, arte, texto) antes de mostrar à pessoa.

## 3. Regras que valem em toda etapa (só estas; o resto mora na filha)
- **Processo padrão de criativo (Lua, 10/12/2026): imagem = KIE, vídeo = Muse.** Vale para toda oferta e substitui o KIE de vídeo como padrão (o KIE de vídeo, o Flow, o GPT Playwright e o KikiVoice ficam de reserva, com aviso à pessoa). Exceção: take do entregável com texto miúdo = Flow 720p. Detalhe em `criativo/SKILL.md` (topo) e `criativo/references/SETUP-GERACAO.md`.
- **Gerador de clipe de vídeo = Muse (regra de 08/12/2026):** skill `muse-video` no lugar do Flow/KIE no dia a dia (colar a imagem no chat, duração = tempo da fala, sem respiro). Peça «usa o Muse» → `muse-video`.
**Oferta espelho de idioma («é o mesmo produto do meu de <país>, só em outro idioma») = `references/OFERTA-ESPELHO-IDIOMA.md` (regra de 01/12/2026).** **Se a pessoa disser «não só traduza, adapte culturalmente» → `references/ADAPTACAO-CULTURAL-MERCADO.md` (06/12/2026): estrutura continua espelhada, conteúdo vira do mercado; hora local e feriados por script, âncora cultural por mês, briefing em arquivo, conferência do orquestrador antes de gerar imagem.** Scripts: `scripts/gerar-base-mercado.py` (hora local + feriados) e `scripts/conferir-adaptacao.py` (conferência). Delegação: caminhos absolutos no prompt; Codex sem cota → pane Claude (dizer à pessoa); conferir a origem intocada (`find -newermt`). A oferta de origem é a fonte de texto, página e entregável; tudo é tradução fiel com diff contra a origem, e o revisor compara com ela. Edição derivada de OUTRA versão, página adaptada por troca de strings, arte/legais no idioma antigo ou pixel da origem herdado = reprovado. Caso real: Oferta Exemplo E.
- **Preço/deg e oferta de membro = `_skills/low-ticket/references/ESCADA-DE-PRECO.md` (fonte única, 23/11/2026).**
  Piso internacional **2,90**; degraus **2,90 → 3,90 → 4,90 → 5,90 → 7,90 → 9,90 → 12,90**; equivalência
  BR→internacional por **posição na escada** (não câmbio); oferta de membro = **1 degrau abaixo do MENOR preço do
  item no funil (bump incluso), piso 2,90, e nunca sobe se já existe** — **sempre a mais barata** do item. BR mantém a tabela
  em R$ (piso de membro R$ 9,90). Nenhuma skill repete esse número: aponta pra cá.
- **Produto novo ou peça nova = `references/CHECKLIST-PRODUTO-NOVO.md` (fonte única, 23/11/2026).** Passo a passo
  obrigatório com a **prova** de cada passo, do principal ao app/assinatura: escolha (pesquisa/clone) → preço pela
  escada → entregável em imagem → **gateway com a oferta de membro separada no mesmo ato** + links registrados →
  servidor/Dockerfile/download por SKU → card da área → funil pós-compra → publicar com OK e prova no ar → registrar.
  Produto que já existe e falta peça: usar o mesmo checklist como lista do que falta (`auditar-entregaveis-oferta`).
- **Europa = página e copy neutras quanto a religião (regra de 09/12/2026):** oferta para país europeu não leva sabbat, ritual, bruxa, altar, grimório, cristais, deusas, signos «mágicos» na página (copy, alt, capas de bônus, galeria, loops, foto de uso). A Meta marcou o <Oferta Exemplo> como «Religião» e a revisão passou só depois de neutralizar. **Só PÁGINA: criativo segue livre.** Receita, tabela de trocas e script: `references/EUROPA-NEUTRALIDADE-RELIGIOSA.md`.
- **🔒 Oferta em francês roda em FRANÇA, BÉLGICA, CANADÁ e SUÍÇA, nunca só na França (regra de 10/12/2026: «sempre que eu falar que vou fazer uma oferta em francês, são esses os países que eu vou rodar»).** Todo criativo (fala, legenda, texto na imagem), `anuncio.md`, copy de página, ficha e briefing dessas ofertas fala para a francofonia: sem «en France», «<Oferta Exemplo>ançais», «heure de Paris», «Paris», «les Françaises», feriado ou tradição só da França, nem frase que prenda a oferta a um país. Usar «vous», «où que vous soyez», «francophone» e referências neutras. Se o produto traz algo de um país (ex.: fases da Lua calculadas em hora de Paris), o criativo promete «les phases de la Lune» sem citar a cidade. Idioma que não é francês: perguntar à pessoa em quais países a oferta roda antes da 1ª leva e registrar em `OFERTA.md` (campo «Países»). Remix de peça antiga herda a regra: trocar o trecho de país antes de gerar a voz.
- **Domínio de oferta nova (regra de 03/12/2026): sempre `.online`; nome internacional é PREFERÊNCIA (não obrigação); outro idioma = subdomínio.** Dar preferência a nome que funcione em PT/ES/EN (ex.: Oferta Exemplo I), sem acento nem idioma no nome, mas se não der pra ser internacional sem perder clareza, vale o nome local (a pessoa aceita, 03/12/2026); versão em outro país vai em `es.<dominio>.online`, `en.…`, `fr.…`, nunca domínio novo por país. Compra na **<provedor-de-e-mail> da <ORGANIZAÇÃO>** (oferta <ORGANIZAÇÃO>) e DNS na **Cloudflare da <SÓCIO>**; **só se compra com aprovação EXPLÍCITA da pessoa do nome e do preço** (dizer 1º ano e renovação). Passo a passo: skill `low-<provedor-de-e-mail>`; dados de registro e domínios comprados: `_memoria/<ORGANIZAÇÃO>-registro-dominio.md`; preferência: `_memoria/preferencias.md`.
- **Gerador de imagem e vídeo (regra de 03/12/2026): KIE por CLI primeiro; depois o mais barato (GPT Playwright e Flow).** **Exceção (Lua, 06/12/2026): take do entregável = sempre Flow 720p, 5 a 7 s, nunca Grok** (`criativo/references/GERADOR-KIE.md`, fim do arquivo). Modelo/resolução por tipo de peça, preço, tamanho para impressão A4, teste de 1 peça aprovado + custo/tempo ditos antes de qualquer lote e storyboard antes de vídeo: `_skills/criativo/references/GERADOR-KIE.md` (fonte única; manter atualizada). Entregável A4 = página-imagem 1240×1754 dita no prompt (`low-entregavel`).
- **Pixel + script do Trackeador numa página (regra de 07/12/2026):** são duas peças. `fbq('init','<dataset do Meta>')` + PageView, e o script `…/api/pixel?pixel=<uuid do cadastro do pixel NO DASHBOARD DESTA oferta>` (uuid de `trackeador --org <org> pixel list`; não é o id do Meta; sem `?pixel=` o Trackeador se perde quando o mesmo dataset está em mais de um dashboard). O agente PODE cadastrar o pixel do dashboard (`pixel create … --dashboard <oferta>`), mas **só depois do "sim" explícito da pessoa**; é **etapa obrigatória do ir ao ar**, na mesma pergunta de cadastrar a conexão e LIGAR o envio (CAPI) — ligar o envio é confirmação própria, nunca automática; token do pixel nunca no chat. Receita completa: skill `trackeador` › « Instalar numa página »; gate: `low-gates-no-ar` › Gate 0c. Valores da oferta moram em `OFERTA.md`/`_memoria/`, não nas skills.
- **Fatos antes de cadastrar:** gateway, conta, código, webhook, domínio e **organização do Trackeador** — conferir no
  índice (seção Fatos). Nunca de cabeça. Todo comando `trackeador` que cria algo leva `--org` explícito.
  Incidente <Oferta Exemplo> (04-06/11/2026): a oferta nasceu na organização errada, e a venda chegou órfã.
- **Webhook de medição (Trackeador) com TODOS os eventos, em qualquer checkout** (Hotmart, Wiven, Mundpay, Zenith,
  GG, próprio): aprovada, recusada/cancelada, expirada, boleto/aguardando, atrasada, abandono, reembolso, chargeback.
  Só "aprovada" = tentativas somem do Trackeador. Regra 09/11/2026. Entrega (`/painel`) segue só o que libera/tira acesso.
  **Reforço (regra de 12/11/2026): NENHUM checkout sai marcando só alguns eventos — todo webhook de medição marca TODOS os eventos que o gateway oferece** (Hotmart: « Todos », incluindo « Abandono de carrinho »; Mercado Pago: tópico Pagamentos + conferir `trackeador checkout eventos <conexão>` até não faltar nenhum; demais: lista que o mesmo comando mostra). Checkout novo, gateway novo ou webhook editado: rodar `trackeador checkout eventos <conexão>` e só dar por pronto sem « faltam ».
- **IC só quando vai pro checkout, no pixel Meta e no Trackeador (regra de 10/11/2026):** botão que só abre o popup Básico→Completo = 0 IC; clique que leva ao checkout (Completo barato ou Básico no popup, Completo ou saída na página) = 1 IC. Gate obrigatório antes de entregar pixel: `low-gates-no-ar` › regra fixa do topo + Gate 1.
- **Bump « Upgrade Básico → Completo » SEMPRE (regra de 12/11/2026):** toda oferta tem plano Básico e Completo, e **todo checkout do Básico (e da Saída) leva o bump de upgrade, 1º da lista, desmarcado, só nesses planos** (servidor ignora nos demais), preço-âncora pela tabela de `low-funil` (valor pela `ESCADA-DE-PRECO.md` §4b: em ARS o bump de upgrade é 2.900), libera só o que o Completo tem a mais; item possuído nunca à venda no `/painel`. Oferta sem ele = checkout incompleto. Qualquer gateway (Hotmart: produto próprio; checkout próprio como o Mercado Pago: SKU `ob-upgrade`). Detalhe: `low-funil` › Upgrade.
- **Bump e upsell SEPARADOS no tracker, em TODO checkout (regra de 19/11/2026):** o tracker tem que mostrar front, bump e upsell como linhas próprias com valor próprio, não só o produto básico. Achado: Mercado Pago mandava bump dentro do mesmo pagamento e o painel só mostrava o básico; o mesmo risco existe no premium internacional (espelho `generic`), Mundpay, Kirvano e Cooud. Antes de cadastrar qualquer checkout, ler `references/CHECKOUT-BUMP-UPSELL.md` (matriz por gateway, contrato do premium, prova com `trackeador bumps`/`produtos papel`/`doctor`). Checkout sem a prova = não pronto.
- **Funil de upsell e order bump em TODA oferta de entrada (regra de 10/11/2026):** Básico, **Completo, Upgrade e Saída/popup** (e combos) têm cada um **funil de vendas ATIVO** (entrada → upsell → downsell → obrigado) e os **mesmos order bumps** no checkout, **inclusive a oferta de Saída**. O funil serve **cartão, PayPal, Apple Pay e Google Pay** (boleto/Pix desligados). Antes do tráfego e todo dia de tráfego: conferir pela API/tela da Hotmart (status do funil, bumps no checkout de cada `off=`, planos do app). Procedimento e script: `_skills/low-upsell-app/references/CHECKLIST-UPSELL-QUALQUER-OFERTA.md` § « Verificação POR OFERTA DE ENTRADA ». Caso: <Oferta Exemplo>, funil do Complet achado desligado em 10/11.
- **Checkout (regra de 10/11/2026) — depende do tipo, nova ou existente:**
  - **Checkout PRÓPRIO / premium** (a oferta usa `checkout-premium`): sai pronto no modelo `modelos/checkout-base/index.html` (cópia da <Oferta Exemplo>) — timer 10 min regressivo que reinicia a cada entrada · selos "acesso imediato por e-mail" (cinza, esquerda) + garantia (verde: BR 7 dias, internacional 15) · seta pequena no rodapé do banner · confiança em ícone preto + texto · fluxo e-mail → bumps → forma de pagamento → botão de compra · total recalcula ao marcar bump · **pedido/cobrança criado UMA vez, só no clique em comprar**.
  - **Checkout de gateway** (Hotmart, Wiven, Mundpay, Cooud, Zenith, GG, Cakto, Stripe): NÃO é o modelo premium. Aplica o que o gateway permitir do mesmo padrão (timer 10 min que reinicia, texto do timer, garantia 7/15, acesso imediato por e-mail, banner) seguindo o bloco "Padrão de checkout da casa" da skill do gateway; o que o gateway não deixar configurar, avisar a pessoa. Azul de confiança é só Hotmart.
- **Tráfego só depois do `low-gates-no-ar` inteiro**, inclusive o aviso de venda 2xx nos 2 destinos e o link
  do checkout levando a sessão. "Configurei" não é prova.
- **Teste por ângulo (regra de 09/12/2026):** teste de criativo novo = **1-3-9** (3 conjuntos, cada um 1 ângulo + 1 página + 3 criativos de formatos diferentes, imagem e vídeo podem misturar; «1 ticket e meio») ou **3 × 1-1-5** (3 campanhas, cada uma 1 ângulo + 1 página + 5 criativos; «meio ticket em cada uma»). Ângulo validado vira mãe + página + 5 remix. Teste novo prefere ângulo novo (no 1-3-9 mínimo 2 conjuntos novos); ângulo sai dos top criativos do anunciante modelado e, faltando, das dores do público. Oferta nova: já planejar ângulo, página e criativos juntos. Regra: `criativo/references/TESTE-POR-ANGULO-ESTRUTURAS-1-3-9-E-1-1-5.md`.
- **Um ângulo = uma página, registrada e ligada ao anúncio (regra de 10/12/2026):** ângulo diferente que sobe ganha página própria num subcaminho do site da oferta; a narrativa da página vem do criativo mãe do ângulo (em teste ou validado), e se outro criativo do mesmo ângulo validar com CPA menor ele vira a mãe e a página é adaptada à narrativa dele; remix do mesmo ângulo reusa a página; o par «ângulo → página» mora em `<oferta>/PAGINAS-POR-ANGULO.md` (modelo em `MODELOS/`) e o `anuncio.md` de cada peça traz a seção `## Página do ângulo` com o link do anúncio. Regra completa: `references/PAGINA-DE-ANGULO-E-CHECKOUT-PROPRIO-TRACKEADOR.md` § 11.
- **Página por ângulo de criativo vencedor + checkout do Trackeador só nela + webhook de saída que libera o painel (regra de 07/12/2026):** `references/PAGINA-DE-ANGULO-E-CHECKOUT-PROPRIO-TRACKEADOR.md` (ordem, onde publicar, pixel, bônus «de X por GRÁTIS», receita do webhook, lição do caderno em branco). Formatos/motion: `criativo/references/FORMATOS-ABERTURA-REMIX-E-MOTION.md`.
- **Entregável nunca é HTML/código:** sempre imagem A4 do GPT com a referência visual. Item de fazer/imprimir
  (exercício, pôster, folha, checklist) = **página própria** depois da explicação.
- **Variação/remix de vídeo vencedor só pelo procedimento do remix (regra de 18/11/2026):** ler `criativo/references/VARIACAO-VIDEO-VENCEDOR.md` e `criativos-validados.md` antes de qualquer gancho/prompt/geração; ficha com mãe, tipo de gancho, mudança de corpo e de CTA aprovada pela pessoa. Nunca gancho escrito do zero. Regra completa: `criativo` § 3.
- **Criativo VALIDADO = anotar na hora (regra de 18/11/2026):** toda vez que a pessoa disser quais criativos são os novos validados/vencedores, gravar em `OFERTAS/<slug>/criativos-validados.md` (data, ID, formato, gancho, mãe) ANTES de qualquer outra coisa, e usar esse registro como base da próxima leva (variar o que validou, não repetir o que não validou). Procure os validados anteriores no mesmo arquivo e no plano da leva; se faltar, pergunte.
- **Onde cada criativo rodou (regra de 22/11/2026):** `OFERTAS/<slug>/USO-CRIATIVOS.md` = mapa BidCap × campanha normal × nunca. Criativo pode rodar nas duas sem refazer; o que já rodou em volume maior não sobe de novo; peça pronta que nunca rodou numa delas é reaproveitada antes de gerar nova. Registrar na hora ao subir. Regra completa: `criativo` § 3 · modelo `MODELOS/_MODELO-USO-CRIATIVOS.md`.
- **BidCap registrada na oferta (regra de 22/11/2026):** todo criativo que sobe na BidCap (remix, variação, antigo reaproveitado, ângulo novo) tem linha em `OFERTAS/<slug>/BIDCAP.md` (conjunto, ângulo, balde V/A/T/N, mãe, post ID, onda, estado, resultado); config fixa em `_skills/bidcap/references/CONFIG-PADRAO.md`, modelo em `MODELOS/_MODELO-BIDCAP.md`. **BidCap = só vídeo** (imagem só animada em mp4). O método Franklim é o jeito da casa de montar BidCap: passo 15 chama a skill `bidcap`, não monta por fora.
- **Take do Flow do entregável não se regenera (regra de 02/12/2026):** cenas do Flow de takes do entregável e takes falados da expert que já existem no banco são reaproveitados; só se gera/regera Flow quando a pessoa pedir. Regra completa: `criativo` § 3.
- **Ofertas já ativas:** não migrar pro fluxo novo sem a pessoa mandar.
- **Fecho de toda sessão:** `low-ticket-salvar` — `STATUS.md` da oferta, ficha e índice atualizados. Regra nova
  da pessoa → arquivo certo + linha no `INDICE.md`. Esta skill só guarda o passo a passo; detalhe vai na filha.

Plano completo e mapa do que vem de onde: `CONHECIMENTO/PLANO-SKILLS-LOW-TICKET-V2.md`.


## 2c. `ATIVOS.md` ganha 3 seções fixas (12/11/2026 · 14/11/2026)
- **🔒 Padrão geral de geração, toda oferta (regra de 22/11/2026): material em cena (takes do Flow, expert segurando, qualquer imagem) = caderno ESPIRAL físico; em geral nunca folha solta; exceção só em cena muito específica declarada na ficha (ex.: várias páginas espalhadas). Não precisa registrar nada na oferta (`criativo` § 4).**
- **Seção 5 — Forma física do material em cena:** formato, encadernação (espiral única: no meio quando aberto em dupla, na direita quando aberto em uma página só; bloco por extenso em `criativo/references/MAOS-E-REFERENCIA-EM-OUTRO-IDIOMA.md` § 4), espessura, capa full-bleed (sem margem branca), referência de capa plana rente, e o que NUNCA aparece em cena (proibidos). Todo prompt de cena copia daqui.
- **Seção 6 — Personagens base (só rosto):** arquivo de cada rosto base, quem é homem/mulher, quais peças usa e que só o rosto vale (roupa, objetos e cenário mudam por cena). Fonte dos prompts de abertura aprovados.
- **Seção 7 — Elenco do produto (personagem / expert / voz), fixo por produto E idioma** (regra fixa, 14/11/2026): EXPERT (quem criou o material) · UGC (a pessoa/cliente) · NARRAÇÃO (voz fixa) — cada um com imagem de referência (caminho), voz (nome/clone + amostra) e peças que usa. Nunca puxar pessoa/expert/voz de outro produto, nem do mesmo produto em outro idioma. Oferta nova: o elenco é DEFINIDO na E2 (`low-ficha-oferta` 2d). Oferta existente: conferir/ajustar antes de qualquer leva. Item faltando = `FALTA — pessoa define`, não gera. Regra completa: `criativo/references/PERSONA-EXPERT-VOZ-POR-PRODUTO.md`.
Modelo atualizado: `MODELOS/_MODELO-ATIVOS.md`. Regras de cena em `criativo` § 4.

**REGRA DURA DE ENTREGÁVEL (regra de 06/12/2026):** em qualquer geração de entregável em imagem: avaliar o prompt → gerar 1 página de cada tipo → **passar para a pessoa revisar e esperar o OK** → só então o lote em fatias. Detalhe em `_skills/low-entregavel/SKILL.md` § «REGRA DURA E PERMANENTE». Vale mesmo com «faz você diretamente» e crédito recarregado.

**REFERÊNCIA NO IDIOMA CERTO (regra de 06/12/2026):** se a página/imagem de referência está em outro idioma, o 1º trabalho é montar as próprias referências no idioma certo (1 imagem-guia por tipo, aprovada pela pessoa) e gerar o resto em cima delas; nunca usar a ref de outro idioma para gerar o texto final. `_skills/low-entregavel/SKILL.md` § PASSO 0.

**Gates do entregável em imagem (regra de 06/12/2026):** guia aprovada por tipo · OCR (`conferir-pagina.py`) · lote só com confirmação explícita (páginas + créditos) · nunca regerar sozinho · texto nunca por código (dividir em 2 páginas). Detalhe: `low-entregavel/SKILL.md` no topo das «Regras fixas».

**Espelhar produto validado para outro país (regra de 06/12/2026): o visual NUNCA muda**; muda só idioma/texto/mercado. Entregável em imagem: testar 2 jeitos com 1 página (A direto com a página da origem; B base sem texto + texto novo). `low-entregavel/SKILL.md` § «ESPELHAR PRODUTO VALIDADO».
