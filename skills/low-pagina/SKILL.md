---
name: low-pagina
description: Etapa E3 do sistema LOW-TICKET — monta a página de vendas da oferta. Padrão da casa = Modelo Padrão (página nossa, com as regras da casa, em modelos/modelo-padrao/); alternativas: página da pessoa 100% ou página da pessoa + blocos do Modelo Padrão. Use para "faz a página", "página de vendas da oferta X", "Modelo Padrão", "adapta a página dele pra nossa". Também (opcional) para "deixa a copy mais agressiva", "bate mais na dor", "copy estilo Grok".
---

<!-- gate-anti-vazamento -->
> **🔒 GATE ANTI-VAZAMENTO (obrigatório, vale antes de qualquer passo desta skill).** Esta skill é **modelo** reutilizável e compartilhável: nada de oferta real entra nela nem sai dela para um pacote público. Isso inclui **imagem** (capa, mockup, story, print de página ou de checkout, foto de produto, depoimento, rosto de pessoa real, print de anúncio ou de vídeo de terceiros), **nome** (oferta, produto, marca, expert, mentor, concorrente, cliente), **preço, copy, domínio, conta e ID**. Em exemplo, use `Oferta Exemplo`, `nicho`, `Mentor`.
> **Onde esta skill pedir uma imagem de REFERÊNCIA:** use só (1) a que a **pessoa anexar nesta sessão** (fica na pasta da oferta dela, nunca em `skills/`), (2) uma **imagem gerada nova**, sem marca, sem nome e sem rosto real, ou (3) a **descrição escrita** em `low-ticket/references/REFERENCIAS-VISUAIS.md`: descreva à pessoa o que ela precisa trazer e **pergunte**, em vez de inventar ou de buscar em outra oferta. Se um passo citar um arquivo de imagem que não existe aqui, ele pertence a uma oferta real e foi retirado de propósito.
> Regra completa e checklist de saída: `low-ticket/references/GATE-ANTI-VAZAMENTO.md`.

# low-pagina — E3, página de vendas

> **Preço local por moeda (regra de 08/12/2026):** o valor em moeda local mostrado na página sai da **API do Trackeador** (`cg ofertas … listar --todas-moedas`), nunca de Hotmart, cotação do navegador ou leitura visual. Receita, script e regra de moeda não cotada: `references/PRECO-LOCAL-TRACK.md` · `scripts/gerar-hm-track.py`.

> **REGRA FIXA (10/11/2026) — CONFIGURAÇÃO DA PÁGINA: IC SÓ NO CLIQUE QUE VAI PRO CHECKOUT (pixel Meta E Trackeador).** **O Modelo Padrão já vem configurado certo** (`modelos/modelo-padrao/index.html`, conferido 10/11/2026: botão do Básico `data-upsell` sem `data-tk-*`; Completo, botões do popup e saída com `data-plan` + `data-tk-value`/`data-tk-currency`; sem `fbq` de IC). Página feita a partir dele: **não reconfigurar, só CONFERIR** que isso se manteve (troca de valores, link de checkout por `data-plan`). Página fora do modelo: configurar igual.
> - Botão do Básico que só **abre o popup** de upgrade pro Completo mais barato: **sem** `data-tk-*`, **sem** `data-plan`, **sem** href de checkout (`data-upsell="1" href="#upgradepopup" role="button"`) e sem `fbq` próprio → 0 IC.
> - Botões do popup ("quero o Completo mais barato" / "sigo com o Básico"), botão do Completo na página e botão da oferta de saída: link real do checkout + `data-tk-value`/`data-tk-currency` com o valor DAQUELE botão → 1 IC no clique.
> - Popup de saída aparecer = 0 IC. Página não manda IC próprio (o Trackeador dispara; não duplicar).
> - Conferir antes de entregar: `scripts/qa-layout.js` + `low-gates-no-ar` › regra fixa do topo (contagem por botão no pixel Meta e no Trackeador).

**Entrada:** `OFERTA.md` + `FUNIL.md` aprovados (bônus, planos e upgrade aparecem na página) · `pesquisa/REFERENCIA.md` + `imagens-origem/` · `spyx.pagina[]` do `modelador-*.json`.
**Saída:** `site/` (repo do deploy) com a **página estática no Cloudflare Pages** (borda) e o dinâmico no Coolify, via `pages-proxy/` (regra 8b) · `DESIGN-SYSTEM.md`.

## Passos
1. **Base = a página do original.** Estrutura e ordem das seções dele (clone pelo MineraAds `/api/clonar` ou
   `MODELOS/MODELOS-DE-PAGINA/`). Texto = `spyx.pagina[]` do Modelador, seção por seção, ajustado à `OFERTA.md`.
   Página original fraca/rasa demais pra clonar (comum em modelagem por upgrade, Raio-X com pilar trocado sem
   referência de página boa) → usa o **esqueleto padrão** abaixo em vez de inventar ordem solta.
