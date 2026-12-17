---
name: low-gates-no-ar
description: Etapa E9 do sistema LOW-TICKET — prova no ar que a oferta está pronta pra tráfego: eventos do pixel, download do PDF na área de membros e checkout (preço, banner, webhooks). Use antes de liberar tráfego e depois de qualquer mudança em página, painel, servidor, preço, SKU ou webhook.
---

# low-gates-no-ar — E9, prova no ar

> **REGRA FIXA (reforçada 10/11/2026) — IC SÓ QUANDO A PESSOA VAI PRO CHECKOUT, no PIXEL META E no TRACKEADOR.** Gate obrigatório antes de dar o pixel/tracking como entregue, em toda oferta.
> - Botão do Básico que só **abre o popup** de upgrade pro Completo mais barato: **0 IC** (nem `fbq`, nem `/api/track`).
> - Dentro do popup: o clique em "quero o Completo mais barato" **ou** em "sigo com o Básico" leva ao checkout: **1 IC** com o valor daquele botão.
> - Na página: clicar no Completo ou no botão da oferta de saída que leva ao checkout: **1 IC**. O popup de saída **aparecer** = 0 IC.
> - Conferir os DOIS lados em cada clique: request `facebook.com/tr` (ev=InitiateCheckout) **e** envio do Trackeador (`/api/track`/`/api/collect`). Um lado certo e o outro disparando no botão do popup = reprovado.
> - Prova: `node scripts/audit-eventos-pagina.cjs` (Gate 1) com contagem por botão colada no `STATUS.md`. Sem essa prova, não se diz "pixel entregue".

Nada vai pra tráfego sem os gates (eventos, página leve, download, checkout) com **prova colada** no `STATUS.md` da oferta. Nunca "deve estar funcionando".
**🔒 PRODUTO NOVO, CLONADO OU DE TESTE DE PREÇO (`cg produtos clonar`, `t790`, `-teste`, página `/offre`…) NASCE FORA DOS FILTROS DOS WEBHOOKS (regra de 12/12/2026). Os webhooks de SAÍDA do Trackeador (entrega/painel e medição) filtram por produto (`product_ids` = `checkout.id` de `cg links <slug> --json`); clone não entra sozinho, vende e NÃO libera acesso (caso FR `/offre`, produtos `cal-mag-fr-t790-*`: vendia sem entregar e sem upsell). No MESMO ato de criar/clonar: (1) `trackeador webhooks editar <id> --produtos <ids antigos + novos>` em TODOS os webhooks de entrega e de medição da oferta; (2) `cg funil <slug> ligar --upsell … --downsell …` igual ao produto de origem; (3) conferir `cg produtos status <slug> --entrega webhook` = «Compra aprovada… sim» + linha «Webhooks:»; (4) rodar `_skills/low-checkout/scripts/gate-pt-hotmart.py` (G8 = entrega, G6 = funil; `--sem-hotmart` para oferta só no Trackeador, ex. FR). Produto sem esses 4 itens não pode receber tráfego nem link de página.**

**Oferta de Portugal (híbrida Hotmart + Trackeador), pessoa 12/12/2026: gate extra obrigatório** `_skills/low-checkout/scripts/gate-pt-hotmart.py` (combos sem FALTA, escada de saída em oferta visível, valor Hotmart = Trackeador, códigos no painel, página × Trackeador, funil). Saída ≠ 0 = não vai pra tráfego. Detalhe: `low-checkout` passos 5 e 9.

## Gate 0 — Domínio autorizado no pixel Meta (antes de liberar tráfego)
Aprendido com a pessoa em 06/11/2026, na primeira operação do <Oferta Exemplo> FR. Vale para toda oferta nova e depois de trocar domínio/pixel.

