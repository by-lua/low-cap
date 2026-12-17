# Oferta espelho de idioma — «é o mesmo produto, só em outro idioma» (regra de 01/12/2026)

Vale quando a pessoa diz que a oferta nova é **o mesmo produto de uma oferta nossa** (a *origem*) em outro idioma/mercado
(ex.: <Oferta Exemplo> FR → Oferta Exemplo E neutro, mundo todo). **A origem é a fonte de tudo.** Ajusta-se só o
que o idioma, a moeda, o hemisfério e o fuso obrigam. Nada se reinventa, nada se «melhora», nada se reescreve a partir
de outra versão.

## Por que esta regra existe (caso real, Oferta Exemplo E, 01/12/2026)
O Codex entregou texto, página e visual «prontos» que a pessoa reprovou inteiros. As revisões (6 rodadas) só checavam
«espanhol neutro» e fatos astronômicos; **nenhuma comparava com a origem**. Erros que isso deixou passar:
1. **Texto da edição Norte gerado a partir de outra versão** (AR/Sul, rodada 6 meses) em vez de traduzido do FR: rituais
   de janeiro e julho trocados, flora de um só país (lapacho, cedrón, jacarandá, ruda), semana domingo-primeiro, sem
   trânsitos/Mercúrio que a página prometia.
2. **Página adaptada por script de troca de strings**: cortou contador e faixa de urgência da origem, reescreveu frases
   em vez de traduzir, manteve toda a arte em francês, renomeou 4 imagens só no HTML (carrossel quebrado), deixou as
   3 páginas legais em francês (Hotmart, euro, RGPD) **com o pixel de rastreio da oferta de origem**.
3. **Decisões de produto tomadas sem a pessoa** (fuso UTC, escolha de hemisfério) e nunca registradas.

## Regras
1. **Fonte única = origem.** Cada arquivo do entregável e cada bloco da página tem um arquivo/bloco-irmão na origem.
   Faça a tabela `item da origem → item novo` antes de escrever. Item sem irmão na origem = só com ordem.
2. **Tradução fiel, mês a mês / bloco a bloco.** Conferência obrigatória por script ou leitura lado a lado: temas,
   rituais, passos, correspondências, checklist, perguntas, bênçãos, ordem das seções, **contagem de itens**. Divergência
   só é aceita se for (a) idioma/moeda, (b) hemisfério/estação, (c) segurança (vela, fogo, planta, eclipse), (d) fuso/UTC
   — e fica anotada.
3. **O que a origem promete na página tem que existir no produto novo** (e vice-versa). Tirar uma entrega por «falta de
   fonte» obriga a tirar a promessa da página; o certo é achar a fonte (calcular, citar) e manter o produto igual.
4. **Copy da página: diff contra a origem, seção por seção**, incluindo barras, contador, popups, rodapé, FAQ, meta.
   Cortar ou acrescentar bloco exige ordem (ex.: depoimento da origem não vale no mercado novo: a faixa sai e o
   motivo vai no STATUS). **Proibido adaptar por troca de strings sem diff final.**
5. **Páginas legais, e-mails, termos e rodapé** são da oferta nova: idioma, moeda, gateway, entidade. Nunca herdam
   pixel, ID de rastreio, gateway ou domínio da origem. `grep` por «pixel=», «hotmart», moeda e idioma antigo antes de
   entregar.
6. **A página de back-redirect também é espelho e vai ao ar.** Se a origem tem `retour.html`/`return.html` (2ª intenção de saída), a oferta nova publica a irmã com o link de saída dela — a 2ª saída nunca cai direto no checkout. Conferir no fim: `grep` por `checkoutUrl.exit` no HTML publicado (proibido) e `curl` na rota da página de retorno (200). Regra completa e gate: `_skills/low-pagina/SKILL.md` § Back-redirect.
7. **Arte da origem = só referência de composição.** Imagem com texto no idioma antigo não vai ao ar (nem «provisória»).
   Renomear arquivo = renomear no disco **e** na referência; rodar o verificador de referências do `site/`.
8. **Duas edições (hemisfério, país, estação)**: a base é a edição da origem, traduzida; a outra é adaptação sazonal que
   mantém a lógica do produto (ex.: ritual de ano novo em janeiro nas duas). Nunca gerar a edição-base rodando a outra.
9. **Datas e fuso:** se a origem usava um fuso (ex.: Paris), o mercado novo precisa de regra própria. Se o mundo todo
   usa a mesma peça, imprimir a hora base (UTC) **e** a data local onde o dia difere nas zonas do público; registrar a
   regra e pedir a confirmação da pessoa. Recalcule o que dependia do fuso (nunca copie a data da origem).
