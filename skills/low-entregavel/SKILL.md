---
name: low-entregavel
description: Etapa E4 do sistema LOW-TICKET — escreve e gera o entregável (produto principal, bônus, bumps) em páginas-imagem A4 com a referência visual da página original. Use para "faz o entregável", "MVP", "gera as páginas do produto", "completa a entrega", exercício, pôster, folha de atividade.
---

<!-- gate-anti-vazamento -->
> **🔒 GATE ANTI-VAZAMENTO (obrigatório, vale antes de qualquer passo desta skill).** Esta skill é **modelo** reutilizável e compartilhável: nada de oferta real entra nela nem sai dela para um pacote público. Isso inclui **imagem** (capa, mockup, story, print de página ou de checkout, foto de produto, depoimento, rosto de pessoa real, print de anúncio ou de vídeo de terceiros), **nome** (oferta, produto, marca, expert, mentor, concorrente, cliente), **preço, copy, domínio, conta e ID**. Em exemplo, use `Oferta Exemplo`, `nicho`, `Mentor`.
> **Onde esta skill pedir uma imagem de REFERÊNCIA:** use só (1) a que a **pessoa anexar nesta sessão** (fica na pasta da oferta dela, nunca em `skills/`), (2) uma **imagem gerada nova**, sem marca, sem nome e sem rosto real, ou (3) a **descrição escrita** em `low-ticket/references/REFERENCIAS-VISUAIS.md`: descreva à pessoa o que ela precisa trazer e **pergunte**, em vez de inventar ou de buscar em outra oferta. Se um passo citar um arquivo de imagem que não existe aqui, ele pertence a uma oferta real e foi retirado de propósito.
> Regra completa e checklist de saída: `low-ticket/references/GATE-ANTI-VAZAMENTO.md`.

# low-entregavel — E4, entregável

> **No produto novo inteiro:** `low-ticket/references/CHECKLIST-PRODUTO-NOVO.md` (passo 3 = este entregável, com a
> prova que fecha o passo). Peça de funil (bump/upsell/downsell/final/app) segue as mesmas regras abaixo.

## ⛔ ESPELHAR PRODUTO VALIDADO PARA OUTRO PAÍS: O VISUAL NUNCA MUDA (regra de 06/12/2026)
**Produto que já roda em outro idioma (ES, FR…) e vai para outro país é o MESMO produto, não uma criação nova.** Mesma ideia da modelagem de produto alheio: a imagem de referência do produto é o modelo visual e a gente só troca o que o mercado novo exige.
- **Visual = o da página aprovada da origem, idêntico:** ilustrações, cores, ornamentos, moldura, faixas, caixas, layout. **Proibido** redesenhar, «melhorar», descrever o visual de cabeça, inventar paleta ou elemento (erro de 06/12: a guia da agenda saiu em estilo chapado diferente porque o prompt era quase só texto e descrevia o visual com palavras).
- **Muda só:** o idioma/texto (já adaptado culturalmente no `produto/texto/`), e o que o mercado obrigar.
- **Dois jeitos, testar os dois com 1 página cada e ficar com o que funcionar melhor (regra de 06/12):**
  - **A — direto:** anexar a página aprovada e pedir: «esta é a minha página aprovada, hoje em <idioma origem>; refaz idêntica, em tudo igual no visual, mudando só o idioma: todo texto em <idioma novo>, exatamente o texto abaixo». Prompts `direto-*.txt` do `gerar_prompts.py`.
  - **B — base sem texto:** (1) a partir da página da origem, gerar a mesma página **sem nenhum texto** (caixas e faixas vazias, ilustração igual) = base; (2) anexar a base e pedir só o texto novo nas áreas vazias. Prompts `base-*.txt` (passo 1) e `norte-*.txt` (passo 2). Vantagem: a ref não tem palavra nenhuma para copiar.
- A base sem texto, uma vez boa e aprovada pela pessoa, é a «imagem-guia» do tipo (`refs-guia-<idioma>/`). Detalhe de gates: `low-entregavel` § «OS 5 GATES».