- Abrir o **conjunto de dados correto**, conferir seu ID contra o pixel instalado e acessar **Configurações → Permissões de tráfego — Sites**. Conferir também o **Diagnóstico**, especialmente “Confirme o domínio que pertence a você”.
- Confirmar o domínio público exato da oferta na lista de permissão. Reabrir/recarregar e comprovar que ficou salvo. Havendo outros domínios legítimos do mesmo funil, conferir cada um antes de restringir a lista: tudo que ficar fora será bloqueado. Nunca autorizar o domínio compartilhado inteiro (`pages.dev`) para resolver um aviso de um único projeto.
- `localhost`, `127.0.0.1` e URLs temporárias de desenvolvimento **não são o domínio público da oferta**. Um evento listado com essa origem é evidência de um envio anterior, não prova de que o site esteja hospedado localmente. Não autorizar essas origens no pixel de produção; investigar o registro sem inventar a causa.
- Esta confirmação de **permissão de tráfego do conjunto de dados** é diferente da verificação de propriedade por DNS no portfólio empresarial. Não afirmar que uma substitui a outra, nem presumir que o aviso sozinho prove bloqueio de todos os eventos anteriores.
- Registrar no `STATUS.md`: ID do conjunto, domínio autorizado, data e evidência da configuração persistida. Sem conferir esse gate, não declarar a oferta pronta para tráfego.

## Gate 0c — Pixel cadastrado no dashboard + script com `?pixel=` + PERGUNTA obrigatória (regra de 07/12/2026)
Agentes se atrapalharam ao instalar pixel e script numa página (Oferta Exemplo E/PT). Receita única, passo a passo e comandos: skill `trackeador` › « Instalar numa página: pixel do Meta e script do Trackeador são DUAS coisas ». Aqui só o gate; **dado da oferta (organização, dashboard, uuid, dataset) mora no `OFERTA.md`/`_memoria/` da oferta**, nunca nesta skill.
1. **Duas peças, nunca trocadas:** `fbq('init','<dataset do Meta>')` **e** `<script src="https://<instância>/api/pixel?pixel=<uuid do cadastro no dashboard DESTA oferta>" async>`. O uuid vem de `trackeador --org <org> pixel list` (coluna ID da linha cujo dashboard é o da oferta), **não** é o id do Meta. Script sem `?pixel=` = reprovado. O Trackeador dispara o PageView. Retire o `fbq('track','PageView')` manual.
2. **Dataset reaproveitado de outra oferta:** vincule o cadastro existente ao dashboard da oferta com `trackeador pixel ligar <pixel> --dashboard <oferta>` após confirmar o vínculo. Para um dataset novo, siga para o passo 3.
3. 🛑 **Pergunta obrigatória à pessoa, numa só vez, antes de ir ao ar** (mesma pergunta onde se oferece cadastrar a conexão de checkout e ligar o envio):
   - **(a) Cadastrar o pixel do dashboard?** Mostre por extenso: organização · dashboard · nome do cadastro · id do dataset. O agente **pode** rodar `trackeador --org <org> pixel create … --dashboard <oferta>`, mas **só depois do "sim" explícito**. Sem "sim", nada é criado (nem com `--yes`).
   - **(b) Cadastrar a conexão do checkout?** (dados em `_memoria/contas-e-codigos.md`).
   - **(c) LIGAR o envio (CAPI) da conexão?** Só com confirmação própria e explícita, **nunca** junto do "sim" do cadastro e nunca automático. Hoje cada conexão nasce desligada; diga qual está desligada e o que isso significa (a venda aparece no painel, mas o Meta não recebe a compra).
4. **O token do pixel nunca passa pelo chat.** A pessoa cola no painel (Config → Pixels) ou ele vem de variável de ambiente já configurada (`--token-file`). Token colado na conversa = vazado.
5. **Prova no `STATUS.md`:** `curl` da página no ar mostrando `?pixel=<uuid do dashboard da oferta>` e o `fbq('init')` com o id do Meta certo (todas as páginas que têm o script, legais inclusas) · `trackeador pixel list` com o cadastro ligado ao dashboard · `trackeador capi status` com o estado real do envio · a resposta da pessoa às perguntas (a)(b)(c). Nenhum evento de teste a pixel de produção.

