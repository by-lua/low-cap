# Adaptação cultural a um mercado — quando a pessoa diz «não só traduza, adapte» (06/12/2026)

Vale quando a oferta nova é o **mesmo produto** de uma oferta nossa, mas a pessoa manda **adaptar ao mercado** (não só traduzir). Caso real: Oferta Exemplo E → Portugal (PT-PT). Pasta do caso: `LOW-<ORGANIZAÇÃO>-NOVA/Oferta Exemplo E/` (modelo de tudo abaixo).

## Como isto convive com `OFERTA-ESPELHO-IDIOMA.md`
- **Estrutura continua espelhada:** mesmas secções, mesma ordem, mesmo número de caixas/itens, mesmo visual. A contagem origem × novo ainda se confere.
- **Conteúdo passa a ser do mercado, por ordem expressa da pessoa:** datas, feriados, tradições, plantas, comida, lugares, figuras folclóricas, fuso. Cada diferença de contagem tem justificativa escrita no relatório.
- Sem ordem expressa da pessoa de adaptar, vale só a tradução fiel (`OFERTA-ESPELHO-IDIOMA.md`). A pessoa pode limitar o alcance («calendário e agenda para Portugal mesmo»); o resto segue espelho.

## PASSO 0 — INVENTÁRIO DE MERCADO, antes de qualquer geração (regra de 06/12/2026: «internacionalizar uma oferta, isso era pra ser óbvio»)
**Buraco que existia:** esta skill cuidava do TEXTO (calendário, agenda, bónus) mas não mandava varrer **todo ativo da origem** (imagem do site, capa, foto, vídeo, painel, página A4, checkout) à procura do que só existe no mercado de origem. O hemisfério («Edição Norte y Sur», «Rueda del Sur»), o voseo, o mate, a bandeira e o «celular» ficaram dentro das imagens e só apareceram quando a pessoa viu o resultado. Regra: **internacionalizar = decidir o que muda ANTES de gerar, não corrigir depois.**
1. **Inventariar** cada ativo da origem (abrir imagem por imagem e vídeo por quadro; ler o `site/`, o painel, os criativos, os bónus) e listar numa tabela `trabalho/INVENTARIO-MERCADO.md`: ativo · o que só vale na origem · o que fazer (TIRAR / TROCAR / MANTER).
2. **Categorias que sempre se procuram:** hemisfério e estação (e tudo o que depende dele: «edição Norte y Sur», mês↔estação, bandeira de data); regionalismo e voseo (celular/telemóvel, colectivo, heladera, «prendé»); objetos e comida locais (mate, bombilla); bandeiras e símbolos nacionais; moeda, preço, fuso e hora; feriados e datas locais; unidades, formato de data e papel (A4/Letter); nomes de pessoa, cidade e empresa; plataforma de pagamento e meios locais; leis e garantias do país; sotaque e vocabulário da voz (narração, legenda); a PESSOA em cena (a expert do mercado novo).
3. **Conceito que NÃO existe no destino é TIRADO, nunca renomeado.** «Edição Norte y Sur» num país só do hemisfério norte não vira «Edição Roda do Norte»: sai a escolha de edição (faixa trocada por «Edição Portugal» ou removida). Trocar o nome do conceito mantém o conceito, e foi o erro de 06/12.
4. **Rodar o varredor de texto** `scripts/varrer-marcas-mercado.py <pasta da oferta> --origem es|fr` antes de gerar (cobre `.md`, prompts e `.html`; imagem se vê a olho, por recorte).
5. **Mostrar o inventário à pessoa junto do plano** (custo, quantidade) e só gerar depois do OK. Ativo sem linha no inventário não se gera.

## Passo a passo (nesta ordem)
1. **Gravar o pedido literal** em `pesquisa/da-pessoa/<data>-pedido.md` (e a foto/expert que ela mandar).
2. **Fazer backup dos textos** em `produto/texto/_antes-<adaptacao>-<data>/` antes de editar.
3. **Gerar as duas bases por script, nunca de cabeça ou à mão:**
   - **Hora local:** converter todo evento astronómico (UTC) para o fuso do mercado com `zoneinfo` (`Europe/Lisbon` etc.), gravar `trabalho/eventos-<ano>-<mercado>.json` (UTC, hora local, dia muda?, mês/dia locais). **Evento que muda de dia muda de célula no calendário** e em todo texto do mês. UTC sai do texto do produto do mercado local único.
   - **Datas do mercado:** feriados nacionais/municipais e tradições calculados por script (Páscoa pelo algoritmo gregoriano; Carnaval = Páscoa − 47 d; Corpo de Deus = Páscoa + 60 d), `trabalho/datas-<mercado>-<ano>.json` com dia da semana. Nenhum trabalhador inventa data fora deste arquivo.
   - Modelo dos dois scripts: `_skills/low-ticket/scripts/gerar-base-mercado.py <pasta da oferta>` (copiar e trocar fuso/feriados; versão original em `LOW-<ORGANIZAÇÃO>-NOVA/Oferta Exemplo E/trabalho/gerar-base-portugal.py`).
