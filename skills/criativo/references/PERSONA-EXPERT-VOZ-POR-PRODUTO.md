# Elenco do produto — personagem, expert e voz (regra fixa, 14/11/2026)

## A regra
Cada **produto** tem o seu elenco — e o elenco é **por produto E por idioma**. O mesmo produto em ES e em FR são
dois elencos; dois produtos no mesmo idioma são dois elencos. O elenco tem três papéis:

- **EXPERT** — quem criou o material (a autoridade que pode abrir o criativo).
- **UGC** — a pessoa/cliente que segura o material e fala em 1ª pessoa.
- **NARRAÇÃO** — a voz off fixa que narra as cenas de material (não é o expert nem o UGC).

Regras que não se negociam:
1. **Variação de vencedor** (remix, copo azul, «faz variações do CT X») usa os **MESMOS** personagens, o **MESMO**
   expert e a **MESMA** voz que aquele produto já usava naquele idioma. **Nada de persona nova.**
2. **Nunca puxar pessoa, expert ou voz de outro produto** — mesmo no mesmo idioma (produto A em ES ≠ produto B em
   ES) e mesmo sendo o mesmo produto em outro idioma (produto A em ES ≠ produto A em FR).
3. **Voz: uma voz fixa por produto+idioma.** Toda narração daquele produto naquele idioma usa a mesma voz; não se
   troca por leva, por peça nem por formato.
4. **O registro mora no `ATIVOS.md` da oferta, seção «7. Elenco do produto»** (template em
   `MODELOS/_MODELO-ATIVOS.md`). Este arquivo é a fonte; a skill não guarda nome de oferta nem dado pessoal.

## Antes de gerar qualquer coisa (imagem, vídeo ou voz)
1. Abrir `OFERTAS/<slug>/ATIVOS.md` §7.
2. A ficha/briefing de cada peça diz **qual membro do elenco usa** (expert X, UGC Y, voz Z).
3. Item do elenco com `FALTA — pessoa define` = **não gera**. Perguntar à pessoa; nunca improvisar e nunca importar de
   outra oferta.
4. Gerou membro novo (rosto, take ou voz) → registra na §7 (`EM TESTE`) e só usa de novo depois do `OFICIAL` da pessoa.
5. Antes de **qualquer narração**, conferir a voz fixa da §7 e usar a amostra registrada. Sem registro = FALTA.

## Como preencher a §7 (template sem dado pessoal)
| Papel | Quem (descrição) | Imagem de referência (caminho) | Voz (nome/clone) + amostra (caminho) | Peças que usa | Estado |
|---|---|---|---|---|---|
| EXPERT | (ex.: taróloga, ~45, cabelo ondulado, blusa bordô) | `criativos/_refs/...` | (se fala) nome/clone + amostra | CT… | OFICIAL / EM TESTE / FALTA — pessoa define |
| UGC | (ex.: mulher 28-35, cabelo castanho com luzes) | `criativos/_refs/...` | (se fala) voz do take + amostra | CT… | OFICIAL / EM TESTE / FALTA |
| NARRAÇÃO | — | — | nome/clone + amostra de referência | todas com voz off | OFICIAL / FALTA |

## Composição de leva (orientação da pessoa, 14/11/2026)
- Numa leva de 9 variações, **pelo menos 4 (ideal 5) peças abrem com o expert APARECENDO E FALANDO** (quem criou o
  material), em take de Flow com a **fala do gancho dentro do clipe** (voz do Flow trocada pela voz clonada da personagem, fluxo em `ctv-edicao/references/VOZ-CLONAGEM.md`; o resto do vídeo segue com a mesma voz clonada). **Erro real 14/11/2026:** o plano tratou «abertura de expert» como take MUDO + cartela +
  narração e previu E1/E2 mudos; a pessoa reprovou («pedi 4 ou mais dos 9 com ela aparecendo e falando»). Take mudo de
  expert **não conta** como abertura de expert.
