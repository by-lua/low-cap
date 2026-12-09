# Página por ângulo + checkout do Trackeador só nela (regra de 07/12/2026)

Caso de origem: oferta Oferta Exemplo B AR (vencedor CT1 «UGC M», 5 vendas em 30d). Valores, domínio, pixel e IDs moram na pasta da oferta (`STATUS.md`/`CLAUDE.md`), nunca aqui.

## 1. Quando
Criativo vendeu (consulta Trackeador `campanhas --level ad`) ou a pessoa pediu «página pra esse criativo». Fazer sozinho, sem ela explicar de novo.

## 2. Ordem
1. **Entender o criativo:** vídeo = transcrição (roteiro/`anuncio.md` se for nosso, `watch` se for de terceiro); imagem = descrever o que mostra, o texto e a promessa. Extrair gancho, dor, descoberta, mecanismo, prova, CTA, e a «descrição» (o ângulo).
2. **Ficha do ângulo** (5 linhas) em `criativos/ANGULO-<id>.md`.
3. **Página derivada da página em uso** (nunca editar a em uso): hero repete as palavras do gancho; seção de dor com a dor falada; mecanismo na ordem do vídeo; só prometer o que o produto tem (`produto/`). Gancho em primeira pessoa («cambió MI forma») vira segunda pessoa («cambia TU forma»): sem depoimento falso.
4. **Oferta com sentido do ângulo** (bônus, nome, garantia ligados à narrativa). Depoimento só real.
5. **Copy agressiva sempre depois** (`low-pagina/references/COPY-AGRESSIVA.md`), com antes/depois à pessoa.
6. **QA** (`qa-layout.js`, `qa-performance.js`) e **abrir no navegador** para a pessoa ver (ela pede «abre pra eu ver»).
7. **Publicar** só com «sim» da pessoa.

## 3. Onde publicar
Dentro do MESMO site da oferta, num **subcaminho com nome do ângulo** (ex.: `/leer-la-nicho/`), não domínio novo. Assets por caminho absoluto (`/img/...`, nunca relativo), `canonical` do subcaminho, mesma allowlist/headers. Atualizar o `deploy.sh` para copiar a pasta nova. Conferir ANTES do deploy que a pasta local == o que está no ar (md5 da home/checkout/painel), para não publicar sem querer trabalho não aprovado. Deploy com o wrangler da conta pessoa do projeto (ver CLAUDE.md global: duas contas Cloudflare).

## 4. Pixel e script
Página de ângulo = **mesmo pixel Meta e mesmo script do Trackeador (com `?pixel=` do dashboard da oferta) da página original**. Conferir com grep que os dois bateram.

## 5. Preços e bônus
- Preço pela escada do mercado (`ESCADA-DE-PRECO.md`); a pessoa escolhe a coluna (ex.: «começa em X» = coluna intermediária).
- **Bônus sempre «de $X» riscado + «GRÁTIS» no idioma** (modelo padrão, item 29). X sugerido = preço do bump individual do mercado; confirmar com a pessoa antes de publicar.

## 6. Checkout do Trackeador só na página de ângulo
A página principal pode continuar no checkout próprio da oferta. Na página de ângulo os botões apontam para `pay.<domínio-do-trackeador>/<produto>/<oferta>`.
1. Criar produtos (`cg produtos criar`), ofertas (`cg ofertas … criar`; saída = `--papel downsell`, para o `--popup-saida` aceitar), moeda local, garantia, selo.
2. Cartão/carteira por produto: `cg pagamento definir <PAÍS> card --cadeia "<conta1>,<conta2>" --produto <slug>` (a pessoa define a ordem: ex. Stripe → Mercado Pago, ou só Mercado Pago).
3. Link de entrega = a área de membros da oferta.
4. **Liberar o acesso:** o Checkout Global NÃO usa o IPN do Mercado Pago da página principal. Criar o webhook de SAÍDA (`trackeador webhooks criar "<nome>" --url https://<site>/api/tk-entrega --produtos <ids> --eventos purchase.approved,payment.paid`; segredo aparece UMA vez → direto para `wrangler pages secret put TK_WEBHOOK_SECRET` por stdin, nunca no chat nem em arquivo no projeto). Receptor no painel: confere `X-Trackeador-Signature` (`t=…,v1=HMAC-SHA256("<t>.<corpo cru>")`), ignora `test:true`, lê o item `role=principal` e usa o `code` da oferta como plano, `buyer_email` como e-mail (`grantPlan` dedup por transaction_id). Provar com `trackeador webhooks testar <id>` + `webhooks entregas` (HTTP 200) e POST sem assinatura = 401.
5. Ligar: `cg produtos editar … --status ativo` + `cg pagina ligar --produto <slug> --confirmo` (só com autorização da pessoa) → `cg produtos status` deve dizer «Pronto para vender: SIM». Links `cg links` com 200.
6. Falta típica depois: compra real de teste, Public Key do Mercado Pago (sem ela o cartão abre a página do MP), bump de upgrade, capa/banners, revogar acesso em reembolso/chargeback.