4. **Tabela «âncora cultural de cada mês»** no briefing (mês → tradição do mercado → ligação ao tema da roda). Calendário, agenda e bônus usam a MESMA âncora; sem tabela, cada trabalhador inventa a sua.
5. **Briefing em arquivo** (`trabalho/BRIEFING-ADAPTACAO-CULTURAL-<MERCADO>.md`): o que fica igual, o que muda, regras de língua, segurança (fogo/vela com alternativa LED), entrega obrigatória (relatório com contagens antes × depois, lista de adaptações, «a confirmar com a pessoa», `grep` final). Trabalhadores recebem **caminhos absolutos** (caminho relativo `produto/texto/...` foi resolvido contra a pasta da origem no aviso do Overclock).
6. **Trabalhadores em paralelo, um arquivo por trabalhador** (calendário · agenda · bônus e apoio), cada um acrescenta fontes a `trabalho/FONTES-CULTURAIS-<MERCADO>.md` marcando **«certo» / «a confirmar com a pessoa»**. Costume popular nunca vira facto histórico.
7. **Conferência do orquestrador** (rodar `_skills/low-ticket/scripts/conferir-adaptacao.py <pasta da oferta>`; não aceitar «pronto» sem): grade de dias × calendário real; todos os eventos no dia/hora locais; `grep` de UTC, fuso antigo, língua/regionalismos da origem; contagens antes × depois; ES (origem) intocada (`find -newermt`).
8. **Montar as imagens-guia no idioma novo** (1 por tipo de página, aprovada pela pessoa; `low-entregavel` § PASSO 0). **Só depois** regerar os prompts de imagem e rodar o QA de prompts (`low-entregavel` § PT-PT). Página de imagem gerada antes da adaptação fica superada: avisar o custo perdido.
9. Dúvidas de costume regional (ex.: doze passas, extensão regional de um costume) vão ao `STATUS.md` como «decidido pelo agente, aguarda confirmação».

## Erros que este fluxo evita (06/12/2026)
- Página de teste gerada ANTES da adaptação (20 créditos) ficou superada: adaptar texto primeiro, imagem depois.
- Trabalhador que inventa data/feriado: a base por script impede.
- Mesmo mês com âncora diferente no calendário e na agenda: a tabela de âncoras impede.
- Eclipse: não afirmar quanto se vê no mercado sem fonte; manter «consulta o mapa de visibilidade da NASA».

## Lições da execução (06/12/2026)
- **Relatório do trabalhador não substitui conferência.** Conferir pelo disco: contagens antes × depois por arquivo, `grep` de proibidos, grade, eventos. Aviso de «pane interrompido» (reinício do app) pode chegar depois de ele já ter entregue: olhar a hora de gravação dos arquivos e o relatório antes de reabrir trabalho.
- **Se o Overclock cair (MCP desconectado):** não dá para `pane_close`/`pane_list`; avisar a pessoa e seguir só com o que está no disco.
- **Gerador de prompts muda junto com o texto:** UTC → «Horas de Lisboa», ícone novo (🇵🇹 → «a tiny flag of Portugal icon»), marcas de dia que mudou de célula. O QA também (aviso se marcas 🇵🇹 do texto ≠ prompt; erro se sobrar «UTC»). Modelos atualizados em `low-entregavel/modelos/calendario-agenda/`.
- **Prioridade de marcas no dia cheio (>3):** feriado/tradição e fenómeno lunar ficam; o Sol (☀) sai primeiro.
- **Agenda adaptada fica ~8 linhas maior** (mais itens culturais): prompts de agenda passam de 600 palavras → testar a página antes do lote.
- **Mensagem da pessoa no meio do trabalho (ex.: regra de checkout PT) vai para a skill certa na hora** (aqui `low-checkout`: oferta por variação × combinação de bump; cartão direto na Hotmart = a confirmar).
- **`CLAUDE.md` da oferta nova nasce de modelo e envelhece em minutos:** ao mudar uma decisão (expert, adaptação cultural), reescrever as linhas antigas, não só acrescentar.
- **Texto adaptado + prompts + página de teste → lote → conferência por recorte.** Detalhe e causas de palavra errada: `_skills/low-entregavel/SKILL.md` § «Palavra errada na imagem».


## REGRA GERAL — TERMO QUE PEDE ADAPTAÇÃO CULTURAL SEMPRE SE ADAPTA (Lua, 15/12/2026)
Vale para toda oferta, todo idioma e todo país, em criativo, página, anúncio, voz, legenda e texto na imagem, **sem a pessoa ter de pedir «adapte»**. Ao passar uma oferta/peça para outro idioma ou país, o agente procura os termos que têm carga cultural ou que a comunidade local diz de outro jeito (nome de festa, ritual, prática, objeto, unidade, feriado, tratamento, medida, moeda, expressão) e **adapta ao uso local em vez de traduzir ou deixar o original**.
- **Termo que ficou no original só vale se o mercado usa o original** (ex.: palavra que a comunidade local já diz assim). Na dúvida, perguntar com a lista na mão; nunca deixar passar.
- **Glossário do mercado:** cada oferta/idioma mantém `GLOSSARIO-CULTURAL.md` (termo de origem → termo do mercado → onde vale: fala, legenda, texto, imagem). O agente lê antes de escrever roteiro, copy ou prompt de imagem e acrescenta cada termo novo na hora. Termo da pessoa vira linha do glossário no mesmo ato.
- **Texto na imagem também:** prompt de imagem leva o termo adaptado (a imagem com o termo antigo é regerada).
- Convive com as exceções por oferta (ex.: página europeia neutralidade de categoria sensível) e com o texto do entregável, que só muda quando a pessoa mandar.
- **Caso 1 (15/12/2026): Oferta Exemplo E** — «nicho» vira «festividades» nos criativos novos (fala, legenda, anúncio, imagem). Registrado no `CLAUDE.md` da oferta.