0-. 🛑 **Pergunta obrigatória antes de montar** (regra de 04/11/2026). **Antes de perguntar, entregar as sugestões:**
   - Tabela **seções da página dela × modelo `modelo-padrao`**: o que ela tem, o que falta (dor, mecanismo, uso, pitch
     intermediário, pra quem é, o que recebe, passos de acesso…) e o que ela tem que o modelo não tem (ex.: sorteio).
   - Para cada bloco que falta: **sugiro acrescentar ou não, e por quê** (qual objeção/alavanca ele resolve).
   - Recomendação de caminho (1, 2 ou 3) com o motivo.
   **Junto, perguntar (regra de 02/12/2026):** 1 plano ou 2? e a saída é popup com desconto ou roleta? Padrão: 1 plano + roleta; 2 planos + popup normal. Se a ficha (`OFERTA.md`) já responde, só confirmar.
   Depois, os 3 caminhos, escritos por extenso (**padrão = 3, o Modelo Padrão**):
   1. **Página da pessoa 100%** — clone fiel (passo 0), muda só idioma, oferta, preços e cores do visual aprovado.
   2. **Página da pessoa + adaptações do Modelo Padrão** — clone dela como base (visual e identidade dela) + os blocos
      que faltam **copiados do Modelo Padrão** (mesma estrutura/CSS adaptados à paleta dela), só os aprovados nas sugestões.
   3. **Modelo Padrão** (recomendado, padrão da casa desde 04/11/2026) — `_skills/low-pagina/modelos/modelo-padrao/`
      (index.html + img + README com todas as regras). É só nosso, sem dependência de template de terceiros. Mudança nova aprovada pela pessoa numa página
      feita nele → aplicar também no modelo e anotar no README do modelo. Os modelos Flowise são legado: não usar.
   Valem nos 3: barra vermelha fixa · hero acima da dobra · planos e garantia no padrão de 2 planos da casa · QA (passo 9b) ·
   **performance** (fontes hospedadas em `img/fonts/`, nunca Google Fonts; `scripts/otimizar-imagens.py` antes do deploy — README do modelo § Performance).
   - **Caminhos 1 e 2** → passo 0 abaixo (clone). Ordem: **o material por dentro logo depois da 1ª seção (hero)**.
   - **Antes × depois** (nos dois): só quando a oferta pega material técnico e transforma em visual. Senão, corta.
   - **Back-redirect — PÁGINA PRÓPRIA, NUNCA O CHECKOUT (regra de 02/12/2026; reforçado 13/12/2026 depois da oferta UK):** página com roleta/popup de saída leva também a página de back-redirect (`retour.html`/`return.html`) — 2º «voltar» → «seu pedido já está reservado», mesma oferta e link da saída, cores da página: `variantes/backredirect-retour.html`, regra 27 do README. Perguntar junto com a roleta (padrão: sim).
     **A página de back-redirect SEMPRE sai com favicon (regra de 13/12/2026, obrigatório):** `<link rel="icon">` SVG + PNG 32 + `apple-touch-icon` com caminho absoluto `/img/…`, e o arquivo existe no deploy; sem isso a aba fica sem ícone e parece página quebrada. Vale para todas as páginas soltas do funil (`retour`, `journal`…). **A 2ª intenção de saída vai para essa página, nunca direto para o checkout** (`location.href = CONFIG.checkoutUrl.exit` é proibido no código da página de vendas). A página de back-redirect **vai ao ar junto com a página de vendas** (mesma pasta pública, no índice de rotas/allowlist e no script de deploy), com: o link de saída real (nada de `PLACEHOLDER`), propagação de `utm_*` + `_tkid` para o checkout (`location.search`), loader do Trackeador + pixel Meta e botão com `data-tk-value`/`data-tk-currency`.
     **Gate (rodar antes de entregar):** `grep` no HTML publicado por `location.href.*(checkoutUrl.exit|pay\.)` (0 resultado), `grep` por `return`/`retour` (≥1), `curl -s -o /dev/null -w '%{http_code}' <site>/<pasta>/return` (200 sem `308` no caminho), e abrir a página com `?utm_source=qa&_tkid=abc` conferindo que o botão sai com os dois parâmetros. Faltou um item = página não aprovada.
   - **Sem vídeo ainda (regra de 02/12/2026):** hero e mid-pitch usam o mockup inteiro, centralizado e grande (`.mock`), sem a moldura tracejada do loop; destaque do título com contraste; card centralizado. Regras 25-26 do README do modelo; olhar print de celular e PC antes de entregar.
   - **Plano único (regra de 02/12/2026):** a página pode ter 1 plano em vez de 2 → `modelos/modelo-padrao/variantes/plano-unico.html`; **roleta de saída opcional** (`variantes/roleta-saida.html`), **ligada por padrão no plano único**, desligada nos 2 planos; o prêmio é o do plano de entrada (plano único = Completo; 2 planos = Básico). Regras 23-24 do README do modelo.
   - **Bloco dos 2 planos** (nos dois) = o que já está no `modelos/modelo-padrao/index.html` (`id="oferta"`):
     - **Básico, SEM imagem:** só o que ele tem; o que fica de fora aparece **riscado com ✗**; preço; botão
       secundário; embaixo, **no celular**: « ATENÇÃO: temos uma oferta ainda melhor para você! Olha só abaixo » + ↓↓↓ animado.
     - **Completo, COM imagem** (mockup do plano completo, **menor**: largura máx. ~300px): selo « ★ O preferido »,
       "Todos os materiais — entrega imediata", **caixa destacada com o bônus principal**, checklist do conteúdo,
       **"Bônus exclusivos:"** com 🎁, preço riscado (valor) → preço, botão principal.
0. **Clone primeiro, sempre** (erro de 04/11/2026, oferta piloto: página escrita do zero com layout próprio — a pessoa
   perguntou "por que não está parecido com a original, melhorada?"). Base = DOM renderizado + CSS da página dele
   (Elementor costuma ser 1 bloco HTML com `<style>` próprio: extrair esse bloco). Troca só texto, variáveis de cor,
   fontes e `src`; depois aplica o Plano da página (cortar/acrescentar/reordenar seções) usando as MESMAS classes
   dele. O esqueleto 1a só quando a original é fraca demais pra clonar.