## ⛔ Regras fixas (valem em toda página)
- **⛔ OS 5 GATES DO ENTREGÁVEL EM IMAGEM (regra de 06/12/2026; valem para QUALQUER oferta/idioma; os scripts em `modelos/calendario-agenda/` já os aplicam):**
  1. **Guia = gate.** A referência vem sempre no VISUAL e no IDIOMA da oferta nova: se a ref está em outro visual → fazer o visual nosso; se está em outro idioma → fazer no nosso idioma. **Cada tipo de página ganha a sua imagem-guia, salva em `refs-guia-<idioma>/guia-<tipo>.png`**, e só vale depois de a pessoa aprovar (`aprovar-guia.sh` grava o tipo em `APROVADAS.txt`). Sem tipo aprovado o lote **se recusa a rodar** (sai com erro 4). A página da origem só serve de ref da página-TESTE (`--teste`), nunca do lote.
  2. **OCR = gate.** Toda página gerada passa por `conferir-pagina.py` (tesseract, idioma `por`): reprova se aparecer palavra proibida (idioma/grafia da origem, inclui meses da ES) ou se faltarem as «grafias exatas» do texto corrido. **Limite medido (06/12):** o OCR NÃO lê título nem rótulos de caixa em letra ornamentada (leu lixo no título de página boa e deixou passar a agenda com título em espanhol), então «sem alarme» não é aprovação: título e rótulos continuam por recorte em tamanho real. OCR barra o erro óbvio; **não substitui** o recorte visual nem o OK da pessoa. Instalar na máquina: `sudo pacman -S extra/tesseract extra/tesseract-data-por` (usar o prefixo `extra/`: o build do repositório CachyOS falha na assinatura PGP).
  3. **Nada de lote sem confirmação explícita e sem dizer quanto vai gastar.** Antes de qualquer geração (lote, teste ou refazer) dizer à pessoa **quantas páginas, de que tipos e quantos créditos** (10 por página na KIE) e o saldo, e esperar o OK dela. O script exige `CONFIRMADO="<N> paginas <X> creditos"` com a contagem exata; o OK de uma contagem não vale para outra. «Faz você» e crédito recarregado não dispensam isto.
  4. **Nunca regenerar sozinho.** Página com erro, página «meio errada», refazer por achar que melhorou: **pedir autorização antes**, dizendo o custo. Existente nunca é sobrescrito: `--regenerar <nomes>` guarda a antiga em `bruto/_rev1/`. Lote sem opção só gera o que **falta**.
  5. **Texto nunca por código** (depende de fonte, bagunça o material). Se a página tem texto demais para o modelo acertar, **dividir em 2 páginas**, sem pedir.
- **⛔ PASSO 0 — A REFERÊNCIA TEM DE ESTAR NO IDIOMA CERTO (regra de 06/12/2026).** Se a página de referência (nossa de outro idioma, de outra oferta ou de concorrente) está em OUTRO idioma, o modelo copia as palavras dela para a imagem nova (foi a causa de «Preguntas», «Año», «Calendario» na oferta PT). **O primeiro trabalho é montar as suas próprias referências no idioma certo:** 1 imagem-guia por tipo de página (calendário, agenda, cada bónus, abertura, fundo, capa), gerada com a ref original só para layout/estilo e com o texto já no idioma e mercado finais, **revisada e aprovada pela pessoa**, guardada em `<lote>/refs-guia-<idioma>/guia-<tipo>.png`. Só depois se gera o resto do tipo, **sempre com a guia como referência, nunca com a página do outro idioma**. Detalhe: § «IMAGEM-GUIA NO IDIOMA CERTO PRIMEIRO». Vale para QUALQUER oferta/idioma; a referência vira pontos de layout, não de palavra.
- **Nunca HTML, SVG, Pillow, código ou PDF cru.** Toda página é **imagem gerada no GPT, A4**, com a mesma cara
  visual (referência + paleta da oferta).
