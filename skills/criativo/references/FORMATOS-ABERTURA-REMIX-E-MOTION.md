# Formatos de abertura, remix e motion padrão (regra de 07/12/2026)

Vale para criativo NOVO e para REMIX, em toda oferta. A pessoa não quer pedir isso toda vez: ao pedir remix ou criativo, o agente já pensa nestes formatos e **varia entre eles** na ficha da leva (nem todo remix leva a mesma abertura).

## Regra de ouro
Todo criativo nosso tem **takes de material** (o produto na tela/papel, texto do material). O que varia é o que vem ANTES: abertura com expert/UGC, motion, ou direto no material.

## Receitas de sequência (misturar nos remixes)
| # | Sequência | Quando usar |
|---|---|---|
| A | Pessoa segurando o material (capa full-bleed) → material | abertura clássica; no máx. 1-2 por leva |
| B | **Expert com microfone de lapela falando** → motion → material | gancho de autoridade/explicação |
| C | Expert falando → material (sem motion) | gancho curto, direto |
| D | Só **motion** → material | gancho conceitual (dor, método, lista de erros) |
| E | **Caixinha de perguntas**: expert segura/lê a pergunta do seguidor (cartão branco com topo escuro, texto da pergunta) → responde → material | objeção, dúvida comum («é coisa do mal?») |
| F | **Tela dividida**: material passando em CIMA, expert falando EMBAIXO, legenda amarela/branca grossa no meio; depois corta e fica só o material | remix de vídeo vencedor; reaproveita take da expert |
| H | **Personagem animado da oferta** (criar e aprovar antes se não existir; aparece só na abertura, 1 cena em vídeo; depois motion → material como sempre) — ver seção abaixo | variação de formato do remix | personagem + takes do banco |
| G | Expert com objeto que representa o produto (carta de nicho, nicho, estetoscópio…) → motion → material | abertura sem material na mão |

## Formato F (tela dividida): a expert de baixo NÃO segura o material (Lua, 07/12/2026)
Em cima passa o material (takes do entregável); embaixo a expert aparece SÓ ELA falando: sem caderno, sem calendário, sem capa na mão (o material já está na metade de cima; os dois juntos poluem e a metade de baixo corta o caderno). Pode ser **sem nada nas mãos** ou **com microfone de lapela/clip preto pequeno** (ver «Microfone da expert»). Mesa/cenário da profissão ao fundo, rosto base, enquadramento de peito para cima. Imagem inicial gerada ANTES do vídeo e mostrada à pessoa; só então o clipe.

## Formato H — PERSONAGEM ANIMADO da oferta (Lua, 08/12/2026)
Formato novo para variar o remix (a lógica da mãe fica; ver `VARIACAO-VIDEO-VENCEDOR.md` § 0): um **personagem animado próprio da oferta** (mascote/ilustração, nada de pessoa real nem de personagem de terceiro) conta a história no lugar da expert.
- **Personagem da oferta:** conferir antes se a oferta já tem um (`ATIVOS.md` da oferta). **Se não tem, criar e DECIDIR com a pessoa ANTES de produzir:** gerar as imagens do personagem (rosto/corpo base, 2–3 poses, na identidade visual da oferta), mostrar numa folha, só seguir com o OK dela; depois salvar o personagem como ativo da oferta (`criativos/PERSONAGEM/`) e registrar no `ATIVOS.md`, como a mulher e o homem base.
- **Estrutura = a de sempre (Lua, 08/12/2026): personagem → material, ou personagem → motion → material.** O personagem aparece **só na abertura, numa única cena gerada em vídeo** (1 clipe curto, ele falando/se mexendo). **Não se criam outras poses nem outras imagens dele**; depois dele o criativo segue como qualquer outro: motion preto (se a receita usar) → takes do material → cena final em motion com CTA, legenda amarela karaokê.
- Roteiro adaptado ao formato, mesma lógica e mesma pessoa gramatical da mãe; folha de roteiro aprovada antes de gerar (regra do remix com formato novo).
- Imagem do personagem aprovada antes do clipe, como em todo vídeo.

## Expert: nunca só ela sobre o material
Cenário e objeto combinam com a profissão/tema: médica com algo médico, nicho com carta, católica com nicho/terço. Material do produto aparece depois, não necessariamente na mão dela.

## Caderno espiral — correção fixa (regra de 07/12/2026)
Caderno/material **aberto em 2 páginas**: a espiral fica **no MEIO** (na dobra entre as duas páginas), NUNCA em cima nem nas duas bordas. Já saiu imagem com 2 espirais em cima: reprovada. Fechado com capa: espiral na lateral. Todo prompt de cena com caderno aberto diz por extenso: «open spiral notebook, two pages side by side, ONE spiral binding running vertically down the CENTER fold between the pages, no spiral on top, no second spiral». Conferir a imagem antes de mostrar à pessoa.