0b. **Preferências fixas da pessoa (04/11/2026):**
   - **Hero centralizado:** barra → headline → **mockup no meio** → texto curto/bullets organizados → botão.
     Nada de hero em 2 colunas (texto de um lado, imagem do outro), nem no desktop.
   - **Hero organizado** (regra de 04/11/2026): subheadline → **bullets com ✓ em círculo** → **pílula com o
     preço do plano mais barato logo acima do botão** → botão → linha de confiança (✓ acesso imediato · ✓ garantia · ✓ pagamento
     seguro). Nada de cards espalhados nem parágrafos empilhados.
   - **A 1ª seção cabe na tela até o botão, sem rolar**, no celular (até 360×740) e no PC (1366×768): mockup com
     `max-height` em vh, h1 menor em tela baixa, 3º bullet some se precisar. Provar com o QA (9b).
   - **Barra de urgência sempre VERMELHA** (fundo vermelho, texto branco), qualquer paleta, **fixa no topo** (`position:sticky;top:0`)
     e **fina: ~30px, 1 linha** em qualquer tela (no celular, encurtar o texto).
   - **Texto da barra — PADRÃO DA CASA desde 24/11/2026 (regra):** `✦ {{PRECO_BASICO}} · {ACESSO IMEDIATO E
     VITALÍCIO} · {GARANTIA DE N DIAS}` no idioma da oferta — o preço do plano mais barato vem **primeiro**, depois o
     acesso imediato e vitalício, depois a garantia (ex. FR: `✦ 5,90 € · ACCÈS IMMÉDIAT ET À VIE · GARANTIE DE 15 JOURS`).
     **Sem « OFFRE DE LANCEMENT », sem contagem regressiva, sem data do dia, sem « + N BONUS »** — uma linha.
     Página nova sai assim, sem perguntar. **Só troca para a barra com tempo regressivo (`⏳ … data-countdown`)
     quando a pessoa pedir explicitamente**; nunca ligar contador por conta própria. Detalhe: `modelos/modelo-padrao/README.md` regra 18b.
   - **Mockup é o protagonista do hero:** grande (~44vh celular / 46vh PC) e texto pequeno ao redor.
   - **🔒 PRIMEIRA DOBRA NO CELULAR ACABA NO BOTÃO (Lua, 15/12/2026; regra muito importante, vale para QUALQUER agente que mexa em página):** na tela do celular (360×740, 375×667, 390×844) o hero é barra → headline → **vídeo ou mockup GRANDE** → texto curto → **botão**, e o botão fica no FIM da primeira tela (base do botão entre 80 % e 100 % da altura da tela). O vídeo/mockup do hero cresce até ocupar o espaço que sobra (mínimo 34 % da altura da tela, alvo ~44 %); vídeo ou mockup «pequenininho» com o botão no meio da tela e a próxima seção já aparecendo está ERRADO. Ao colocar vídeo ou mockup no hero, medir em 390×844 e ajustar a altura até o botão fechar a dobra, e conferir de novo em 360×740 e 375×667 (telas menores: reduzir bullets/subtítulo antes de reduzir o vídeo). Prova: `scripts/qa-layout.js` (`heroMidiaAltura`, `heroBotaoTela`) sem problema de «primeira dobra não acaba no botão» nem de «vídeo/mockup do hero pequeno».
   - **🔒 CAPA DO BÓNUS GRANDE (Lua, 15/12/2026):** na seção de bónus a capa preenche o topo do card (imagem 100 % da largura e da altura da área de arte, `object-fit:contain`; arte ~262 px no PC e ~330 px no celular), nunca pequena (150×190) com espaço vazio em volta. Regra 30 do `modelos/modelo-padrao/README.md`; vale para toda página e todo card de bónus novo. Ao mexer numa página que já existe, corrigir o CSS dela também.
   - **🔒 VÍRGULA, NÃO PONTO, QUANDO A FRASE CONTINUA (Lua, 15/12/2026; erro frequente):** não parta em duas frases uma ideia que continua. Se a segunda parte começa por «e», «ou», «mas», «porque» ou «que» e completa a primeira, junte com vírgula: «<gancho do seu criativo>» (nunca «…já está pronto. E olha como é lindo!»). Frase nova só quando a ideia é nova. Vale para headline, subtítulo, bullets, botões, CTAs, popup e FAQ; antes de entregar, buscar `. E `, `. Ou `, `. Mas `, `. Porque ` no texto da página e corrigir.
1a. **Esqueleto padrão (fallback, 1 função comercial por bloco, nesta ordem):**
   barra de urgência (só se for real) + hero → dor/agitação (título "[atividade central] não precisa ser
   [dor do dia a dia]", 6 chips de situação, ponte fixa pro mecanismo) → prova do produto (mostra antes de
   explicar) → mecanismo único (a unidade real + 4 passos numerados) → antes×depois (condicional, só com fonte
   legítima) → demonstração de uso (condicional, 4+ cenas reais) → pitch intermediário (mockup diferente do
   hero + CTA) → pra quem é (6 situações no molde situação→ganho: 4 do público majoritário + até 2 de
   secundário, nunca característica do produto como se fosse avatar) → produto completo/benefícios (8 itens
   curtos, sem repetir o mesmo benefício reformulado) → bônus → oferta/value stack → prova social (só com prova
   real — sem prova, corta sem deixar buraco) → garantia → passos pós-compra (condicional) → FAQ (perguntas
   que matam objeção real, nunca genérica) → fecho emocional (condicional) → rodapé.
   Teste de toda frase central: `recurso → ação facilitada → ganho → custo evitado` — se não converte nisso, é
   adjetivo vazio, refaz.
1b. **Headline/subheadline/bullets do hero — regra fixa, qualquer oferta:**
   - **Headline** vende o resultado final que o avatar quer no fundo, nunca um degrau no meio do caminho
     (formato, organização, quantidade pura). Teste: se trocar o nome do produto e a frase continuar servindo
     pra qualquer coisa, tá genérica — refaz.
   - Gera 3 variações, moldes diferentes, e escolhe a mais forte (ou mostra as 3 pra pessoa decidir):
     **Inventário** (`[número] [item] prontos para [uso]` — quando o forte é a coleção contável e pronta) ·
     **Domínio** (`Domine [assunto] e [consequência concreta na vida]` — quando o produto fecha um corpo de
     conhecimento) · **Descoberta** (`Descubra [mecanismo] que [resultado], sem [objeção]` — quando o
     diferencial é o método).
   - **Subheadline** é a ponte entre o desejo da headline e o caminho real: mecanismo/quantidade real → ação
     simplificada → ganho funcional observável (reconhecer, memorizar, aplicar, localizar, decidir) → atrito
     removido. Teste: escondendo a headline, a sub ainda explica o que a oferta ajuda a fazer e por que é mais
     fácil? Se não, refaz. Nunca feche a frase só em "no celular", "em poucas horas", "tudo em um só lugar" sem
     ligar isso a um ganho concreto.
   - **3 bullets do hero**, um por frase, no molde `[verbo] + [ganho] + [cena concreta]`: (1) ganho apesar da
     principal restrição de rotina do avatar, (2) a unidade/mecanismo do produto visível, (3) uso real ou
     flexibilidade no momento que importa. Nunca liste característica pura ("vem em PDF") como bullet.
   - Proibido: número de velocidade/resultado sem prova (`5x mais rápido`), garantia de resultado que depende
     do comprador (`garante aprovação`), adjetivo sem mecanismo atrás (`completo`, `inovador`, `transformador`,
     `prático e fácil`).
   - **Headline aprovada → grava em `OFERTA.md` § Ângulo final** (molde + headline + subheadline). O `criativo`
     lê esse campo antes de usar `spyx.ganchos` do modelador — se o molde escolhido aqui divergir do ângulo que
     o SpyX chutou na modelagem, o ângulo final manda; avisa a pessoa que os ganchos antigos podem não bater mais.