## 7. Formatos de criativo ligados a isto
`criativo/references/FORMATOS-ABERTURA-REMIX-E-MOTION.md` (receitas A–G, motion PRETO padrão, espiral no MEIO, expert com objeto do tema) e `criativo/references/PAGINA-DE-ANGULO-DO-CRIATIVO.md`.

## 8. Lição do caderno em branco (prompt de imagem)
Prompt só dizia «caderno aberto em 2 páginas», virado para ela (páginas de costas para a câmera) e só o rosto anexado → páginas em branco e espiral de lado. Correção: anexar uma página real do produto como referência, páginas VOLTADAS para a câmera com «texto legível em <idioma>», descrição da espiral por extenso (`MAOS-E-REFERENCIA-EM-OUTRO-IDIOMA.md` § 4), inclinação leve para a espiral cair no centro. Sem café/chimarrão em cena.

## 9. Regras de processo que apareceram
- Delegar a pane: prompt começa com a ordem de abrir a skill `low-ticket`; `oc-mem-check` antes; 1 peça de cada tipo e parar para a pessoa revisar; fechar o worker ao receber o handoff.
- Nunca confiar no que um agente disse: abrir a imagem/URL e conferir.
- Duas pastas da mesma oferta (site real × criativos/página de ângulo) → bloco «DUAS pastas» no `CLAUDE.md` da oferta, para ninguém misturar.

## 10. Acréscimos (regra de 07/12/2026, mesma sessão)
- **Valores da página de ângulo = IGUAIS aos da página inicial** (plano, popup e riscados), e o Trackeador igual aos dois: se mudar um, mudar os três (`cg planos <produto> editar <código> --preco N`; saída = `--de` com o preço do plano). Nunca usar a escada «de cabeça» se a pessoa mandou igualar à inicial. Conferir com `curl` da página no ar + `cg ofertas <produto> listar`.
- **Barra de cima = padrão da casa** (`modelo-padrao` README, 18b): `✦ {PREÇO DO MAIS BARATO} · {ACESSO IMEDIATO E VITALÍCIO} · {GARANTIA DE N DIAS}`, sem «oferta de lançamento», sem contador, sem «desde». O preço é o da página onde a barra está.
- **Capa, banners e bumps no checkout** (`cg produtos editar … --imagem F --banner-desktop F --banner-mobile F`): capa 600×600 (≤200 KB), banner desktop 1600×900 e celular 1080×1350 (≤400 KB). Sem arte pronta, montar com o kit/mockup oficial centralizado sobre a cor de fundo do próprio mockup (Pillow); banner com título/garantia = skill `banner-checkout-gpt`. Imagens do checkout ficam em `produto/checkout-trackeador/` da oferta.
- **Order bumps do Trackeador = os mesmos da página principal, mesmos preços e imagens (400×400)**: `cg biblioteca criar --dashboard <d> --tipo bump --titulo … --preco N --moeda … --imagem F` → `cg bumps <produto> add "<título>"` em cada produto (kit exclui individuais é regra do checkout próprio; no Trackeador entram os três e o comprador escolhe).
- **Upgrade Básico→Completo é ORDER BUMP de quem compra o Básico** (pessoa): bump «Upgrade al Completo», preço = (preço do popup do Completo − preço do Básico), só no produto Básico, **1º da lista** (`cg bumps <produto> ordem "A,B,C"` é string separada por vírgula, não argumentos soltos). No painel o receptor trata bump com «upgrade/completo» no nome como plano Completo; bumps «kit/misa/catecismo» pelo nome do item (o `code` do bump é o da oferta, não confiável).
- **Receptor do webhook de saída:** testar localmente com um harness Node (KV falsa + assinatura HMAC válida/ inválida) antes de publicar; depois `webhooks testar` + `webhooks entregas` (200) e POST sem assinatura = 401.
- **Depoimento NUNCA inventado:** prints gerados (mesma pessoa em várias «clientes») não entram na página como mensagem de comprador real; só prints reais com OK, ou com aviso visível de «ejemplo». Espaço da página fica reservado até ter real.
- **Status de prontidão:** `cg produtos status <p> --entrega webhook` (sem o flag ele acusa «falta informe --entrega»). Ligar = `cg pagina ligar --produto <slug> --confirmo`.

