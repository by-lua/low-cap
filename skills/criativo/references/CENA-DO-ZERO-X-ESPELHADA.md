# Cena do zero × cena espelhada (Lua, 12/12/2026) — ler ANTES de gerar qualquer imagem/take com pessoa

Dois jeitos de fazer uma cena. Misturar os dois foi o erro (UK, 12/12/2026: roupa fixa «cream sweater» num take espelhado). **Primeiro decida em qual dos dois você está; as regras abaixo mudam conforme o caso.**

## Como saber qual é
| Pergunta | Resposta | Caso |
|---|---|---|
| Existe uma cena/imagem APROVADA de origem (outro idioma, outro mercado, outra oferta, concorrente modelado) que devo reproduzir? | sim | **ESPELHADA** |
| «Faz os takes do material/entregável» num idioma/mercado novo, «adapta esse criativo», «clona a cena da FR/PT/AR» | sim | **ESPELHADA** |
| Estou criando a leva/criativo novo, sem imagem de origem a copiar (ficha de cena, ângulo novo, take novo) | sim | **DO ZERO** |
Na dúvida: se você tem uma imagem aprovada para anexar como «a cena», é espelhada.

## ESPELHADA (origem → idioma/mercado novo)
A cena de origem é a **referência fiel**. Só troca o que o idioma/mercado obriga.
- **Fica IGUAL à origem:** local, props, luz, ângulo de câmera, enquadramento, pose, posição das mãos, **roupa**, penteado, acessórios, sorriso/olhar, cor e textura do material. Prompt: «recreate the approved scene identical in every visual respect… wearing **exactly the same clothing** as the woman in the approved scene».
- **Troca:** a pessoa (expert do mercado novo; rosto/cabelo/olhos dela; sem ornamento na cabeça se a regra do mercado diz), o material (capa/páginas no idioma e produto novos) e qualquer texto visível.
- **Proibido:** escolher roupa, cenário ou pose «bonita» por conta própria; fixar uma peça no prompt (ex.: «cream sweater»); «melhorar» a cena. Cada take espelhado tem a roupa do seu take de origem (FR take 4 = suéter vinho, take 11 = cardigã creme, take 12 = linho claro…): roupas **diferentes entre takes** é o esperado.
- Ordem das referências no prompt: material do mercado novo primeiro, cena de origem depois, a pessoa por último (senão o modelo copia o texto da origem).
- Onde está o passo a passo: `TAKES-ENTREGAVEL-NOVO-MERCADO.md`.
- **Abertura falada da expert (1º quadro do clipe falado):** ficha de leitura da origem + expressão/cabeça da origem + foto base INTEIRA da expert: `ABERTURA-FALADA-IMAGEM-INICIAL.md`. A regra «expressão neutra, boca fechada» não vale aqui.

## DO ZERO (cena nova, sem origem)
Aqui a variedade é regra (`PERSONA-EXPERT-VOZ-POR-PRODUTO.md` § «Variar POSE, enquadramento e roupa»).
- A pessoa/elenco e a voz ficam; **cena, local, ângulo, pose e roupa mudam a CADA peça**. Dois takes da mesma leva nunca repetem Local+Roupa+Pose+Câmera.
- A ficha de cena lista por take: ambiente · roupa · pose/câmera · posição do material · fala · duração, e a pessoa aprova antes.
- Roupa: outra peça/outra cor a cada peça, dialogando com a capa. Nunca «a roupa de sempre».

## O que vale nos DOIS
- Câmera 100% parada em cena com material à vista (texto ilegível se mexer).
- Clipe: `scripts/kie-omni-take.py` (upload por hash; confere 1º frame × imagem de origem). Imagens mostradas à pessoa antes do vídeo.
- Categoria sensível Meta só afeta a PÁGINA de vendas; criativo não neutraliza nada.
- Texto do material conferido letra por letra no idioma novo (nada de francês/português sobrando).

## Erros já cometidos (não repetir)
1. Roupa fixa no prompt de take espelhado (UK take 4, creme em vez do vinho da FR).
2. Cena espelhada «reinventada» (fundo branco do retrato da expert no lugar da sala da origem; take 12 UK).
3. Dois clipes com o mesmo nome de upload: um saiu da imagem do outro.