1c. **Análise de percepção de valor (regra fixa, 14/11/2026 — toda oferta, qualquer produto).** Passar por ela antes
   de escrever a página, o banner, o checkout e o e-mail, e de novo no QA final. O que o comprador precisa sentir
   é "comprei uma experiência inteira", nunca "paguei caro por algumas folhas":
   - **Nunca reduzir o produto a número de páginas.** "12 pages", "X pages par mois", "quelques pages" fazem o
     comprador comparar preço com quantidade de papel. O produto é a experiência, o resultado e o uso diário.
   - **Nunca chamar o produto de PDF, arquivo, e-book ou "fichier".** Nem na página, nem no popup, nem no
     painel/área de membros, nem no e-mail, nem no nome/descrição da oferta no gateway. Download e impressão podem
     existir como função (ex.: botão "Télécharger pour imprimer"); o produto não se define por isso.
   - **Vender a experiência, o resultado e o uso:** o que a pessoa vive, organiza e resolve no dia a dia, durante
     todo o período; a rotina e a transformação, nunca o formato.
   - **Quantidade só quando aumenta o valor** ("12 mois complets", "365 jours guidés", "8 nicho prêts" elevam;
     "12 pages" rebaixa). Teste: a frase faz pensar "é pouca coisa" ou "está tudo pronto"?
   - **Deixar explícito que tudo é entregue de uma vez, na hora** — no hero, na oferta e perto do botão — e
     responder no FAQ à pergunta anti-parcelamento ("Est-ce que je reçois un mois à la fois ?" / "Recebo mês a
     mês?"): todo o período é liberado de uma vez, imediatamente após a compra.
   - **Checklist antes de publicar:** página (hero, bullets, "o que recebe", planos, popups, FAQ) sem contagem que
     rebaixe nem PDF/arquivo · frase de entrega única e imediata no hero, na oferta e perto do botão · FAQ com a
     pergunta "recebo mês a mês?" respondida · banner e imagens com texto sem contagem que rebaixe (se tiver,
     listar caminho + texto atual + sugestão, sem regenerar sem pedir) · nome e descrição do produto/oferta no
     gateway vendendo a experiência e a entrega única · e-mail de entrega e área de membros falando da experiência
     completa, não de arquivo nem de envio mensal · alt das imagens coerente com a experiência.
1d. **Copy agressiva — OBRIGATÓRIA na página de ângulo (sempre, depois de montar; pessoa 13/12/2026); nas demais páginas, OPCIONAL, só quando a pessoa pede** ("deixa a copy mais agressiva", "bate mais na dor",
   "estilo Grok"). Não é padrão. Antes de escrever, **perguntar o estilo**: Grok/dor · sonho · sonho + dor.
   Mesma estrutura, só texto, arquivo novo. Receita completa (o que o Grok fez em 2 camadas, 6 movimentos da dor,
   tabela por bloco, limites): `references/COPY-AGRESSIVA.md`.
2. **Visual = o da E2d, já aprovado.** Antes do passo 1, conferir `DESIGN-SYSTEM.md` com a linha
   `Aprovado pela pessoa: <data>`. Não existe → **parar e fazer a E2d** (abaixo). Nunca copiar a paleta do original
   em silêncio.
2a. **E2d — Visual (pergunta obrigatória, regra 04/11/2026).** Antes de montar a página, perguntar:
   *"Mantemos o visual dele ou mudamos um pouco (cores, fundo, elementos, capa)?"* — mostrando o que ela já
   comentou (ex.: "fundo mais limpo", "desktop mal resolvido").
   - **Paleta da página = a da oferta modelada, nunca o vermelho/verde da casa (regra 06/11/2026).** O Modelo
     Padrão é só estrutura/CSS; as cores vêm do original (tokens hex dele → `:root`). O vermelho da casa só existe
     na barra de urgência. **A pergunta é obrigatória e vem ANTES de montar a página** (`AskUserQuestion`, 1 pergunta):
     *"Seguimos com a mesma paleta da oferta modelada ou quer mudar?"* — já com **2-3 sugestões prontas** (hex +
     por que serve ao mercado) e a opção "manter a dele" marcada como recomendada. Sem resposta dela, não monta.
     **Toda sugestão de paleta tem que ter a ver com a oferta** (tema, simbolismo, nicho e público: ex. grimório/bruxaria
     = ameixa, vinho, dourado, verde-musgo; nicho = roxo profundo e ouro; saúde = verdes/azul-petróleo). Nunca sugerir
     cor aleatória, "bonita" ou da casa que não combine com o assunto do produto; cada sugestão diz em uma frase por
     que a cor combina com a oferta.
   - **Objetivo padrão da pessoa = diferenciar sem fugir do que vende.** Mantém a **pegada/vibe** do original (o
     estilo que bate no público — ex.: grimório vintage na oferta piloto), mesma composição e tipo de peça; muda
     **as cores e alguns elementos**, um pouco — o bastante pra que, se outro modelar a mesma oferta nesse idioma,
     a nossa não fique igual à dele. Dois erros já cometidos (oferta piloto, 04/11): (1) trocar só a cena e manter
     cores/elementos = "ficou praticamente igual"; (2) trocar o estilo inteiro (Art Nouveau) = foge do que vende.
     Os 3 oferecidos são **variações de paleta dentro da mesma vibe** + um toque leve de visual (detalhe de moldura,
     tipografia do título), **mantendo todos os elementos** dele (trocar coruja/gato/nicho por outra coisa inventa
     produto — pessoa, 04/11: "mudar só a cor e um pouco do visual sem perder a essência"). Fundo da cena claro.
   - **Oferecer 3 variações** escritas por extenso (paleta · elementos trocados · por que serve pro mercado), com
     recomendação, e a opção **"gerar os 3 pra comparar"** (uma imagem-guia de cada). Ela escolhe.
   - **Gerar EM CIMA do mockup completo do original** quando a página dele tiver: anexar o kit completo dele
     como BASE (mesma composição e itens) e pedir só a troca de identidade (paleta, estilo, elementos, idioma).
     É a base visual de tudo; sem ele, montar a cena a partir da capa + páginas + bônus dele.
   - **Manter** → tokens hex + fontes da página original → `DESIGN-SYSTEM.md`.
   - **Mudar** → gerar **uma imagem-guia** com `gpt-imagem-playwright` descrevendo a mudança (cores, fundo, elementos).
     **A imagem-guia é o mockup do PLANO COMPLETO** (regra, 04/11/2026): capa do principal + páginas de
     dentro + capas dos bônus, tudo numa cena — é a que mais carrega identidade (capas, páginas, elementos) e serve
     de referência pra todo o resto. Anexar: o mockup do kit completo dele (se a página tiver) + capa + 2 páginas
     reais de dentro + mockups dos bônus. A página dele não tem mockup completo → montar a cena completa a partir
     da capa, das páginas e dos bônus dele. Mostrar → pessoa aprova
     ou pede ajuste → tirar a paleta da imagem aprovada (fundo clareado se ela pediu fundo limpo).
   - Gravar em `DESIGN-SYSTEM.md`: tokens hex, fontes, **caminho da imagem-guia**, o que a pessoa pediu (literal)
     e `Aprovado pela pessoa: <data>`. Daqui pra frente a imagem-guia é a âncora: página (E3), entregável (E4) e
     lote de imagens (E5) seguem ela, não o visual do concorrente.
   - Página sempre com **desktop e mobile** resolvidos (página clonada costuma ser só mobile).
3. **Imagens:** placeholders agora; geração na E5 (`imagens-pagina-low`, ordem nova: mockups da página primeiro).
4. **Preço:** botões com o preço da `OFERTA.md`.
   **OFERTA INTERNACIONAL — REGRA FIXA (09/11/2026), a página já nasce assim:** é internacional quando a
   `OFERTA.md` vende pra vários países/idiomas (Hotmart no mundo todo, francês estilo Mentor, ES/LATAM, EN, campanha
   aberta por país). Nesse caso **em TODO lugar da página em que aparece preço** (pílula do hero, cada plano, popup de
   upgrade e de saída, downsell, bloco de oferta) o preço fica **na moeda da oferta (US$/€) no tamanho normal** e **logo
   embaixo vai o aviso cinza pequeno** dizendo que o valor é convertido pra moeda local no checkout:
   `<div class="price-note">* Le prix est converti dans votre devise locale lors du paiement.</div>` (texto por idioma
   FR/ES/PT/EN, tamanho, cor e alinhamento em `low-ticket/references/PRECO-MOEDA-LOCAL.md`). **Sem script de conversão,
   sem câmbio, sem API.** O Modelo Padrão já traz os `.price-note`; ao trocar de idioma troque o texto. Oferta de UM país só
   (BR em R$, AR em ARS, PT em €): sem aviso. Na dúvida se é internacional, pergunte à pessoa antes de montar.
   **🔒 País com valor travado, cotado ou checkout diferente (regra de 08/12/2026): classificar o país em A/B/C/D e seguir a tabela «LÓGICA POR CASO» de `low-ticket/references/PRECO-MOEDA-LOCAL.md` (página, modais, roleta, link `?pais=XX` e teste, tudo do mesmo caso). Script de referência: `scripts/precio-latam-fixo.js`.**
   **🛑 PERGUNTA FIXA (regra de 07/12/2026): antes de montar o preço de página internacional, perguntar qual modelo ela quer, explicando os dois — (1) só US$ + aviso cinza de conversão, ou (2) «modo moeda local» (moeda da pessoa em cima, aproximado, US$ embaixo, valores lidos na Hotmart com imposto incluso, script `scripts/precio-moeda-local.js`). Texto da pergunta e regras do modelo 2: `low-ticket/references/PRECO-MOEDA-LOCAL.md`. Nunca escolher sozinho.** Pedido explícito dela de «moeda local» já vale como resposta 2.
   **Gate antes de subir:** abrir celular e desktop e conferir que **cada** preço visível tem o aviso embaixo, no idioma da
   página, e que não existe `data-eur` nem `/painel/api/fx` no código.
4b. **3 destinos de CTA, só isso — independe da página clonada, sempre assim:**
   - **CTA do hero** → **sempre a seção "o que você recebe"** (`id="recebe"`, ex.: « Tout ce qu'il faut pour vivre
     2027 ») — pessoa, 04/11/2026. Nunca pula direto pro preço.
   - **Todo CTA do meio da página** (dor, pitch intermediário, benefícios, fecho emocional) → `id="oferta"`
     (a seção de planos/preço), nunca checkout externo direto.
   - **Só o botão DENTRO do card de preço** → URL do checkout. Centraliza essa URL em 1 campo só
     (`checkoutUrl`), nunca repete em outro componente. Checkout ainda não cadastrado → placeholder explícito
     na pendência, nunca URL inventada, nunca todos os botões indo pro checkout.
   - **2 planos na seção de oferta:** ver passo 0- e o bloco `id="oferta"` do modelo.
   - **No mobile, entre os 2 planos:** aviso "ATENÇÃO: temos uma oferta ainda melhor para você! Olha só abaixo"
     + 3 setas (↓↓↓) com animação de bounce, apontando pro plano completo logo abaixo.
4c. **Sincronia de bônus — regra fixa:** o bônus já vem decidido do `FUNIL.md` (cada um matando uma objeção
   específica — ver `low-funil` § bônus mata objeção). Na página só exibe, sem inventar nem resumir:
   - **Badge da oferta** no molde `✦ [quantidade real] [unidade principal] + [N] BÔNUS` — número sempre
     contado pela lista real do `FUNIL.md`, nunca estimado.
   - **1 card por bônus real**, nome oficial do bônus (nunca "bônus 1, bônus 2" genérico nem resumir vários
     bônus numa linha só).
   - Mudou quantidade/nome de bônus no `FUNIL.md` depois? Sincroniza em TODO lugar que cita o número: badge,
     cards, lista do plano, soma do value stack, FAQ, texto de liberação — nenhum resquício do número antigo.
5. **Rastreio no `<head>`:** loader do Trackeador antes do SDK do Meta e de `fbq('init','<dataset do Meta>')`. O Trackeador dispara o PageView com eventID. Retire qualquer `fbq('track','PageView')` manual. **O loader leva SEMPRE `?pixel=<uuid do cadastro do pixel no dashboard desta oferta>`** (uuid de `trackeador --org <org> pixel list`, não é o id do Meta; sem ele o Trackeador não sabe qual dos cadastros do mesmo dataset é o da oferta). Valores da oferta em `OFERTA.md`/`_memoria/`, nunca na skill; receita e conferência: skill `trackeador` › « Instalar numa página » e `low-gates-no-ar` › Gate 0c. Todo botão
   de checkout com `data-tk-value` + `data-tk-currency`; página não manda IC próprio.
   **InitiateCheckout só conta quando a pessoa é de fato mandada pro checkout (regra de 05/11/2026).** Botão que só
   ABRE popup (Básico → popup de upgrade, qualquer "escolha uma opção") NÃO leva `data-tk-*`, NÃO leva `data-plan`
   e NÃO leva href de checkout: `data-upsell="1" href="#upgradepopup" role="button"`. O IC sai só nos links que
   navegam pro checkout: botão do Completo, "Oui ! je passe au Complet", "Non merci, je continue avec l'Essentiel"
   e o botão do popup de saída — cada um com o `data-tk-value`/`data-tk-currency` do próprio preço. Vale pra
   qualquer lugar da página/funil com popup antes do checkout. `qa-layout.js` reprova o contrário.
6. **Os 2 popups, SEMPRE** (regra de 04/11/2026: "eu sempre uso essas coisas"), padrão do modelo (código no modelo
   `modelos/modelo-padrao/`):
   - **Upgrade no clique do Básico** (`#downsell`): « leve tudo por quase o mesmo preço » — Completo num preço
     intermediário (ex.: básico 5,90 → **popup completo 8,90** → completo 14,90; valores por oferta em `ESCADA-DE-PRECO.md` §4d). Sim → checkout do upgrade; "não, continuar
     com o básico" → checkout do básico.
   - **Saída** (`#exitpopup`): básico com desconto (ex.: 4,90). Regras e textos: skill `popup-saida-low-ticket`.
   O QA (9b) acusa se faltar algum dos dois.
6b. **Página leve e otimizada — obrigatório, toda página** (skill `otimizacao-pagina-vendas`, sem quebrar o clone):
   - **toda imagem** em WebP, no dobro da largura exibida, ~80 KB cada, `width`/`height`, lazy abaixo da dobra,
     a imagem principal (LCP) pré-carregada;
   - **todo vídeo dentro de player e leve**: MP4 comprimido (720p, alvo ≤ ~4 MB) com `controls preload="none"` e
     poster WebP, ou player externo que só carrega no clique. Nunca vídeo pesado baixando no carregamento.
     **Loop animado de página não é VSL:** segue o 6c (duração hero ≤8 s / mid-pitch ≤6 s; **a resolução não
     se baixa para caber no peso** — hero 720×1280, mid-pitch 1080×1350);
   - fontes só com os pesos usados, pixel e Trackeador `async` (nunca removidos);
   - medir no Lighthouse mobile antes e depois — a prova vai pro gate da E9.
6c. 🎬 **REGRA FIXA — PÁGINA COM VÍDEO OU LOOP (padrão em toda oferta, pessoa 20/11/2026).** Se a página usa
   vídeo/loop, isto é **OBRIGATÓRIO, não sugestão**; a página não é dada por pronta nem publicada sem passar
   no portão 9d. Detalhe, snippets genéricos (sem marca/domínio) e testes: `references/LOOPS-E-CARGA-PROGRESSIVA.md`.
   - **Carregamento progressivo (substituiu a trava de 5 s em 20/11/2026):** **sem bloqueio de rolagem** — o
     scroll é livre desde o 1º segundo. A **1ª dobra carrega sozinha primeiro** (hero + loop/pôster do hero com
     prioridade); o **resto** começa quando a 1ª dobra termina (`loadeddata`, teto ~3,5 s em rede boa / ~6 s em
     conexão lenta) **ou** no primeiro gesto de rolagem — o que vier primeiro. Nada de `overflow:hidden`,
     `preventDefault` ou `sessionStorage` de trava; pixel/Trackeador intocados.
   - **Fila controlada:** concorrência **4** em rede boa / **2** em 3G ou 2G/`saveData`; prioridade por
     proximidade da viewport; `saveData`/2G não começa sozinho (só no gesto); `prefers-reduced-motion` fica no
     pôster. Sem tarefas longas (começa em `requestIdleCallback`/`scheduler.postTask` background).
    - **Loop:** MP4 H.264 **muted**, `loop`, `playsinline`, sem controles nem trilha de áudio; pôster **WebP** na
      **mesma resolução do vídeo**; **hero ≤8 s**, **mid-pitch ≤6 s**; `width`/`height` + `aria-label`; abaixo da
      dobra `preload="none"` + `data-src` + pôster em `data-poster`, tocando só ao entrar na tela e pausando ao
      sair (esse lazy só arma depois do gatilho `prog:rest`).
    - 🔴 **RESOLUÇÃO MÍNIMA OBRIGATÓRIA — não baixar para caber no peso** (regra de 23/11/2026; a v1 saiu em
      qualidade baixa justamente por isso): **hero 9:16 = 720×1280** e **mid-pitch 4:5 = 1080×1350**. Fonte é
      take do Flow **1080p** (`*-1080.mp4`); **nunca** subir de um take 720p sem avisar a pessoa.
    - **Encode do loop:** H.264 **yuv420p**, **24 fps**, `-preset slow`, **CRF ~20–22** com maxrate
      (**hero ~2800k**, **mid-pitch ~3500k**), `+faststart`.
    - **Peso:** alvo **hero ≤ ~1,6 MB** e **mid-pitch ≤ ~2,0 MB**; passou de **~2,5 MB**, baixa o CRF/bitrate —
      **NUNCA a resolução**.
    - **GIF não é entregue** (240–270 px destrói a qualidade): o entregável é **MP4 + pôster WebP na mesma
      resolução** (qualidade ~85). GIF só se a pessoa pedir, e então no **mínimo 480 px de largura**.
   - **Imagens (mesma garantia de carga):** `width`/`height` (ou `aspect-ratio`), WebP, hero com
     preload/`fetchpriority="high"` e **todo o resto abaixo da dobra `loading="lazy"` + `decoding="async"`** —
     sem lazy a carga progressiva não tem o que adiar.
   - **Conteúdo:** só **take do Flow** (`flow-mcp`) com o **produto real em uso** (capa oficial); nunca gravação
     de tela, nunca zoom/pan em página real fingindo gravação, nunca virar página (a mão só passa ou aponta).
     Estrutura: produto aberto em uso → corte → outro ângulo/detalhe.
   - **Onde:** só **DUAS** seções na página principal — **hero** e **mid-pitch** (a seção da dor/pergunta, com a
     agenda e a mão apontando). A seção «no dia a dia / dans la vraie vie» fica **estática**. O loop do
     mid-pitch **começa diferente do hero** (outro take/ângulo, primeiro quadro diferente) e varia um pouco.
   - **O modelo já nasce pronto:** `modelos/modelo-padrao/index.html` traz o **carregamento progressivo** e os
     **dois slots** (`.hero-media` 9:16 e `.mid-pitch-media` 4:5) com **pôster estático WebP** (padrão). O vídeo
     é **troca opcional** quando existirem os takes do Flow — receita no README do modelo, § «Slots de mídia».
   - **Mockups em loop** (kit, páginas soltas) **não vão na página principal**: ficam como **opção salva** em
     `index-mockups.html`, **não linkada**, para a pessoa pedir depois.
   - Página pronta → **perguntar à pessoa: « Quer trocar algum loop? »** (qual seção, mais um take do Flow) e só
     então regenerar; **nunca trocar por conta própria.**
   - **Deploy:** vídeo atrás de proxy precisa de **206 + `Content-Range`** (passo 8 e § 5 da referência); testar
     o **play no domínio público**, não só local.
7. **Rodapé:** BR → sem nome da empresa, CNPJ nem nome da pessoa (nada nosso no rodapé); fora do BR mantém dados legais. Termos e
   privacidade. Favicon na página, no `/painel`, em `privacidade`/`termos`/`retour` e no `img/` do Dockerfile: **desenhado para o tema DESTA oferta** (nunca copiar o de outra oferta — o do Oferta Exemplo D saiu com uma lua herdada do nicho); conferir olhando o PNG de 32px e o `apple-touch-icon` antes de publicar. Suporte: e-mail e WhatsApp de `_memoria/empresa.md`.
9b. **QA de layout antes de publicar (obrigatório):** `scripts/qa-layout.js` em 360×740, 375×667, 390×844, 1366×768 e
   1920×1080 (`agent-browser --session S set viewport W H` → `eval --stdin < qa-layout.js`). Tem que dar `ok` em todos:
   botão do hero acima da dobra, sem rolagem lateral, nenhum texto vazando da caixa, nenhum texto estourando botão,
   todo botão aguentando texto +45% (tradução automática do navegador — a compradora pode traduzir a página),
   nenhuma imagem coberta ou cortada por outro elemento ou caixa (precisa sobrar espaço embaixo), e favicon presente.
   Sem `agent-browser`/perfil à mão: `node scripts/qa-layout-playwright.cjs scripts/qa-layout.js <url>` roda os 5 tamanhos com playwright-core. Depois, olhar print do hero (celular e PC) e do bloco de planos. **Texto traduzido de outro idioma (ex.: FR→ES) costuma ser mais longo: barras de uma linha (`white-space:nowrap`) estouram no 360 px; deixe quebrar.**
   **Selo de garantia e capas de bônus com fundo transparente** (alfa real, sem caixa branca/creme atrás) —
   conferir com `magick identify -format "%A"`; receita no item 18a do README do Modelo Padrão.
9c. **QA de performance antes de liberar tráfego (obrigatório, qualquer página: nossa, clonada ou otimizada de modelo):**
   `node scripts/qa-performance.js <url> --meta-id=<id do pixel>` (celular 390×844, CPU 4×, 4G lento e 3G rápido).
   Reprova (exit 1) se: FCP > 2 s · LCP > 2,5 s · CLS > 0,1 · > 1,5 MB até o load · Google Fonts em uso · fonte fora do
   domínio ou com content-type ≠ `font/woff2` · mais de 3 `<img>` sem lazy · pixel Meta ausente/placeholder/id errado ·
   PageView manual, ausente, repetido no mesmo dataset ou com ID divergente da coleta · sem loader do Trackeador. Avisa: imagem > 250 KB, sem cache longo, sem width/height, hero sem preload.
   **Cole o RESULTADO no `STATUS.md`.** Prévia local sem pixel/Trackeador reprova só no bloco « Rastreamento »: normal, registre e refaça quando ligar. Reprovou → corrigir e rodar de novo; nunca "depois a gente vê".
   Aprendido na oferta piloto (06/11/2026): fonte do Google bloqueia render no navegador interno do Instagram; webp sem
   recomprimir pesa +30%; cache de 1 ano no Cloudflare prende erro de content-type (corrigir = nome novo do arquivo).
   Página clonada/otimizada de modelo de terceiro também passa por aqui antes de subir (costuma vir com fonte externa,
   imagem pesada e pixel do dono antigo).
9d. **Portão de QA — vídeo/loop e carregamento (obrigatório; reprovou não publica).** Rodar com a página local e
   de novo na pública:
   1. `bash scripts/qa-loop-assets.sh <site>/img/loops [<site>/index.html]` — H.264 sem áudio, duração e
      **resolução mínima** conforme 6c (hero 720×1280, mid-pitch 1080×1350), peso e pôster WebP; com o HTML,
      também confere **sem trava de scroll** e **com o script de carregamento progressivo**;
   2. `uv run --with playwright python scripts/qa-loops.py <url>` — **rolagem livre desde o 1º segundo** · script
      progressivo presente · **0 mídia abaixo da dobra antes do gatilho** · gatilho dispara (fold-ready **ou**
      rolagem/gesto) · hero toca · loops lazy/pausam · muted/loop/playsinline/pôster/width/height/peso ·
      `saveData` para até o gesto · reduced-motion no pôster;
   3. na URL pública: repetir o item 2 + `curl -sI -H 'Range: bytes=0-1023' <mp4>` esperando **206 +
      `Content-Range` + `Content-Length` e sem `content-encoding`** e print do play no domínio público em `_qa/`.
   Resultado colado no `STATUS.md`. Detalhe: `references/LOOPS-E-CARGA-PROGRESSIVA.md` § 6.
8. Deploy: repo em o GitHub da casa, Coolify auto-deploy (fatos em `_memoria/empresa.md`).
   **Vídeo/loop atrás de proxy:** o **molde único** do worker é `modelos/modelo-padrao/pages-proxy/_worker.js`
   (= `references/pages-proxy-worker.js`, sem marca/domínio; troque só os `{{PLACEHOLDERS}}` na cópia
   `pages-proxy/_worker.js` da oferta). Checklist de deploy: **vídeo com `Range` deve dar 206 + `Content-Range`
   + `Content-Length` e NENHUM `content-encoding`; play provado no domínio público** (desktop e celular).
   MP4 que já estava no ar: subir `?v=` na página (206 comprimido antigo pode estar no cache). Causa/detalhe:
   `references/LOOPS-E-CARGA-PROGRESSIVA.md` § 5. Não reimplemente o worker. **Loop de página (09/12/2026):** `object-fit:cover` obrigatório (senão faixa preta nos lados), nada de take com caneta, página copiada herda o defeito da origem e o loop é compartilhado entre as páginas: `references/LOOPS-E-CARGA-PROGRESSIVA.md` § 7.
8b. 🛑 **HOSPEDAGEM PADRÃO — PÁGINA NO CLOUDFLARE PAGES, DINÂMICO NO COOLIFY (regra, 29/11/2026; toda
   oferta nova).** A página de vendas, as páginas legais e `img/` são publicados como **asset estático do
   Cloudflare Pages** (borda); só `/painel`, `/api`, `/offre-app`, `/app`, `/Produto Exemplo`, webhooks e o resto ficam na
   origem Coolify, repassados pelo `_worker.js`. por quê: na oferta piloto o HTML atravessava Cloudflare → Alemanha
   (TTFB ~0,6 s, picos 2–3 s); na borda caiu para ~0,15 s sem picos.
   - A oferta **sai com `pages-proxy/` copiado** de `modelos/modelo-padrao/pages-proxy/` (worker genérico
     `_worker.js` + `publicar-estatico.sh` + README), trocando só os `{{PLACEHOLDERS}}`; dados reais
     (origem, projeto/conta Cloudflare, token) ficam em `_memoria/` e no `CLAUDE.md` da oferta — **nunca** na
     skill/template.
   - **Passo obrigatório ANTES de hospedar:** investigar se o servidor altera o HTML por visita (injeta UUID/
     UTM/cookie/idioma/preço/pixel/nonce/variante?). Se altera, **manter a página dinâmica** ou tratar no worker;
     nunca servir como asset fixo um HTML que deveria ser personalizado.
   - **Preview antes de produção; rollback guardado e testado** (o script imprime o deployment anterior; testar
     `cf pages projects deployments rollback <ID>` uma vez).
   - **Mudou a página = publicar no Coolify E na Cloudflare via script** (`pages-proxy/publicar-estatico.sh
     preview` → `production`). O script **falha antes do deploy se o HTML do Pages divergir da origem**; publicar
     só de um lado deixa versões divergentes.
   - Detalhe, placeholders e prova: `modelos/modelo-padrao/pages-proxy/README.md`.
9. Trocou a página de uma oferta que já roda anúncio → `trackeador pagina comparar <atual> <nova>` (CLI do rastreador) antes.

Gates no ar (eventos) ficam na `low-gates-no-ar`. Próximo: `low-entregavel`.

## Gate: saída e favicon (06/12/2026)
- A roleta/back-redirect SÓ aparece por intenção real de sair (mouse saindo pelo topo) ou ao apertar voltar; interação (mouse, scroll, tecla, toque) nunca abre nada. Interação só prepara o histórico pro voltar funcionar (sem isso, voltar sem clicar não dispara: bug do Oferta Exemplo D). Testar no Chrome: mexer/rolar = nada abre; voltar = roleta abre.
- Favicon próprio do tema da oferta (ver item de página acima); nunca herdar o de outra oferta.