## 11. Um ângulo = uma página, registrada e ligada ao anúncio (regra de 10/12/2026)
**Regra (regra de 10/12/2026): cada ângulo diferente que sobe tem a SUA página, e o anúncio já aponta para ela.**
1. **Quando criar.** Ângulo = promessa, dor ou mecanismo próprio (definição em `criativo/references/PERGUNTAS-ANTES-DA-LEVA-E-ANGULO.md`). Ângulo diferente = página própria. Remix do mesmo ângulo (outro gancho, cena, voz ou formato) usa a página que já existe. Criativo sem ângulo próprio vai para a página principal. Página só se cria quando o registro abaixo não tem o ângulo. **A narrativa da página nasce do criativo MÃE do ângulo: o criativo que está em teste ou já validado naquele ângulo** (ler o `anuncio.md` e a transcrição dele, procedimento de `criativo/references/PAGINA-DE-ANGULO-DO-CRIATIVO.md`).
2. **Onde.** A página do ângulo é `<dominio-da-oferta>/<nome-do-angulo>`: URL limpa, sem `.html` e sem subdomínio. O nome é uma palavra curta e neutra do ângulo, em minúsculas e sem acento (pasta com `index.html`, ou arquivo que o servidor serve sem extensão), dentro do mesmo site da oferta e derivada da página em uso. Nunca domínio novo por ângulo. O procedimento de criação é o de `PAGINA-DE-ANGULO-E-CHECKOUT-PROPRIO-TRACKEADOR.md`.
3. **Registro por oferta.** `<pasta da oferta>/PAGINAS-POR-ANGULO.md` (modelo `MODELOS/_MODELO-PAGINAS-POR-ANGULO.md`): uma linha por ângulo com promessa, caminho da página, estado (planejada, em teste, no ar), criativos que levam a ela e mãe. Ler antes de criar página e antes de montar a ficha da leva. Gravar na hora em que a página nasce e na hora em que um criativo é ligado a ela. É o único lugar onde se guarda «ângulo X = página Y»; ninguém depende de memória de conversa.
4. **Ficha da leva (C2).** Cada peça nomeia o ângulo e a página dele. Ângulo novo sem página = a página entra na ficha como entrega pendente, e a peça só sobe com a página no ar (QA ok e «sim» da pessoa).
5. **`anuncio.md`.** Tem a seção `## Página do ângulo`: ângulo, URL completa da página sem UTM e estado. Esse é o link do anúncio. Quem sobe (`subir-campanha`, `pedir-openbot-campanha`, ou a pessoa à mão) copia essa URL e acrescenta só o UTM do Trackeador. Conferir que o link do anúncio é o da página do ângulo, não o da principal.
6. **Pixel.** A página do ângulo leva o mesmo pixel e o mesmo script do Trackeador da página principal (mesmo `?pixel=` do dashboard da oferta).
7. **Mãe mais forte assume a página.** Outro criativo do MESMO ângulo valida com CPA menor que o da mãe atual: ele vira a nova mãe, e a página do ângulo é ADAPTADA à narrativa dele (hero com o gancho dele, dor, mecanismo na ordem do vídeo dele). Não nasce página nova. Como a página em uso nunca se edita direto: derivar a versão nova da própria página do ângulo, QA, mostrar à pessoa e trocar só com o «sim» dela; guardar a versão anterior. O registro troca a mãe (CTV e CPA, os dois com a data) e guarda a mãe anterior no histórico. Os criativos do ângulo continuam apontando para a mesma URL. Comparar CPA só com amostra que a pessoa considere suficiente; na dúvida, perguntar antes de trocar.
