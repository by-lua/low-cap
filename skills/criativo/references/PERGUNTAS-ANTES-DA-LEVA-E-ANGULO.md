# Antes de qualquer leva de vencedores — lição de casa, 2 perguntas e ângulo novo (regra de 19/11/2026)

Erro real 19/11/2026 (Oferta Exemplo E): a pessoa citou 2 vencedores novos e o agente assumiu (1) que só eles entravam,
(2) que era remix básico e (3) a oferta errada (AR em vez de FR). Depois, em vez de analisar os vencedores, jogou
perguntas na pessoa. **Citar um vencedor não significa «só ele» nem «só remix». E a análise é do agente: a pessoa decide
o que fazer, o agente descobre o que os dados mostram.**

## 0. Oferta e mercado: NÃO se pergunta
O mercado é o da oferta (`OFERTAS/<slug>/`). Se o pedido não nomeia a oferta e o produto existe em mais de um mercado,
deduzir pelo contexto (onde estão os vencedores citados, qual está em tráfego com venda, a conversa) e dizer numa linha
qual foi usada. Espelhar no outro mercado só se a pessoa pedir.

## 1. Lição de casa (o agente faz SOZINHO, antes de falar com a pessoa)
**Fonte dos dados de venda (regra de 19/11/2026):**
- **Oferta com Trackeador** (dashboard ligado): o agente PUXA sozinho os criativos que já venderam, estejam ou não ativos ou
  conectados, com `python3 -I _skills/criativo/scripts/vendas-por-criativo.py --org <alias> --dashboard <nome|id> --filtro
  <trecho da campanha da oferta>`. O alias da org, o dashboard e o filtro moram em `OFERTAS/<slug>/criativos-validados.md`
  (§ Fonte Trackeador), nunca na skill. A pessoa não precisa listar nada: ela diz «faz o remix do X e do Y» e o agente já
  tem os números. O script soma por criativo, separa remarketing, lista anúncio removido que ainda tem venda (só o ID) e
  dá as vendas por formato (base da composição 1-3-9).
- **Cuidados do comando:** período = `last_30_days` (`30d`, `90d` e `max` não existem e caem em silêncio nos últimos 7
  dias); o dashboard pode misturar ofertas (filtrar pela campanha); o painel mostra o ciclo de vida inteiro e o comando só
  a janela pedida: conferir se bate com o painel.
- **Oferta sem Trackeador:** como sempre, a pessoa diz quais criativos venderam e o agente grava em `criativos-validados.md`.

Abrir `OFERTAS/<slug>/criativos-validados.md`, a pasta de cada vencedor (`anuncio.md`, `spec.json`) e `ATIVOS.md`.
Responder, com os dados:
1. **Que formato vende?** Contar vídeo × estática × animada entre os validados.
2. **Qual o estilo dentro do formato?** Por peça: pessoa aparece (abre, fecha, segura capa ou páginas abertas) × só
   material; o que mostra do produto (capa, páginas, gravação do painel, «por dentro»); mostra preço ou não; tipo de cena.
   Ver nos `spec.json` com que take cada vencedor abre e fecha.
3. **O que se repete e o que varia?** O que se repete é o que vende; o que varia mostra o que dá para mexer.
4. **Onde há lacuna?** Formato ou estilo que venceu num lado e nunca foi feito no outro (ex.: cena de vídeo vencedor que
   nunca virou imagem; pessoa segurando o material que só existe em vídeo).
5. **Que cruzamentos o dado sugere?** Vídeo vencedor → imagem; pessoa ↔ só material; cena vencedora em outra superfície,
   roupa, luz ou página/mês; mesma abordagem com ângulo novo. Marcar quais mexem no produto oficial (cor/arte da capa,
   ano) e por isso dependem de OK da pessoa e de registro em `ATIVOS.md`.
Gravar o resultado em `criativos-validados.md` («Leitura de padrões») e apresentar à pessoa **junto** das perguntas.