- **A4 EXATO desde o prompt (regra de 03/12/2026):** o tamanho A4 vertical (210×297 mm, **1240×1754 px**, proporção 1:1,414) vai **dito ao GPT no próprio prompt de cada página**, desde o começo. Todo prompt de página leva: «Create the image at exact A4 portrait size, 1240×1754 px (210×297 mm, ratio 1:1.414). The artwork fills the whole canvas edge to edge: no white margin, no white strip, no border outside the design». **Não se normaliza, corta nem redimensiona depois.** Página que sair em outro tamanho ou com faixa branca é refeita no GPT. **O tamanho entra desde a escrita do texto:** o arquivo de texto abre com a linha de formato e o prompt a repete (molde em `references/ESCRITA-ENTREGAVEL.md` § 3b); o revisor confere os dois. Vale para as páginas geradas de agora em diante, em oferta nova; página já gerada e aprovada não se regera só por isso.
- **TEXTO CERTO DESDE A ORIGEM, DITO CERTO AO MODELO DE IMAGEM (regra de 04/12/2026): prevenir, não só revisar.** (1) O texto aprovado em `produto/texto/` já nasce na ortografia, acento e variante final do idioma (espanhol neutro em tú; português do Brasil etc.). (2) O prompt de imagem **abre dizendo o idioma e a variante de forma afirmativa** («todo o texto da imagem em espanhol neutro, tratamento tú» / «em português do Brasil») e traz **cada texto da página exato, palavra por palavra, entre aspas, do jeito que deve aparecer** (acentos, maiúsculas, pontuação). (3) **Só o certo entra no prompt: nada de «escreva isso mas não use aquilo»** e nunca citar a forma errada (o modelo copia o que é citado, e o voseo/erro volta). Se a forma errada aparece na imagem, corrige o texto de origem ou a frase do prompt e gera de novo. (4) A revisão da imagem continua, mas é a rede de segurança, não o método.
- **Gerador do entregável (regra de 06/12/2026; REVISA a regra de 04/12 «KIE sempre»): o padrão é o GPT PLAYWRIGHT (ChatGPT).** Entregável em imagem com referência (espelhar produto validado, página A4, bónus) sai pela skill `gpt-imagem-playwright` (`scripts/gerar-1-imagem.sh <prompt> <saida> <ref.jpg>`, perfil `gpt-minhaconta-2` em diante): foi o mais certo no teste da agenda PT (rótulos certos, ícones redesenhados para casar com o texto, só 2 acentos errados), custa 0 crédito KIE e leva ~145 s por página, 1 por vez por aba.
- **Se a pessoa pedir KIE, AVISAR ANTES que para este caso é pior que o GPT e dizer os números.** Se mesmo assim ela quiser KIE, usar **`gpt-image-2-5-flare-image-to-image`, 2K, 10 créditos por página** (saída 1776×2368, 3–4 em paralelo, ~2 a 5 min cada), **nunca `gpt-image-2`** (4 a 5 rótulos em espanhol no mesmo teste). Antes de gerar, dizer à pessoa: **custo** (N páginas × 10 cr e o saldo), **erros esperados** (acento em texto pequeno, ex.: «saíres»; resíduo de letras; **os ícones da origem NÃO são redesenhados**, então planta/cor do texto adaptado podem não casar com o desenho) e **tempo**. `gpt-image-2-text-to-image` não aceita referência: não serve.
- Em qualquer gerador: **1 página de teste aprovada pela pessoa antes do lote**, os 5 gates abaixo e conferência por recorte. Plano/prancha: `criativo/references/PLANO-E-PRANCHA-KIE.md`; modelos, tamanhos e lições do KIE: `criativo/references/GERADOR-KIE.md`.
- **PLANO + imagens juntas + storyboard (regra de 04/12/2026): antes de gerar QUALQUER imagem ou vídeo no KIE, passar o plano (o que gera, o que não gera, créditos × US$, saldo, tempo); gerar as imagens ANTES do vídeo e mostrá-las juntas numa folha de contato (aberta na tela dela, com o caminho) para aprovar; criativo em vídeo = storyboard por criativo, cena a cena, imagem em cima e embaixo «VAI GERAR» / «JÁ EXISTE, NÃO REGENERA» / «MOTION». Regra completa: `criativo/references/PLANO-E-PRANCHA-KIE.md`.** Sem proporção A4 no CLI: o A4 exato continua dito no prompt.
- **Ordem obrigatória: TEXTO primeiro, depois TODA página vira imagem.** Escrever o texto de cada página e só
  então gerar as imagens no GPT — **nem uma página** pode sair em HTML/composição/PDF montado. Quem delega
  (orquestrador, pane, worker) **cita esta regra no prompt** do ajudante; ajudante que monta texto em HTML refaz.
- **Item de fazer/imprimir = página própria:** exercício, pôster, folha, checklist, mapa, tabela de preencher.
  A explicação numa página, a folha na **página seguinte**. Nunca só a explicação.
