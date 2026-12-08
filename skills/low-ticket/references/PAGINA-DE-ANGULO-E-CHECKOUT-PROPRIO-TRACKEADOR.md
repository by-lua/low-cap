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