## Gate 0b — Hospedagem: página no Cloudflare Pages IDÊNTICA à origem (regra de 29/11/2026)
Toda oferta nova hospeda a **página/legais/assets no Cloudflare Pages** (borda) e o **dinâmico no Coolify**
(regra em `_skills/low-pagina/SKILL.md` § 8b). Antes de liberar tráfego e **depois de qualquer mudança de
página**, provar:
- **HTML do Pages == HTML da origem**, byte a byte, nas páginas publicadas (home + legais). O
  `pages-proxy/publicar-estatico.sh` já compara **antes** (aborta se divergir) e **depois** do deploy; colar a
  linha final do script no `STATUS.md`.
- **Só o dinâmico na origem:** `/painel`, `/api` (401/404 conforme a rota), `/offre-app`, `/app`, webhooks e
  `Range` do MP4 respondendo pelo domínio público; `img/` servido do Pages (`cache-control` imutável).
- **Mudou a página = publicou no Coolify E na Cloudflare via script.** Uma versão só num dos lados = gate
  reprovado (versões divergentes). Rollback do Pages guardado (ID impresso pelo script) e **testado** uma vez.
- Se o servidor injeta algo por visita (UTM/idioma/pixel/variante), a página **não** pode ser asset fixo —
  conferir antes de hospedar e registrar a decisão.

## Gate 1 — Eventos da página

Rode `trackeador verificar-site <url>` com navegador. Ele carrega o SDK do Meta e intercepta os eventos. Exija um PageView por carga por dataset, com o mesmo ID na coleta do Trackeador e no Meta. Se precisar simular botões específicos, use também o script da raiz LOW-TICKET:
`node scripts/audit-eventos-pagina.cjs <url> '<botão direto ao checkout>' '<botão que só abre popup>' '<botão dentro do popup>'`
(iPhone; cenários com UTM, só com `fbclid` e popup). Esperado: PageView e ViewContent na carga; 0 IC no botão do popup;
1 IC com `value`/`currency` e `eid` em cada botão que navega; e a URL do gateway com `utm_*` + id da visita.
Colar no `STATUS.md` a linha de cada evento.
**Página não dispara IC/ViewContent/AddToCart próprio** quando o Trackeador já cuida do botão. Duplicata vista no nicho FR
(06/11/2026): 2 ViewContent por carga.

Antes de abrir a página para QA, interceptar/bloquear os envios ao Meta (`facebook.com/tr`, Graph/CAPI), `/api/track` e `/api/collect`, inclusive beacons/noscript. Capturar o request bloqueado comprova geração, **não** aceite/atribuição pelo Meta. Para provar ingestão, usar somente o dataset de teste dedicado conforme a skill `trackeador`; `test_event_code` não isola um evento do dataset de produção. Nunca testar o pixel de produção em `localhost`.

Capturar requests `facebook.com/tr` no ar (headed + rede, skill `trackeador`):
- PageView ao carregar · cada etapa do quiz (se tiver) · outros eventos da página;
- **InitiateCheckout só quando a pessoa é MANDADA pro checkout** (regra de 05/11/2026), com `value` e `currency` certos do
  mercado. Testar clicando de verdade, um fluxo por vez, e contar os IC:
  · botão que só ABRE popup (Básico → upgrade) → **0 IC** (popup abre, URL não muda);
  · cada botão do popup que navega (upgrade / "non merci, sigo com o básico") → **1 IC**, com o valor do próprio botão;
  · botão do plano caro que vai direto → **1 IC**;
  · popup de saída: APARECER = 0 IC; o clique no botão dele que navega = 1 IC;
  · back/scroll/modal = 0 IC.