- **Fundo de tela (wallpaper) = imagem de CELULAR para baixar, nunca PDF** (regra de 08/11/2026: "tem que ser imagens,
  não PDF, e do tamanho de celular"). Exceção ao A4: vertical **1080×1920** (9:16), JPG/PNG. No painel: cada imagem
  com botão de baixar + botão "baixar todas (ZIP)" + instrução curta de como salvar como fundo e como abrir o ZIP
  (iPhone e Android). O módulo de fundos não gera PDF.
- Scripts de "gerar folha por código" (`gera-worksheet.py`, `gera-printables.py`…) não se usam nem se copiam.

- **Todo produto/bump/upsell que entra na área de membros nasce com oferta de membro** (pessoa, regra 10/11/2026) → `area-membros-netflix` › REGRA FIXA 10/11/2026.
- Peça de upsell/downsell/final: escolha PDF × webapp pelo `low-upsell-app/references/PLAYBOOK-FUNIL-ESCADA.md` §2.3 (PDF sempre em imagem, como acima).

**Entrada:** `OFERTA.md` · página da E3 · `pesquisa/referencia/imagens-origem/` · `DESIGN-SYSTEM.md`.
**Saída:** `produto/MANIFESTO-ENTREGAVEIS.md` · `produto/texto/` · imagens em `produto/ENTREGA/` · registro vivo
`produto/ENTREGAVEIS.yaml` (skill `auditar-entregaveis-oferta`).

## Passos
1. **Manifesto:** o que a página promete, item por item (principal, bônus, bumps) = o que tem que existir.
2. **Texto inteiro primeiro** em `produto/texto/`: todas as páginas, com cada exercício/pôster descrito
   (conteúdo exato + como fica na folha + gabarito). Sem texto, o GPT gera aleatório.
   **Método obrigatório: `references/ESCRITA-ENTREGAVEL.md`.** Ordem: `ESPECIALISTA.md` (pensar como o
   especialista ANTES de tudo: quem é, o que ensinaria, erros de iniciante, o que um profissional conferiria,
   perguntas a pesquisar) → `FONTES.md` (pesquisa web obrigatória, fontes reais + glossário +
   tabela de dados + ficha de profundidade do nicho) → texto no molde → `REVISAO-TECNICA.md` por OUTRO pane
   (especialista). Nenhuma imagem antes de revisão aprovada (zero ERRADO, zero SEM FONTE). Fato técnico nunca
   de memória; página sem número/passo físico = rasa, reescreve.
3. **Primeiras páginas = imagens "por dentro" da página original** refeitas pra nossa oferta (mesma composição,
   nosso conteúdo e idioma; cor só muda se a paleta mudou) → **mostrar à pessoa** → ela aprova → viram a
   referência travada.
4. **MVP 40%** do principal com as aprovadas de referência → depois completo → bônus → bumps. Um item por vez.
5. **Como gerar** (mecânica, não repetir aqui): `imagens-pagina-low` § "ENTREGÁVEL — primeiras páginas" e
   "Pipeline canônico" · `gpt-imagem-playwright` § "Páginas de ENTREGÁVEL" (lote no Work mode, teste de 2) e
   § "Páginas de ATIVIDADE" (folha de imprimir: 1 por mensagem). Carta de nicho/nicho = scan real colado.
6. **Revisar cada página de imprimir:** legível impressa, espaço pra escrever, acento certo no idioma, instrução
   bate com a folha, nada cortado na margem. Contact sheet no fim.
   Diagrama técnico (mapa de pontos, molde, posição) conferido contra a tabela de dados do `FONTES.md`
   (`ESCRITA-ENTREGAVEL.md` § 7-8).
6b. **Página gerada com ref de outro idioma/país:** texto de moldura (faixa, subtítulo, nome do produto) vai por extenso no prompt,
   só a grafia certa (nunca citar a errada). Confira cada bloco de texto em crop full-res. Lições: `gpt-imagem-playwright` § "Página de entregável com ref FR".
7. Outro idioma de uma entrega existente → `traduzir-entregavel-imagem`.

Próximo: E5 (`imagens-pagina-low` — imagens da página com o MVP de referência) e E6 (área de membros:
`area-membros-netflix`, conferida com `auditar-entregaveis-oferta --registrar`).

## Gate de PÁGINA GERADA no GPT (lições do Oferta Exemplo E, 01/12/2026)
Cada página sai só depois de passar estes 5 pontos, **olhando a imagem em tamanho real** (não pela miniatura):
1. **Contar as seções numeradas** da imagem × as do texto (agenda mensal = 8). Faltou uma = reprova. Causa real: prompt longo
   com texto extra (aviso de segurança, «como saber que terminou») empurrou a seção 6 para fora e o GPT a omitiu em silêncio.
   Prevenção no prompt: abrir com «a página tem EXATAMENTE N caixas numeradas, nesta ordem, nenhuma omitida» e dizer em que
   linha cada caixa fica; texto que não existe na origem vai em corpo pequeno e **nunca antes** de uma seção da origem.
2. **Texto da imagem = texto aprovado, palavra por palavra.** O gerador de prompts **não trunca** (nada de `[:2]` em frases);
   se não cabe, o texto é encurtado no `texto/` e reaprovado, não cortado só na imagem.
3. **Rótulo de unidade/fuso** (UTC, hora local) presente onde o texto exige.
4. **Hemisfério:** ícone que depende de onde se olha (fase da Lua em quarto crescente/minguante) sai **espelhado** na edição Sul.
5. **Origem-mãe:** a página nova mantém moldura, ornamento e posição das seções da origem (comparar lado a lado).
Versão reprovada vai para `bruto/_descartado/` com o motivo no nome; nunca fica solta na pasta de uso.
Gerador de prompts por oferta mora em `produto/lote-imagens/<lote>/gerar_prompts.py`, com caminho relativo ao arquivo (pasta com espaço).

## Lições do entregável gerado no KIE (Oferta Exemplo E, 04/12/2026)
- **Provado:** páginas A4 de texto denso (agenda, bônus, capa) saem certas no KIE com `GPT Image 2` image-to-image 2K, 10 créditos (US$ 0,05) e menos de 4 min cada. Runner: `_skills/criativo/scripts/kie-gerar.py`; tabela de tamanhos e armadilhas: `criativo/references/GERADOR-KIE.md` (§ Lições). Edição derivada (Sul a partir do Norte) leva a **referência da edição certa** (ex.: o bônus de hemisfério usa a página da origem do mesmo hemisfério).
- **Palavra de layout vaza para a imagem.** Marcador do texto de origem («Recuadro», «(casillas)», «(tres líneas cortas)», «Bendición de abajo») sai impresso como conteúdo e gruda no texto («Lista final (casillas):», «Recuadro « Después »:»). Caso real B1 p6: 3 gerações até limpar. Regra: o texto da página no prompt traz **só o texto que deve aparecer**; instrução de layout vai em frase separada e marcada como instrução; limpar o marcador também do arquivo-fonte em `produto/texto/`.
- **Erro de uma palavra = refazer só essa peça com o prompt corrigido** (não acrescentar «nunca X»). Versão rejeitada vai para `_rev<N>/`, nunca sobrescreve sem backup.
- **Varredura antes de aprovar o lote:** `scripts/varrer-faixa-branca.py <pasta>` acha faixa branca na borda; conferir ainda cada página em tamanho real (texto, acento, voseo, vírgula/ponto) em folhas de contato de 4 a 6 peças.
- **Capa/arte de bônus com fundo recortável:** `scripts/recortar-magenta.py <entrada.png> <saida.png>` (chroma key magenta com Pillow, sem numpy). Plugar na página só depois de ver o recorte sobre fundo claro.
- **Peça global já existente em outra oferta (capa de bônus com texto do país):** conferir se carrega nome de país/região («Argentina», «Rueda del Sur») antes de reaproveitar; se carrega, refazer a capa (US$ 0,05) em vez de manter.
- **Mídia final de bônus de fundo de tela:** 9:16 a 2K no KIE sai 1440×2560, melhor que o 1080×1920 pedido; manter ≥ 1080×1920.

## Lições do entregável PT-PT no KIE (Oferta Exemplo E, 06/12/2026)
- **Texto adaptado ANTES da imagem.** Se a pessoa vai mandar adaptar (`low-ticket/references/ADAPTACAO-CULTURAL-MERCADO.md`), não gerar página de teste antes: foram 20 créditos perdidos.
- **Modelo de gerador e QA de prompts:** `modelos/calendario-agenda/` (gerador de prompts + `qa-prompts-entregavel.py`). Rodar o QA antes de gastar crédito; 0 erros = gera.
- **Palavra do idioma da referência vaza para a imagem** («passos» saiu «pasos» porque a referência da ES estava em espanhol). Prevenção afirmativa no prompt: lista de grafias exatas da página («Exact … spellings: passos, bênção, …») + fita/texto grande «written exactly as». Refazer só a peça com erro, versão antiga em `_rev1/`.
- **KIE não tem proporção A4:** `aspect_ratio 3:4` a 2K devolve 1536×2048; o A4 1240×1754 vai dito no prompt. Aceitar esse tamanho como o da ES (1086×1448 a 2K antigo).
- **Prompt de agenda acima de ~600 palavras:** conferir a contagem das 8 caixas na imagem antes de aprovar.
- **Custo medido:** GPT Image 2 2K = 10 créditos por página; 64 páginas de uma oferta com bônus ≈ 640 créditos. Conferir `kie-cli.mjs balance` e pedir recarga antes do lote.
- **Calendário/agenda com hora e datas do mercado:** o gerador lê «Horas de Lisboa» e o ícone do país do texto aprovado; regerar prompts SEMPRE depois de qualquer mudança no texto e rodar o QA (0 erros) antes de pedir aprovação da página de teste. Avisos de prompt longo (>520 cal, >600 agenda) exigem conferir a contagem de blocos na imagem de teste.

## Palavra errada na imagem: causa e prevenção (pessoa perguntou «por que sai errado?», 06/12/2026)
- **Causa 1: referência em outro idioma.** O modelo desenha texto como pixel e copia grafia da página de referência (ES): «Correspondencias», «Prácticas», «Intenciônes», «pasos». **Causa 2: texto miúdo e longo** (legendas, notas) funde ou troca letras («ritualis», «minnguante»).
- **Prevenção no prompt (afirmativa):** (a) lista «Exact … spellings» com as palavras da página com ç/ão/õe/ss/lh/nh/ê/ô/ã/â; (b) **títulos de caixas/faixas escritos letra por letra com a pista de grafia** («Práticas»: á, depois -ticas, sem c depois do r; «Intenções»: termina em -ções; «Correspondências»: termina em -ências); (c) página final da ES como referência só de layout, «ignora cada palavra impressa nela».
- **Conferência por página, não por lote:** `montage` (ImageMagick; PIL pode faltar) em folha de contacto 4×2 para layout/estilo e **recorte** (`magick -crop`) de título, coluna e faixa de todas as páginas numa folha só para ler as letras. Página com erro: refazer só ela, versão antiga em `_rev1/<motivo>/`; o custo da repetição entra no orçamento (≈10 cr).
- **Mês de outono saiu escuro (Setembro):** o modelo foge do estilo da referência. Prompt com «BRIGHT light-cream parchment … in every month, autumn months included» corrigiu.
- **Ordem do lote:** 1) página de teste aprovada (por mim ou pela pessoa), 2) corrigir prompt com o que o teste mostrou, 3) lote inteiro, 4) conferir, 5) refazer só as erradas. Uma correção de prompt feita DEPOIS de metade do lote obriga a refazer essa metade: testar 2 tipos de página (calendário e agenda) antes de soltar o lote.
- **Tempo/custo medidos:** ~5 min por página, 3 a 4 em paralelo; 24 páginas em ~20 min; 10 cr cada (9:16 a 2K também 10 cr). Conferir `balance` antes e depois.