## Microfone da expert
Microfone de lapela/clip preto pequeno na mão, perto do queixo, falando para a câmera (selfie vertical), fundo de casa/estante, legenda grossa branca no meio. Referência: `motion-padrao-preto/ref-expert-microfone-caixinha.png`.

## Motion padrão da casa (PRETO — pessoa, 07/12/2026)
> **Motion com voz e legenda em frases (Lua, 08/12/2026):** para motion explicativo narrado (Remotion), a receita completa e as regras de legenda/título estão em `MOTION-REMOTION.md`.
Referência: `motion-padrao-preto/ref-grade-motion-preto.jpg` (vídeo de nicho que ficou muito bom).
- **Ferramentas:** `scripts/motion-preto.py` (cenas por especificação: desordem, pagina, grade, lombadas, linha, checklist) e `scripts/montar-motion-takes-card.py` (voz + motion + takes + legenda amarela + cena final). Cada criativo escreve seu spec com as cenas da copy dele.
- **As animações do motion NÃO são sempre as mesmas (Lua, 08/12/2026):** a referência define só o ESTILO (preto, linha branca fina, título pequeno, legenda serifada). Os desenhos, as cenas e os números mudam a cada criativo para acompanhar a copy daquele criativo (o que a fala diz naquele trecho vira a imagem do motion); não reutilizar o mesmo motion em vários criativos.
- Fundo **preto liso**; desenho em **linha branca fina** (wireframe: cartões com ícone de play, círculo da memória, grade de quadradinhos, constelação de pontos).
- **Título pequeno branco centralizado no topo** com numeração («1 · El librito de la caja», «2 · Saltar de clase en clase», «3 · Un mapa para cada carta»).
- **Legenda em serifada branca (fonte tipo Times/Georgia) embaixo**, palavra por palavra, sincronizada com a voz.
- Um conceito por tela; elementos entram aos poucos; número grande branco para contagem («78»).
- Fecho: o material real aparece (mockup/folhas empilhadas), texto «N mapas visuais…», botão branco arredondado «Más información» + setas «⌄» para baixo.
- **Todo criativo de vídeo termina numa CENA EM MOTION com CTA (Lua, 07/12/2026), nunca num card parado:** fundo preto, páginas do material entrando em leque com zoom lento, linha «N mapas visuales…», botão branco arredondado e setas pulsando. Script: `scripts/card-cta-motion.py` (5 s, mudo). Vale também para os formatos com tela dividida e expert.
- **Legenda amarela de sempre = karaokê v2:** frase branca parada, só a palavra ativa fica amarela, a 70% da altura (tela dividida: no meio, na linha da divisão). NÃO aparece sobre o trecho de motion preto (ali a legenda é a serifada branca). Fallback sem Remotion: `scripts/legenda-karaoke-ass.py`.
- Entre motion e material entram takes do material real (tela, tablet, celular, dedo apontando).
- Variação permitida: fundo BRANCO ou tom escuro quente com linha clara. O padrão sem pedido = preto.
- Quando a pessoa pedir «criativo com motion» sem estilo: usar este.