- **Pelo menos 1 estático animado** na leva.
- **Reaproveitar takes** que já existem; take novo (pessoa falando ou segurando o material) só quando for realmente
  necessário. Variar o ambiente quando gerar: outro cômodo da casa, carro etc.
- Cada peça declara no plano qual take existente usa e onde um take novo é imprescindível.

## Erros reais que esta regra evita
- **Persona de outro produto por causa do idioma.** Um plano de variação citou a persona «ruiva» de outra oferta em
  FR só porque as duas eram francesas. A persona daquela oferta não é a persona do produto: elenco é por produto.
- **«Persona nova» em variação.** A variação de vencedor não cria pessoa; ela mantém o elenco e muda gancho, takes,
  ordem, ambiente e formato.
- **Voz emprestada.** Puxar a voz de uma oferta vizinha (mesmo idioma) porque o arquivo `VOZ/LEIA.md` existia na
  pasta dela. Cada oferta registra a sua voz; a de outra oferta nunca vale.

## Take novo de pessoa: IMAGEM PRIMEIRO (regra reforçada 14/11/2026)
Todo take novo com pessoa (expert/UGC) segue `ctv-video` Passos 3→4: (1) **imagem inicial no GPT** (rosto do elenco como
referência de rosto + material oficial conforme `ATIVOS.md` § 1/§ 5, cenário novo) → (2) **mostrar a imagem à pessoa e
esperar aprovação** → (3) só então o Flow, com essa imagem como referência e a fala exata no prompt. **Proibido** mandar
a foto de elenco crua direto ao Flow (erro real 14/11: a prévia do E1 foi montada só com `expert-ugc-ref.png`, sem imagem
de cena aprovada). Antes de gerar, listar para a pessoa cada take: ambiente, o que ela segura, fala e duração.

## Variar POSE, enquadramento e roupa entre os takes da expert (regra de 14/11/2026)

> **Duas situações, duas regras para a ROUPA (regra de 12/12/2026):**
> Resumo e tabela de decisão (do zero × espelhada): `CENA-DO-ZERO-X-ESPELHADA.md`.
> 1. **Cena nova, feita do zero:** a roupa NÃO é fixa; muda a cada peça (regra desta seção).
> 2. **Cena espelhada para outro idioma/mercado** (take do material, criativo adaptado, clone de origem): a roupa é a da **cena original**, usada como referência; só a pessoa/material/idioma trocam. Prompt: «wearing exactly the same clothing as the woman in the approved scene». Nunca fixar uma roupa (ex.: «cream sweater») no prompt do espelho. Ver `TAKES-ENTREGAVEL-NOVO-MERCADO.md`.
A pessoa é a mesma (elenco); **o resto muda a cada take da leva**. Erro real 14/11: CT23 e CT24 saíram com a mesma pose
(de frente, centralizada, caderno fechado na frente do peito, sorriso parado), só com sala e roupa trocadas; a pessoa
pediu variedade «como no calendário de ontem».
- **Cada take da leva tem pose e enquadramento diferentes**: ângulo do corpo (de frente × 3/4 × inclinada), posição do rosto
  no quadro (centro × terço superior esquerdo/direito), câmera (selfie com braço esticado, de cima, apoiada na mesa),
  posição do material (na frente do peito × erguido de lado × deitado na bancada com a mão em cima × encostado em algo) e
  ação (fala animada, aponta com a mão livre, inclina a cabeça). Dois takes da mesma leva nunca repetem a combinação.
- Muda também a **roupa** (leve: outra peça, outra cor) e o ambiente (outro cômodo, carro, varanda, cozinha).
- No prompt da imagem: «NOT centered, NOT facing straight», diz onde fica o rosto no quadro, onde fica o material e
  qual mão segura; a mão livre fica fora do quadro ou apoiada (menos erro de dedos).
- Antes de gerar a leva, a ficha lista por take: ambiente · roupa · pose/câmera · posição do material · fala · duração.
- O que já foi gerado e aprovado fica como está; só o que falta recebe a variação.