## REGRA DURA E PERMANENTE — vale em QUALQUER geração de entregável (regra de 06/12/2026: «tem que fazer sempre isso: avaliar, me passar para revisar e aí sim fazer»)
Ordem fixa, sem exceção, para qualquer oferta, idioma ou formato (página A4, bónus, capa, fundo de ecrã, bump):
1. **AVALIAR antes de gastar:** conferir o PROMPT de 1 página de cada tipo contra a seção do texto (título, nome, datas, rótulos, grafias do idioma, cada linha presente). Rodar o QA de prompts.
2. **GUIA/TESTE: 1 página de CADA tipo, no idioma certo, que vira a referência do tipo** (ver PASSO 0) (calendário, agenda, cada bónus, abertura, capa, fundo…, ≈ 9 páginas numa oferta com bónus). Abrir cada uma (folha de contacto + recortes de título/legendas) e corrigir o prompt.
3. **PASSAR PARA A PESSOA REVISAR:** mostrar as páginas de teste, dizer o que achei de errado e corrigi, quanto custa o lote e quantas páginas faltam. **PARAR e esperar o OK dela.**
4. **Só então o lote**, em fatias de 4–6 páginas do mesmo tipo, conferindo cada fatia; página com erro refaz só ela.
5. Nada entra em `ENTREGA/` com palavra errada.
«Faz você diretamente» ou crédito recarregado NÃO dispensam o passo 3 em entregável de imagem: crédito gasto em lote sem revisão é o erro que custou ~280 créditos (06/12/2026: agenda com títulos em espanhol ×12, B3 sem nome do signo ×13, setembro escuro).