10. **Revisão por outro agente compara com a origem** (não só «está correto?»): o prompt do revisor lista a origem, a tabela
   do item 1 e exige o relatório de divergências. Sem isso, a revisão não conta como gate.
11. **Cada decisão que a pessoa não tomou** (fuso, escolha de edição, o que cortar da página) vai para `STATUS.md` como
    «decidido pelo agente, aguarda confirmação».

## Checklist de entrega (todos marcados, com prova)
☐ tabela origem → novo · ☐ diff de texto sem divergência não justificada · ☐ diff da página (blocos, barras, popups, FAQ) ·
☐ promessas da página × entrega · ☐ legais/termos/rodapé no idioma, sem gateway/pixel/moeda da origem · ☐ imagens sem
texto no idioma antigo · ☐ referências do `site/` sem arquivo faltando · ☐ fuso/hemisfério registrados no `STATUS.md` ·
☐ revisor comparou com a origem.

## Acréscimos do caso Oferta Exemplo E (06/12/2026)
- **Conferência de página por contagem de blocos:** `section`, `h2`, `button`, `img`, `video`, `details` (FAQ) e `data-` da origem × novo. Diferença só onde há decisão registrada (ex.: pergunta «Norte ou Sul?» sai quando o mercado tem um hemisfério).
- **Legais do mercado novo:** páginas novas no idioma (renomear arquivos e todas as ligações), entidade/NIF/morada/e-mail/gateway como `[A DEFINIR PELA PESSOA]`, revisão jurídica e faixa de cookies antes de ir ao ar. Nunca herdar pixel/gateway/domínio.
- **Arte com texto do idioma antigo bloqueia ir ao ar:** lista em `trabalho/ARTE-PENDENTE.md` (abrir cada imagem; incluir fotos que mostram o hemisfério/edição errada e voseo na arte).
- **Alcance maior que tradução:** se a pessoa mandar adaptar ao mercado, vale `ADAPTACAO-CULTURAL-MERCADO.md`.

## Referência de imagem no idioma certo (regra de 06/12/2026)
Oferta espelho de outro idioma: as imagens de referência da origem (páginas, capas, bónus) estão no idioma ANTIGO e levam as palavras dele para a imagem nova. Antes de gerar o entregável, montar as **imagens-guia no idioma novo** (1 por tipo, aprovada pela pessoa) e gerar o resto em cima delas. Regra completa: `_skills/low-entregavel/SKILL.md` § PASSO 0 e § IMAGEM-GUIA.

## ⛔ ESPELHAR PRODUTO VALIDADO PARA OUTRO PAÍS: O VISUAL NUNCA MUDA (regra de 06/12/2026)
**Produto que já roda em outro idioma (ES, FR…) e vai para outro país é o MESMO produto, não uma criação nova.** Mesma ideia da modelagem de produto alheio: a imagem de referência do produto é o modelo visual e a gente só troca o que o mercado novo exige.
- **Visual = o da página aprovada da origem, idêntico:** ilustrações, cores, ornamentos, moldura, faixas, caixas, layout. **Proibido** redesenhar, «melhorar», descrever o visual de cabeça, inventar paleta ou elemento (erro de 06/12: a guia da agenda saiu em estilo chapado diferente porque o prompt era quase só texto e descrevia o visual com palavras).
- **Muda só:** o idioma/texto (já adaptado culturalmente no `produto/texto/`), e o que o mercado obrigar.
- **Dois jeitos, testar os dois com 1 página cada e ficar com o que funcionar melhor (regra de 06/12):**
  - **A — direto:** anexar a página aprovada e pedir: «esta é a minha página aprovada, hoje em <idioma origem>; refaz idêntica, em tudo igual no visual, mudando só o idioma: todo texto em <idioma novo>, exatamente o texto abaixo». Prompts `direto-*.txt` do `gerar_prompts.py`.
  - **B — base sem texto:** (1) a partir da página da origem, gerar a mesma página **sem nenhum texto** (caixas e faixas vazias, ilustração igual) = base; (2) anexar a base e pedir só o texto novo nas áreas vazias. Prompts `base-*.txt` (passo 1) e `norte-*.txt` (passo 2). Vantagem: a ref não tem palavra nenhuma para copiar.
- A base sem texto, uma vez boa e aprovada pela pessoa, é a «imagem-guia» do tipo (`refs-guia-<idioma>/`). Detalhe de gates: `low-entregavel` § «OS 5 GATES».


> **Antes de espelhar qualquer ativo (06/12/2026):** inventário de mercado — `ADAPTACAO-CULTURAL-MERCADO.md` § PASSO 0 e `scripts/varrer-marcas-mercado.py`. O que só existe na origem (hemisfério, voseo, mate, bandeira, «celular») se TIRA, não se renomeia.