## 1b. Composição da leva 1-3-9 (regra, 19/11/2026) — sai da análise da OFERTA, não de número fixo
> **SUPERADA em 09/12/2026 como forma de montar a leva:** a estrutura vigente é `TESTE-POR-ANGULO-ESTRUTURAS-1-3-9-E-1-1-5.md` (cada conjunto/campanha = 1 ângulo + 1 página). Esta seção só vale como leitura de qual formato a oferta vende.

A leva de teste 1-3-9 tem **9 criativos**. O formato que a oferta VENDE ocupa 5 dos 9; o outro formato ocupa 4.
1. **Formato dominante = o que vendeu na oferta** (somar vendas por formato nos validados e no Trackeador):
   - vende mais vídeo → **5 vídeos + 4 imagens**;
   - vende mais imagem → **5 imagens + 4 vídeos**.
2. **Imagens alternam animada e estática** (ex.: 4 imagens = 2 estáticas + 2 animadas), ou só uma das duas se a oferta
   mostrar que só uma vende; a análise decide.
3. **Dentro do formato dominante, o estilo que vende vale para 4 das 5 peças e 1 fica sem ele** para testar a ausência.
   Ex.: se o que vende é a pessoa segurando o material, 4 dos 5 vídeos abrem com ela falando e 1 abre só com o material.
   Dos 4 com pessoa, variar o que ela segura (páginas abertas × capa).
4. As imagens podem nascer de cenas de vídeo vencedor e de imagens vencedoras (copo azul); pessoa em imagem só se a
   análise não mostrar que ela vendeu mal.
5. Isto substitui a leva fixa «3 vídeos + 4 imagens» da ficha C2. A regra «≥ 4 de 9 com a expert aparecendo e falando»
   continua valendo quando a pessoa é o estilo que vende.

## 1c. Ângulo novo em TODO teste (preferência fixa, 19/11/2026)
Em todo teste de criativos novos, qualquer que seja a estrutura (1-3-9, 3 campanhas 1-1-3, outra), **3 criativos são
ângulos novos**. Não se pergunta se terá: terá.
1. **Estrutura — onde ficam os 3 de ângulo:** no **1-1-3** (3 campanhas × 3 criativos) uma campanha inteira é o teste de
   ângulo; no **1-3-9** (1 campanha × 3 conjuntos) os 3 criativos de ângulo novo ficam juntos num **conjunto próprio**.
   Em ambos, os 3 levam ângulos diferentes com o formato mantido, para o ângulo ser a única variável; as outras peças
   levam os vencedores (remix básico e híbrido).
2. **De preferência a partir de vencedores:** pegar o formato/cena/pose que vendeu e trocar só o ângulo (tipo C). Ângulo que
   nasce do zero só quando nenhum vencedor serve de mãe de formato.
3. **Todos os vencedores entram na análise** (o agente puxa do Trackeador; § 1); a decisão é de quais viram mãe.
4. Os 3 ângulos saem de características reais da `OFERTA.md`, ainda não usadas pelos vencedores (§ 3 e § 4); ângulo que
   já testou e perdeu não repete.
5. Resultado: a ficha da leva marca as 3 peças de ângulo (campanha/conjunto, mãe de formato, ângulo, bolha, emoção, inimigo) e a
   composição por formato (§ 1b) é preenchida em volta delas.

## 1d. Como apresentar a leva (preferência fixa, 19/11/2026)
Ao mostrar os criativos, agrupar por campanha/conjunto e, **para cada peça, dizer o que é E por que foi escolhida, com o dado que a justifica**
(vendas, ROI, formato que vende, estilo que se repete, lacuna, regra). Quem lê precisa saber o motivo de cada escolha, não só a lista.
Marcar o que é rascunho (ex.: gancho ainda a aprovar) e o que depende de decisão.