## Causa real dos erros de palavra: o prompt violava a regra de 04/12 (regra de 06/12/2026: «revise seu prompt: está usando ref e dando o texto corretamente?»)
- **Violei duas regras que já estavam escritas acima:** (1) «só o certo entra no prompt, nunca citar a forma errada»: meus prompts diziam «em espanhol», «ignore every Spanish word», «no Spanish, no French, no English, no Brazilian», «none of them is Spanish». O modelo copia o que é citado. (2) «antes de lote: 1 página de teste aprovada pela pessoa».
- **Prompt corrigido (afirmativo):** a referência é só «layout, moldura, ilustrações e estilo decorativo; toda palavra da página nova vem do texto abaixo». Idioma dito uma vez, afirmativo («European Portuguese (Portugal), tu»). Nenhuma menção a outra língua. Título da página como bloco separado («Abril 2027» + linha «Agenda Mágica», sem travessão). Palavras difíceis soletradas («C-o-r-r-e-s-p-o-n-d-ê-n-c-i-a-s»).
- **Teste com o prompt novo (agenda de abril, a pior de antes):** «Perguntas», «Práticas», «confiança», «Intenções» saíram certos; sobrou só «Correspondencias» sem ê e um travessão no título (ambos corrigidos no gerador por soletração e título em bloco). Antes: 5 palavras erradas na mesma página.
- **Corrigir por edição (a página pronta como referência + «mude só X») NÃO funciona** neste modelo: testado em B4 p6, «Año» continuou «Año» (10 cr perdidos). Corrigir = regerar com o prompt melhor.
- **Se o erro teimar (regra de 06/12/2026, revoga o plano de escrever o texto por script):** NUNCA escrever o texto por código/Pillow no entregável novo: depende de fonte e **bagunça o material** (some o clima da arte, quebra a geometria). Em vez disso **dividir a página em 2** (ex.: agenda de um mês em 2 páginas, cada uma com menos texto e letra maior). Dividir é permitido sem pedir. O script de texto só vale para TRADUZIR uma entrega que já existe (`traduzir-entregavel-imagem`), nunca para criar página nova.