- Conferir a identidade nos dois lados: ID Meta correto no request e pixel correto no payload do Trackeador. Instalar o loader com `?pixel=<UUID cadastrado no Trackeador>` para não depender de encontrar o `fbq('init')` em uma fila que o SDK já pode ter consumido. Testar também o SDK Meta carregando antes do loader.
- **Correspondência do Purchase/CAPI:** conferir preservação de `fbclid`, `_fbc`, `_fbp` e o vínculo da sessão até o webhook do gateway (na Hotmart, SCK com mapeamento compatível). Conferir que o envio recupera IP e agente **do comprador**, nunca do servidor/gateway, e os demais dados disponíveis. Em venda real já existente, conferir os nomes em `matching_fields` no log e a qualidade no Meta sem reenviar só para testar. Sem venda real, validar o encadeamento isoladamente e usar somente o dataset de teste para ingestão. Aceite HTTP 200 não comprova atribuição; ausência de `fbc` em acesso sem clique Meta pode ser legítima. Não inventar identificadores, telefone ou dados pessoais para preencher recomendações.
- Sem `facebook.com/tr`: conferir carregamento do SDK, `fbq`, bloqueios de rede e a instalação; apenas trocar a ordem dos scripts não prova a correção. Botão que só abre popup
  não leva `data-tk-*`, `data-plan` nem href de checkout (`href="#upgradepopup" role="button"`; `qa-layout.js` confere).
  Página não manda IC próprio.

## Gate 1b — Página leve (performance) — roda o script, não "olhar a olho"
- `node _skills/low-pagina/scripts/qa-performance.js <url-no-ar> --meta-id=<id do pixel>` → tem que dar **APROVADO**.
  Cola o bloco RESULTADO no `STATUS.md`. Limites e o que reprova: `_skills/low-pagina/SKILL.md` passo 9c.
- Lighthouse mobile (comando em `otimizacao-pagina-vendas`) é complemento: colar score, LCP, TBT e peso total.
- Todo vídeo em player com `preload="none"` (ou fachada que carrega no clique); nenhum vídeo baixando no carregamento.
- Otimizar não pode quebrar o pixel: o próprio script confere pixel Meta + Trackeador; rodar o Gate 1 de novo depois.
- **Funil mostra queda entre Cliques e "Vis. Página"?** (aprendido 06/11/2026) Antes de culpar a página: (1) rodar este
  gate; (2) trocar o toggle do funil de **Meta** para **Trackeador** e comparar; (3) só concluir com ≥ 100 cliques
  (23 cliques não é amostra). "Vis. Página" do Meta só conta se o `fbevents.js` carregar antes de a pessoa sair.

## Gate 1c — Loops da página sem faixa preta e sem caneta que vira (regra de 09/12/2026)
Captura do hero e do loop do meio em celular, tablet e notebook baixo: nenhuma faixa escura nos lados; `object-fit:cover` nos `<video>` de loop; take do loop conferido em quadros (sem caneta que vira). Página copiada de outra roda este gate antes de publicar. Detalhe e causa: `low-pagina/references/LOOPS-E-CARGA-PROGRESSIVA.md` § 7.

## Gate 2 — Download (área de membros)
- **TODO SKU novo (produto novo, upsell, downsell, assinatura, oferta final) testado no download com conta de
  teste ANTES de publicar (regra de 23/11/2026).** Erro real: rota `module-pdf` deu **500** para SKUs novos porque a
  leitura do módulo não carregava o campo do PDF pronto. Abrir a rota de cada SKU novo, com a conta que tem o SKU,
  e provar **200 + arquivo real**; sem SKU = **403**; inexistente = **404**. Só então considerar entregue.
- `node scripts/check-download-pdf.mjs <url-da-oferta> <email-de-teste> [--lang=es]` (na raiz LOW-TICKET),
  **depois** do deploy terminar (~1 min no Coolify). Tem que sair OK em todo módulo com conteúdo, **inclusive os SKUs novos**.
  AVISO (404) = módulo sem páginas — conferir se é esperado; módulo COM páginas dando 404 = rota faltando.
