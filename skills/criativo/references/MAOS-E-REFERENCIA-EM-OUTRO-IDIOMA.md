# Mãos em selfie, espiral e referência com texto em outro idioma (regra de 04/12/2026)

Caso real: CTV 21 ES (espelho do CTV 21 FR), 3 imagens iniciais até acertar (22 créditos). Erros: (a) o prompt mandou **duas mãos** (uma no topo do caderno, outra por baixo) numa selfie em que a mãe tem **uma só mão visível**, e o modelo inventou a mão de baixo; (b) a imagem de composição anexada tinha as páginas em francês legíveis, e o modelo misturou o layout e os números dela com as páginas ES (calendário com 6 semanas, dias «33», «39»); (c) 1K deixou o texto das páginas ilegível.

## 1. Mapa de mãos escrito ANTES do prompt (toda peça com pessoa + objeto)
Abrir a imagem de composição e anotar, por escrito, na ficha da peça:
1. Quantas mãos aparecem no quadro e de qual lado (esquerda/direita da pessoa).
2. O que cada mão faz (dedos na borda de cima, palma por baixo, polegar na frente…).
3. O que sustenta o resto do objeto (mão, peito, colo, mesa).
4. **Selfie:** o braço que segura o celular fica fora do quadro. Só aparece a manga/antebraço na borda, **sem a mão**. Não conta como mão visível.

No prompt, escrever esse mapa como **afirmação, mão por mão**, no mesmo bloco da pose. Molde:
`Hands exactly as in the reference: one single hand is visible in the whole photo, her right hand, fingers resting on the top edge of the notebook. The lower part of the notebook rests against her chest and lap, with nothing under it. Her left arm reaches toward the camera holding the phone; only the grey sleeve shows at the left edge, the hand that holds the phone stays outside the frame. Five fingers on the visible hand.`
- **Nunca descrever uma mão que a referência não tem** («a outra apoia por baixo»): o modelo desenha o que se pede, e o que não se diz ele inventa.
- **Nunca deixar a mão «livre»:** prompt com pessoa segurando objeto diz mão por mão. Silêncio = mão inventada.
- Conferir no resultado: contar as mãos e os dedos e comparar com o mapa (extensão de `criativo` § 3 «Conferência das mãos»). Diferiu = regerar antes de animar.

## 2. Referência de composição com texto em OUTRO idioma: ENTENDER e DESCREVER
Quando o quadro-mãe tem texto legível em outro idioma (página FR, capa FR), **não anexar o quadro como imagem de composição**. Anexar faz o layout e o texto vazarem para as páginas novas.
1. Abrir o quadro e escrever a cena por extenso: enquadramento e ângulo, pose, cenário, roupa, luz, tamanho/posição do objeto, **mapa de mãos** (§ 1).
2. Anexar só: o rosto/personagem do elenco do idioma de destino, e as **páginas reais do idioma de destino**, cada uma com seu papel no prompt («a página da esquerda é a 3ª imagem, copiada 1:1»).
3. Se a composição for difícil de descrever, usar um recorte do quadro **sem texto legível** (páginas cobertas ou desfocadas).
Isto é exceção à regra de 05/11/2026 («anexa o print de pose»): essa regra vale quando a referência não tem texto de outro idioma. **Teste 1 (04/12/2026, CTV 21 ES, 1K, 6 créditos, sem anexar o quadro FR; só rosto + 2 páginas ES + cena e mapa de mãos escritos):** mãos certas (uma só, nenhuma inventada) e calendário sem vazamento (5 semanas, dias 1–31). Defeitos: em 1K o texto pequeno das páginas saiu deformado (títulos «Correspondencias», «Plantas», «Colores», rodapé do calendário, parágrafos do ritual) e o modelo desenhou **espiral dupla** (argolas no topo e no meio) que cobre parte do painel «Energías y rituales del mes». Conclusão: descrever resolve mãos e vazamento; texto legível pede 2K; dizer no prompt «uma única encadernação de espiral, vertical, no meio da dupla; o topo das folhas sem argolas». 
**Teste 2 (04/12/2026, CTV 21 ES, 2K, 10 créditos, sem anexar o quadro FR, com a espiral descrita por extenso e o mapa de mãos):** espiral única no centro, bordas de cima e de baixo lisas, uma só mão, páginas legíveis com dias 1–31 certos. Único detalhe novo: um anel dourado no dedo da mão visível (o modelo inventou). **Este é o método padrão: descrever a cena e a encadernação, anexar só rosto + páginas.**
**Teste 3 (mesmo prompt, 1K, 6 créditos):** espiral única no meio e bordas lisas (a espiral descrita resolveu o erro do teste 1), uma só mão, calendário certo. Em 1K ainda saem: texto pequeno deformado («Mi desco para enero», parágrafos do ritual, rodapé do calendário), a espiral cobrindo um pouco do painel e um enfeite de testa dourado que o prompt não pediu. Para peça em que o texto das páginas aparece legível: 2K.

## 3. Resolução
Imagem que mostra página/texto legível (caderno aberto, capa com título): **2K**. No `kie-gerar.py` isso é o tipo `entregavel` (GPT Image 2, 10 créditos); o tipo `criativo` só aceita 1K (6 créditos), que deixa o texto pequeno ilegível. 1K só vale para peça sem texto crítico em tamanho pequeno.

## 4. ONDE FICA A ESPIRAL: sempre escrito, nunca deixado ao modelo (regra de 04/12/2026)
Regra: **a espiral é sempre no meio quando o caderno está aberto em dupla; quando está aberto em uma página só, fica na direita.** Sem isto escrito, «spiral-bound notebook» faz o modelo pôr argolas no topo (padrão dele) e até as duas encadernações juntas (1K de 04/12/2026: argolas no topo E no meio).
Todo prompt de cena com o material aberto leva o bloco de encadernação por extenso, copiado do `ATIVOS.md` da oferta § 5:
- **Dupla aberta:** `ONE single metal spiral coil runs vertically down the exact center of the spread, in the gutter between the left page and the right page, its loops passing through holes along the inner edge of each page. The top edge and the bottom edge of both pages are straight, clean paper edges with the whole page artwork reaching them.`
- **Uma página aberta:** `ONE single metal spiral coil runs vertically along the right edge of the page, its loops passing through holes along that edge. The top edge, the bottom edge and the left edge of the page are straight, clean paper edges with the whole page artwork reaching them.` (direita como a câmera vê a imagem.)
- Dizer onde a espiral está e como são as outras bordas, sempre como afirmação. Nunca «sem argolas no topo».
- Conferir no resultado (ampliar as bordas de cima e de baixo): argola fora do lugar descrito = regerar antes de animar.