## Receita básica (a do GPT Play, que funcionava) — formato do prompt no KIE (regra de 06/12/2026)
Prompt curto e organizado em blocos, nesta ordem: (1) **referência**: «a página anexada é só layout, moldura, ilustração e estilo; toda palavra da página nova vem do texto abaixo»; (2) **tamanho**; (3) **idioma**, uma vez e afirmativo; (4) **um bloco por elemento da página** (título, subtítulo, cada caixa/seção), cada um com o texto **final, exato, já no idioma certo**; (5) **texto de moldura por extenso** (faixa, subtítulo, rótulos do cabeçalho: a ref os puxa se não vierem no prompt); (6) **só as grafias críticas** daquela página, soletradas se teimarem. Sem citar outra língua, sem «nunca X». Referência = a página da oferta de origem que muda de um modelo para outro (calendário/agenda do mês, página do bónus). `gerar_prompts.py` (`blocos()`) já gera neste formato. Confirmado nas lições do `gpt-imagem-playwright` § «Página de entregável com ref FR».

## IMAGEM-GUIA NO IDIOMA CERTO PRIMEIRO, depois o resto (regra de 06/12/2026: «primeiro as imagens-guia de cada coisa no idioma correto e com elas fazer as demais»)
É o mesmo padrão das skills `low-pagina` (imagem-guia) e `ctv-clonar-referencia` (base visual + troca só de identidade/idioma). Aplicar a qualquer entregável cuja referência esteja em outro idioma:
1. Para cada TIPO de página (calendário, agenda, cada bónus, abertura, fundo), gerar **1 imagem-guia já no idioma e mercado certos**, usando a página de origem como ref só da primeira vez.
2. **A pessoa aprova cada guia** (palavras, acentos, layout, cena). Guia aprovada vai para `produto/lote-imagens/<lote>/refs-guia-<idioma>/guia-<tipo>.png`.
3. **O resto do tipo usa a GUIA como referência, nunca a página da origem.** Assim a ref só tem palavras certas: o que o modelo copiar da ref está certo. A cena/arte de cada mês ou página vem descrita no prompt.
4. Os geradores (`gerar_prompts_bonus.py`, `gerar-lote-paginas.sh`) já procuram `refs-guia-pt/guia-<tipo>.png` e só caem na origem se a guia não existe. Guia ainda sem OK fica como `guia-<tipo>-CONFERIR.png` (não é usada).