- **Botão no leitor:** `grep -i pdf site/painel/index.html` acha o handler e o `pdfBottomButton`. Logar com a
  conta de teste, abrir um módulo e clicar.
- Bloco de dados do `painel/index.html` (de `PRINCIPAL_CATEGORIES` até `LOCK_SVG`) = só dado puro (helper/DOM
  ali derruba todos os PDFs com 500).

## Gate 3 — Checkout

### Gate 3.0 — Deploy de pasta/rota nova (antes de testar o resto)
- **Toda pasta ou rota nova entra no Dockerfile e é testada NO AR (regra de 23/11/2026).** Erro real: uma pasta nova
  de rota (`<pasta>/`) deu **404** porque o Dockerfile não a copiava. Conferir no Dockerfile a cópia explícita de cada
  pasta nova (`COPY`/`ADD`) e abrir no domínio público **cada URL nova** (200), não só no local. Deploy verde ≠ página no ar.

### Gate 3.1 — Env do checkout de produto novo (inclusive assinatura)
- **Todo produto novo com checkout tem a env/código no servidor E o botão clicado no ar (regra de 23/11/2026).** Erro
  real: env do checkout da assinatura não foi posta no servidor e o card ficou em « Paiement bientôt disponible ».
  Colocar as envs no deploy, redeploy e **clicar o CTA de verdade** até abrir o checkout com o preço certo; o
  `config`/`/api/session` público tem que devolver o código (não vazio / não `checkout:false`).
- **Oferta de membro da peça nova também no ar (regra de 23/11/2026).** Toda peça criada no gateway vem com a **oferta
  de membro separada** (nunca a do funil): provar o **link dela** abrindo com nome e preço certos, o **card bloqueado**
  no `/painel` e o preço do card = preço que o checkout cobra. Peça com linha « oferta membro » vazia na tabela do
  passo 4 de `low-ticket/references/CHECKLIST-PRODUTO-NOVO.md` = checkout não pronto.

- **Formato dos identificadores de origem:** conferir os limites documentados do gateway e o retorno pelo webhook. Hotmart documenta códigos UTM/SRC/SCK com até **30 caracteres** e sem underscore. UUID de 36 caracteres não pode ser considerado validado só porque apareceu no link. Usar representação compatível com resolução para a sessão original no Track; nunca apenas cortar o ID. Fonte: [Hotmart — códigos de origem](https://suportehotmart.zendesk.com/hc/pt-br/articles/216441797-Como-identificar-a-origem-das-minhas-vendas-na-Hotmart).
- Abrir o checkout público: cobra exatamente o que o botão (e o popup/downsell) promete.
- Banner e imagem leves (≤ ~400 KB / ≤ ~250 KB).
- `/panel/webhooks` reaberto com **todos** os produtos da oferta nos 2 webhooks.
- **Aviso de venda aceito nos 2 destinos** (incidente <Oferta Exemplo>, 06/11/2026: Trackeador e área de membros devolveram 401).
  Prova: um evento real (abandono de carrinho serve) com 2xx no servidor de entrega e "último aviso OK" na conexão do
  Trackeador (`trackeador doctor --host <host>`), sem `secret_invalido`. Colar no `STATUS.md`.
- **Link de checkout no ar leva a sessão:** clique de verdade num botão e confira na URL do gateway as `utm_*` e o id
  da visita (Hotmart: `sck` ≤ 30 caracteres, sem `_`). Teste também a visita **só com `fbclid`** (volta pelo app do Facebook):
  sem UTM, a venda só casa se o id da visita chegar ao webhook.
- Acesso liberado no `/painel` pelo modo teste oficial do gateway/Trackeador — nunca venda de teste no webhook
  de produção do Trackeador.

Fecho: prova de todos no `STATUS.md` → oferta pronta → `criativo` e `gestao-de-trafego`.