## Cena SEMPRE diferente entre peças — remix e criativo novo (regra de 16/11/2026)
Vale para remix/variação de vencedor E para criativo novo de oferta nova, em toda peça com pessoa segurando o material.
- **A pessoa/elenco e a voz ficam; cena, local, ângulo de câmera e roupa mudam a CADA peça** (cozinha, carro, varanda, escritório, sofá, jardim, ao lado de algo…). Duas peças da mesma leva (e da leva anterior) nunca repetem local+ângulo+roupa. Antes de gerar, listar por peça: local · ângulo · roupa · onde fica o material · fala.
- Complementa «Variar POSE…» acima: aquela regra é entre takes; esta é entre peças/criativos inteiros.

## Ângulo SELFIE segurando o material — o que mais converte (regra de 16/11/2026)
Preferir, em ordem do que mais funciona:
1. **Selfie com o material na mesa/bancada e ela segurando-o como se gravasse a si mesma** (câmera na mão estendida, rosto próximo, material em primeiro plano).
2. **Dentro do carro**, segurando o material como selfie de gravação.
3. Selfie segurando o material à frente.
Menos eficaz: segurar com as duas mãos de frente, perto do rosto, enquadramento «de estúdio». Usar só como variação, não como padrão. Entra no prompt da imagem inicial (GPT) como «selfie angle, phone-held, arm extended / phone on table».

## Voz da expert gerada no Flow — ouvir antes de adotar (regra de 16/11/2026)
Ao construir a expert (e em todo take novo dela falando no Flow): **ouvir a voz que o Flow gerou.** Voz boa → ela vira a voz da expert: clonar no KikiVoice (`ctv-edicao/references/VOZ-CLONAGEM.md`) e narrar TODOS os criativos daquele produto+idioma com ela; registrar na § 7 do `ATIVOS.md`. Voz ruim/robótica → regerar o take, não adotar.
**Dois gêneros no mesmo produto** (ex.: um homem e uma mulher): cada um tem a sua voz clonada; trechos narrados/falados pela mulher usam a voz dela do começo ao fim, os do homem a dele. Nunca misturar nem trocar a voz no meio da fala de uma personagem. Na KikiVoice: uma amostra «Em Uso» por gênero (botão `Usar` troca), gerar os textos de cada um separados.

## Banco de cenas e naturalidade (regra de 16/11/2026)
Banco de cenas descritas com prints: `_banco-cenas/BANCO-CENAS.md` (referência para diversificar, não obrigatório; criar ângulos e cenas novas é livre). **Tudo precisa parecer o mais natural possível** (fala de verdade, sem pose de anúncio). Variação de acessório que funciona: **microfone de lapela redondo perto da boca** enquanto segura o material, em algumas peças.
A cena também se adapta ao **mercado/país de venda** e ao **produto/nicho** (ambiente, clima, luz e cores coerentes com o país e com o que se vende): ver `_banco-cenas/BANCO-CENAS.md` § Adaptar ao mercado.

## Ficha de cena por peça com pessoa — campos obrigatórios (regra de 16/11/2026)
Toda peça/take com pessoa declara, na ficha da leva e no prompt da imagem, estes campos (a pessoa aprovou este formato; usar o plano do nicho AR v5 como exemplo real). Banco de referência: `_banco-cenas/BANCO-CENAS.md` (pode criar cena nova).
| Campo | O que descrever |
|---|---|
| Local | onde está, coerente com mercado/país e produto |
| Roupa | peça e cor (muda a cada peça; dialoga com a capa) |
| Pose / corpo | ângulo do corpo (frente × 3/4 × inclinada), ação (fala animada, aponta, inclina a cabeça) |
| Enquadramento / câmera | selfie de braço esticado, de cima, de baixo, apoiada na mesa; onde fica o rosto no quadro (terço) |
| Material | como segura, posição no quadro, qual mão, sobre a mesa ou erguido; acessório opcional (microfone de lapela) |
| Luz / hora | janela, pôr do sol, abajur, flash |
| Fala · duração | fala exata e segundos |
Dois takes da mesma leva nunca repetem a combinação Local+Roupa+Pose+Câmera. O resultado deve parecer o mais natural possível.