## Teste dos 3 jeitos na agenda PT (regra de 06/12/2026): quem acerta a palavra
Mesma página da ES de referência, 1 página por jeito: **A** prompt longo com todo o texto (espanhol vazou em 4 rótulos), **D** pedido simples «traduz todo o texto para PT-PT, mantém o resto» (vazou 5 rótulos, traduz o texto da ES em vez do nosso adaptado, tradução frouxa), **C** base sem texto + texto por código (100% certo, 0 crédito do texto). Por geração, o modelo copia a palavra da ref nos rótulos curtos da moldura, com qualquer prompt. Caminho recomendado para espelhar produto validado: **base sem texto (gerada a partir da página da origem, pedindo para manter retratos/ilustrações) + `escrever-sobre-base.py` com o pack `fontes/`**, igual ao que a skill `higgsfield-youtube-thumbnail` faz (imagem sem texto, texto por código). Armadilha: o ícone da origem tem de casar com a palavra (violeta/lilás vs cravo/malmequer; círculo amarelo vs «vermelho»); decidir texto ou desenho antes. Pedir «remover o texto» pode apagar também os retratos: dizer explicitamente «mantém os 3 retratos circulares».
- **Nano Banana 2 (`nano-banana-2`, 2K, 12 cr, KIE) acertou bem mais rótulos que o GPT Image 2** no pedido simples de traduzir a página da ES (06/12): só «Preguntas» e 2 palavras pequenas erraram. Script de teste: `LOW-<ORGANIZAÇÃO>-NOVA/Oferta Exemplo E/trabalho/kie-nano.py`. Ainda não testado com o prompt longo (texto adaptado exato) nem como gerador da base sem texto.

## RESULTADO FINAL DO TESTE (agenda PT abril, 06/12/2026): GPT Playwright com ref + prompt longo ganhou
Mesma página da ES de ref: GPT Image 2 KIE (prompt longo): 4 rótulos em espanhol; GPT Image 2 KIE (pedido simples): 5; Nano Banana 2 KIE (pedido simples): 1 rótulo + 2 palavras; texto por código sobre base sem texto: 0 erros mas sem retratos e ícones descasados; **ChatGPT pelo GPT Playwright (`gpt-imagem-playwright/scripts/gerar-1-imagem.sh <prompt> <saida> <ref.jpg>`, ref JPG ~1086 px + prompt longo `direto-*.txt`): 2 acentos errados em texto pequeno e o resto certo, ícones redesenhados para casar com o texto, 0 crédito KIE.** A pessoa mandou usar o GPT Playwright (06/12). Vale para espelhar produto validado: página da origem de ref + «refaz idêntica, mudando só o idioma, texto exato abaixo». Cuidados: (1) **perfil com «out of storage space» não anexa a ref e só o prompt vai**: o script já falha com «FAIL anexo»; trocar de perfil (gpt-minhaconta-2…); (2) ~145 s por página, 1 por vez por aba; (3) saída ~1055×1491, menor que o KIE; (4) conferir por recorte (acento em texto pequeno é o erro que sobra), sem OCR como aprovação.
- **Teste G (06/12/2026): `gpt-image-2-5-flare-image-to-image` (KIE, 2K, 10 cr, 1776×2368) com o prompt longo `direto-*.txt` + ref da ES acertou quase todos os rótulos** (melhor que `gpt-image-2`: sem espanhol), mas falha o í de «saíres», deixa resíduo de letras e mantém os ícones da origem (não redesenha planta/cor como o ChatGPT). `gpt-image-2-text-to-image` NÃO aceita referência (sem `input_urls`): só `*-image-to-image` serve para espelhar página. Runner: `trabalho/kie-nano.py <modelo> <prompt> <ref> <saida> 3:4 2K 12` (usa `input_urls` nos `gpt-image-*`).

## ANTES de gerar qualquer ativo em outro país (regra de 06/12/2026): inventário de mercado
Gerar imagem do site, capa, foto, bónus, página ou criativo para outro mercado EXIGE o `trabalho/INVENTARIO-MERCADO.md` pronto (`low-ticket/references/ADAPTACAO-CULTURAL-MERCADO.md` § PASSO 0). Hemisfério («Norte y Sur»), voseo, mate, bandeira e «celular» na arte se TIRAM; nunca se renomeia um conceito que o país não tem. Rodar `low-ticket/scripts/varrer-marcas-mercado.py` nos prompts antes do lote.