## 1e. TESTE = 9 CRIATIVOS: 6 REMIX DE VENCEDOR + 3 DE TESTE ISOLADO (regra, 26/11/2026; corrige a composição da § 1b)
> **SUPERADA em 09/12/2026:** montar o teste por ângulo, conforme `TESTE-POR-ANGULO-ESTRUTURAS-1-3-9-E-1-1-5.md` (1-3-9 com 3 formatos por conjunto, ou 3 × 1-1-5).

Motivo: o 1-3-9 de 22/11 misturou remix, ângulo novo e imagem e nenhuma peça teve gasto para dar sinal. Estrutura: **1-3-9** (1 campanha, 3 conjuntos) **ou 3 campanhas × 3 (1-1-3)**; a conta é sempre **9 criativos**.
- **6 criativos = remix de vencedor no formato vencedor** (2 grupos de 3, mãe vencedora diferente por grupo). Outro formato só em 1 ou outra peça quando o teste precisar.
- **3 criativos = conjunto (ou campanha) SEPARADO que testa UMA coisa:** ângulo novo **ou** formato novo (nunca os dois). Ângulo novo nasce **de uma mãe vencedora com o ângulo trocado**, não do zero (do zero só depois de validar o ângulo em aquecimento). Ângulo que a pessoa já viu não funcionar (ex.: ritual do mês no <Oferta Exemplo>) não repete.
- Escolha do formato dominante pelo que a OFERTA vende (vídeo no <Oferta Exemplo>); imagem só entra como teste de formato no conjunto separado.
- A ficha declara a pergunta do conjunto separado. Tudo que vai ao ar é remix de vencedor ou teste isolado declarado.
(Vale o resto: remix só de vencedor, gancho no estilo dos vencedores com OK da pessoa, pose do material, espiral físico. A regra «3 de ângulo novo em todo teste» (§ 1c) é este conjunto separado quando ele for de ângulo.)

## 2. As 2 perguntas (só o que é decisão dela, já com a leitura acima na mesa)
Usar quando o pedido for remix, variação, «mais criativos do que validou», «nova leva dos vencedores». Uma mensagem só.

1. **Quais vencedores entram.** Mostrar a lista do registro (com data e formato) e perguntar: só os que ela acabou de
   citar, ou também os anteriores? Se faltar o registro, perguntar quais são e gravar na hora.
2. **Que tipo de leva**, propondo a sua recomendação com base na lição de casa:
   - **A. Remix básico** — mesmo ângulo; troca gancho, cena, corpo e CTA com pequena mudança. Procedimento:
     `VARIACAO-VIDEO-VENCEDOR.md`.
   - **B. Teste de ângulo** — ângulo novo (§ 3). **Total** (a leva toda) ou **parcial** (parte remix, parte ângulo; o
     teste isola o ângulo porque o formato é o mesmo).
   - **C. Híbrido** — a abordagem que venceu com ângulo novo: formato/pose/cena do vencedor com outra dor, **vídeo
     vencedor → imagem** (estática ou animada), ou a mesma abordagem em outro formato.

## 3. O que é ângulo (e o que NÃO é)
Ângulo = **outro motivo para a pessoa agir**, ligado a outra característica real do produto ou a outra emoção, outro
inimigo, outra crença contrariada, outro risco, outra prova, outro «por que agora». Quem vê é outra bolha.
- Analogia da pessoa: vender um celular. Falar da câmera de outro jeito (outro recurso da mesma câmera) = mesma bolha. Falar
  da bateria = outro ângulo, outro público. Listar todos os recursos juntos não é ângulo.
- **Variação por sinônimo = o mesmo anúncio.** Gate: duas peças com a mesma dor, emoção, inimigo, prova e CTA são uma só
  para o Meta e para o comprador, mesmo com gancho, cena e voz diferentes.
- Exemplo real (aula do perfil High Copy, vídeo 1): criativo de frota morreu; a equipe subiu 5 variações «economize até
  40%», «reduza custos em 40%», «dinheiro no bolso…» = a mesma frase 5 vezes. Solução: ângulo novo (desconfiança): o
  desperdício escondido nas paradas que o rastreador não mostra. Mesmo produto, parece outro universo.