## Motion preto — LIÇÕES (Lua, 08/12/2026; Oferta Exemplo B AR, CT15/CT16)
1. **A ilustração tem de ter a ver com a copy e com o produto.** Cada cena do motion mostra o que a fala daquele trecho diz, usando o objeto do produto/tema (no Oferta Exemplo B: a **nicho aberta/fechada** desenhada em linha). Desenho genérico (páginas soltas, caixinhas, grade de quadrados sem ligação com o tema) foi reprovado: «não parece ter nada a ver».
2. **Não desenhar «a página do material» em wireframe:** ficou pobre. O material real aparece nos takes e na cena final; no motion o objeto-símbolo do tema (nicho, carta, calendário…) carrega a ideia.
3. **Cada criativo tem as SUAS cenas;** nunca repetir o mesmo motion em dois criativos da leva. Exemplos que funcionaram: «me perdía» = nicho aberta com linhas embaralhando e «?» flutuando; «descubrí el mapa» = trajeto tracejado com pins nascendo sobre a nicho; «73 libros» = 46 (Antiguo) + 27 (Nuevo) = 73 lombadas subindo; «sin guía» = nicho fechada com setas «?» para todo lado; «línea de tiempo» = linha atravessando a nicho aberta nó a nó; «plan de lectura» = 12 meses com marcas aparecendo.
4. **Ordem do conteúdo = a da mãe;** a fala de cada cena é a ideia correspondente da mãe (primeira pessoa se a mãe é UGC em primeira pessoa). Duração da cena = duração da voz + 0,6 s (a voz é gerada ANTES e o motion se ajusta a ela).
5. **Layout:** título pequeno no topo (y≈200), desenho no miolo (nada acima do título), legenda serifada branca embaixo (y≈1640), número grande não pode cobrir o título.
6. **Ferramentas (todas em `scripts/`):** `motion-preto.py` (tipos `nicho_perdida`, `nicho_mapa`, `nicho_73`, `nicho_cerrada_sin_guia`, `nicho_linha`, `nicho_plan` + genéricos; para outro tema, acrescentar o objeto-símbolo da oferta como função nova, sem texto de oferta dentro do script) e `montar-motion-takes-card.py` (voz → motion → takes com legenda amarela karaokê → cena final em motion com CTA, com gancho opcional na frente). Config por criativo em `montagem-config.json` na pasta do criativo.
7a. **A fala do motion tem de dizer o OBJETO pelo nome (Lua, 08/12/2026):** quando o motion abre o criativo (sem gancho falado antes), a fala não pode usar pronome sem referente. «Siempre intentaba leerla» (certo no CT1, que tem gancho antes) vira «Siempre intentaba leer **la nicho**» no motion de abertura. Conferir a 1ª fala de cada motion: o produto/tema aparece por extenso.
7. **Takes diferentes por criativo** (não repetir a ordem de takes entre criativos da mesma leva).
8. **Tema novo = função nova de cena (09/12/2026, 4 Evangelhos):** uma cena por ideia da fala, desenhada com o objeto do tema; funções `evang_marcadores`, `evang_rey`, `evang_siervo`, `evang_salvador`, `evang_dios`, `evang_convergen` já existem em `motion-preto.py` como modelo de como acrescentar (sem texto de oferta no script; número e legenda vêm do spec). Fluxo: copy → falas por cena na ficha (mostrar à pessoa) → cenas no script → `montar-motion-takes-card.py` (voz ElevenLabs → motion com duração da voz + 0,6 s → takes → CTA).
9. **QA do final antes de mostrar:** folha de quadros do vídeo inteiro (1 quadro a cada ~2 s) e conferir cena a cena: o desenho bate com a fala, título e legenda legíveis, nada fora da zona segura, takes sem caneta que vira e sem mão trocando de lado (`scripts/qa-take-quadros.sh`).
10. **Criativo só de takes com narração (sem motion):** `"motion": []` no config; cada take dura (soma das falas + gaps)/nº de takes e não pode passar da duração do take (senão a imagem acaba antes da voz): ajuste o nº de takes ou o tamanho das falas.

## Onde cada tipo entra na ficha da leva
Na coluna «Fonte das cenas» da ficha, escrever a receita (A–G). Remix de vídeo = mãe fixa + receita diferente em cada peça.

**Montagem do formato F (conferido 08/12/2026, erro da leva CTV 113):** metade de cima = material (1080×960), metade de baixo = expert (1080×960, clipe quadrado), divisão exata no meio (y=960); a **legenda da abertura fica CENTRALIZADA em y=960 (na linha da divisão)**, não a 70%; só depois da abertura corta para material em tela cheia e a legenda volta a 70% (y=1400). `montar_v2.py`: `abertura.legenda_y = 960`.

## «Motion» = motion PRETO, e a copy é NOVA: a DOR da compradora → o material é a solução (Lua, 08/12/2026, CTV 111 FR)
Erro real: o remix «motion + material» saiu com a MESMA fala da mãe e texto animado por cima dos takes. Reprovado duas vezes. Regra:
1. **Começa com motion preto, depois material** (depois o CTA em motion). Nunca texto/título animado sobre os takes e nunca a copy da mãe só reescrita.
2. **Antes de escrever, responder por escrito:** quem compra (público do ângulo, `OFERTA.md` § Pra quem), qual a DOR/cena dela (§ Dor) e o que a mãe vende. A fala do motion conta a DOR em desenho (como o motion do nicho: «memorizar», «saltar de clase en clase», «demasiadas técnicas → confundida», «un solo método»); só na última cena do motion entra o produto como solução; o material depois PROVA com takes reais.
3. **Mostrar a copy nova + as cenas (tabela cena · desenho · fala FR/PT) à pessoa ANTES de gerar voz e vídeo.**
4. **Remix mantém o ângulo da mãe** mas a narrativa muda de forma (dor → solução), e o corpo em material fica curto (identidade, agenda, extras, fecho), sem repetir a fala inteira da mãe.
5. Cada criativo tem as suas cenas de dor/objeto-símbolo (calendário: `desordem_apps`, `semana_perdida`, `converge`, `calendario_mes`, `calendario_12`, `agenda_conectada`, `agenda_campos` em `scripts/motion-preto.py`). Montagem: `producao_preto.py` da leva (troca o trecho das primeiras linhas do corpo por motion, legenda serifada no motion e karaokê amarela só nos takes).
6. **Expert → motion → material (receita B) só quando a pessoa pedir;** quando ela diz «só pessoa e material» não se insere motion.