**Vale para imagem também (regra de 16/11/2026):** a ficha de cena e a variação de pose/câmera/roupa/local valem em TODA peça com pessoa, inclusive imagem estática e imagem animada (não só vídeo), e junto com o copo azul. Imagem animada: variar na peça completa; a base da animação herda a variação.

## ⛔ Referência de cena NÃO se anexa com rosto de outra pessoa; expressão em repouso (erro real 16/11/2026)
Erro: a leva de imagens FR saiu com o rosto estranho e a boca aberta nas 3 peças com pessoa. Causa: anexei como «referência de cena» prints de OUTRAS pessoas falando (carro, cozinha, sofá, boca aberta) junto com a persona; o GPT copiou a expressão e contaminou o rosto («pegou a referência ao pé da letra»).
Regras (valem para toda imagem/take com pessoa, em qualquer oferta):
1. **Imagens que a pessoa manda para «entender pose/cena» e o banco `_banco-cenas` são só para ENTENDER e diversificar, NUNCA referência de geração.** A pessoa é a persona do elenco; da cena aproveita-se só a lógica, escrita por texto (local, ângulo, pose da cabeça, roupa, luz). Nada dessas imagens é anexado ao GPT/Flow.
2. **Anexos de pessoa = só a persona do elenco (rosto) + a peça-mãe.** Nenhum rosto de terceiro.
3. **Expressão no prompt, sempre:** `FACE: exactly the face of image 2 ... natural skin, no retouching. EXPRESSION: relaxed neutral expression, mouth CLOSED with at most a very slight natural smile, NO open mouth, NO talking, NO exaggerated expression.` Imagem estática/animada de feed não tem fala: boca fechada. Boca aberta só em take de vídeo que fala (Flow), nunca em imagem. **Esta regra é só para imagem de FEED.** Imagem inicial de abertura falada (1º quadro do clipe da expert) NÃO usa «neutral»: copia o sorriso e a cabeça da origem, ver `ABERTURA-FALADA-IMAGEM-INICIAL.md` (erro UK, 13/12/2026: «neutral» nas 5 aberturas deixou o olhar fixo).
4. **Antes de mostrar à pessoa: conferir rosto (parece a persona?) e boca (fechada?)** em crop de rosto. Rosto estranho ou boca aberta = regerar, não entregar.

## Referência de rosto copia a POSE da cabeça — descrever a pose da cabeça em toda peça (erro real 16/11/2026)
Erro: nas 3 imagens com pessoa a cabeça saiu virada/inclinada para o mesmo lado, com o mesmo ângulo. Causa: a foto da persona anexada (cabeça inclinada, olhar de lado) é copiada pelo GPT junto com a identidade; o prompt só dizia «selfie, rosto no terço X», igual nas três, e não dizia nada da cabeça.
Regras:
1. **A referência de persona vale SÓ para identidade.** Todo prompt com pessoa leva: `IDENTITY ONLY from image N: take only the face identity, do NOT copy its head angle, head tilt, gaze direction or pose.`
2. **A ficha de cena traz POSE DA CABEÇA explícita** (ângulo, inclinação, olhar), no referencial da imagem: frontal e nivelada · virada ~35° para a direita/esquerda do quadro · inclinada (roll) para um lado com queixo baixo · olhando de baixo para cima · de perfil 3/4. Duas peças da mesma leva nunca repetem a cabeça.
3. Idealmente a persona tem uma ref **frontal neutra** além da atual (identidade sem pose).
4. Antes de mostrar à pessoa: lado a lado das peças da leva, conferir que cabeça/ângulo/olhar variam.


## Foto da pessoa = a expert (06/12/2026)
Quando a pessoa manda uma foto dizendo «expert para <oferta>», ela já escolheu: copiar para `criativos/PERSONAGEM/<oferta>-personagem-base.png`, registrar OFICIAL em `ATIVOS.md` § 7 e seguir. Gerar variações só se ela pedir. Falta a voz PT/idioma e o UGC: marcar `FALTA — pessoa define`.