- Exemplo 2 (vídeo 4): agência com 10 clientes e um template; em vez de trocar palavra-chave, mudar o sentimento
  principal por cliente (revolta com a conta, segurança patrimonial).
- **Regra do celular (Mentor; preferência fixa, 19/11/2026):** se o que vende é a câmera, o ângulo novo é a bateria: **um
  criativo dedicado a UMA coisa, que fala com a bolha de quem se importa com ISSO.**
- **Não existe uma via única; depende do produto e do caso.** O ângulo novo pode vir de: (a) **outra característica/benefício**
  (câmera → bateria); (b) **outro público ou estágio** (iniciante × praticante); (c) **outra emoção/inimigo** (aula do High
  Copy: de ambição para desconfiança). A leva escolhe a via e **declara na ficha qual foi**; pode misturar vias entre os 3.
- **O que NUNCA é ângulo novo:** listar todas as características juntas (o inventário: câmera, sistema, bateria…); outro aspecto
  da mesma característica (outra coisa da câmera); sinônimo da mesma frase; trocar cor, voz ou cena sozinha.
- **Como achar:** (1) ler a fala dos vencedores (`spec.json`) e marcar o que eles vendem, a que público falam e qual gatilho usam
  (Surpresa · Novidade · Mudança de vida); (2) listar as características reais da `OFERTA.md` e os públicos/estágios possíveis;
  (3) propor ângulos que os vencedores só citam de passagem ou nunca citam, **cada um com bolha própria, diferente dos vencedores
  e entre si**; (4) gatilho diferente do dos vencedores quando der.
- **Gate (antes de propor):** o ângulo tem bolha própria; não é o inventário, nem outro aspecto da mesma característica, nem
  sinônimo. **Erro real 19/11/2026 (Oferta Exemplo E FR):** o agente impôs duas definições rígidas seguidas («emoção e inimigo
  diferentes», depois «só característica»); a pessoa preferiu a proposta por público/emoção e disse que depende. Mostrar as vias
  possíveis e deixar a pessoa escolher, sem travar numa só.

## 4. Como montar uma peça de ângulo novo (não é remix)
1. Abrir `OFERTAS/<slug>/OFERTA.md` (o que vendemos, dor, cena, o que NÃO é). Listar as características reais; o ângulo
   nasce de uma delas. Conferir `criativos-validados.md`: ângulo que já é o dos vencedores não é novo.
2. Ficha por peça: **mãe de formato** (qual vencedor dá a abordagem/pose/formato) · **ângulo** (característica · bolha
   que se reconhece · emoção · inimigo · prova visual) · **primeira frase/título** (nomeia a bolha) · corpo · CTA ·
   cena (ficha de cena) · formato. Gancho de ângulo novo é escrito para a ficha (diferente do remix, onde o gancho vem
   do banco) e **a pessoa aprova o texto antes de gerar**; só com promessa que o produto tem, sem resultado mágico.
3. Elenco, voz, regras de imagem/vídeo e `anuncio.md` completo valem igual. Registro em `ATIVOS.md` § 4:
   «ângulo novo: <nome> · mãe de formato: CTV N».
4. Peças de ângulos diferentes entram no mesmo teste com o mesmo formato, para o ângulo ser a única variável.
   **Cena nova mesmo assim (preferência fixa, 19/11/2026):** peça de ângulo novo também muda roupa, ambiente e câmera, como no
   remix; nunca a mesma cena do vencedor só com a fala trocada. Se o ângulo mostra outra parte do material (outra página,
   outro mês, a agenda em vez do calendário), a cena mostra essa parte.
5. Ângulo tem de ser verdadeiro (escassez, exclusividade e números só se existirem) e específico do mercado da oferta:
   o que diferencia num mercado pode ser o normal em outro (ex.: calendário nativo do hemisfério do país não é novidade lá).
   Ângulo e gancho de uma oferta não migram para outra sem reescrever (elenco, língua, moeda, preço, palavras proibidas).
