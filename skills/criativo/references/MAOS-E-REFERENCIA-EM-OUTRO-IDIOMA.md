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

**Braço do celular SÓ em selfie (erro UK, 12/12/2026, CT 29):** a frase «o outro braço segura o celular, a mão fica fora do quadro» vale apenas quando a cena de origem é uma selfie (rosto grande, braço estendido). Em cena sentada à mesa, com a câmera apoiada, essa frase faz o modelo desenhar o braço esticado até a borda, e o resultado parece uma mão que falta. Nesse caso o mapa de mãos descreve **as duas mãos, ambas visíveis**, cada uma onde está (ex.: «a direita deitada na borda de cima da página da direita; a esquerda deitada na mesa ao lado da dupla; cinco dedos em cada; nenhum celular no quadro»). Antes de escrever o mapa, conferir na origem se é selfie ou câmera apoiada.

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

## 5. MOLDE APROVADO (04/12/2026): imagem de expert segurando o material aberto, GPT Image 2 em 1K **pela API do KIE**
**ISTO É PARA O KIE (API/CLI `kie-gerar.py`), NÃO PARA O CHAT DO GPT (Playwright).** O chat do ChatGPT é a reserva (`gpt-imagem-playwright`), usa outro modelo, não tem campo de resolução nem custo em créditos; o molde de prompt vale lá também, mas a qualidade e o tamanho são os do chat e o teste de 04/12/2026 não foi feito nele.

**Modelo e comando:** `kie-gerar.py <prompt.txt> "<rosto>,<pagina-esquerda>,<pagina-direita>" <saida.png> 9:16 1K 8 criativo` → GPT Image 2 (`gpt-image-2-image-to-image`), 1K, 6 créditos (US$ 0,03), ~3,5 min. Teste que fixou o padrão (CTV 21 ES, mesmo prompt, 3 referências): GPT Image 2 1K = texto das 2 páginas legível, calendário certo, espiral única no centro, uma só mão; o 2.5 Flare 1K, o 2.6 Flare `high` (~18 cr), o 2.6 Economy, o Seedream 5.5 e o Nano Banana (edit e 2.1) ficaram iguais ou piores (texto deformado, rosto diferente ou páginas misturadas). Comparativo completo e custos: `GERADOR-KIE.md` (rodadas 1 e 2).

**Qual receita usar (decisão):**
| Situação | Receita |
|---|---|
| Mesma pessoa, mesma cena e mesmo idioma já aprovados; muda só um detalhe (capa, texto) | Imagem aprovada anexada como «mantém a 1ª imagem exatamente» e o prompt diz só o que muda (`GERADOR-KIE.md` § Take derivado) |
| **Outra pessoa, outro idioma ou outro país** (espelho AR/FR → ES) | **Este molde:** descrever a cena, a espiral e o mapa de mãos; anexar só rosto + páginas; **nunca** o quadro-mãe com texto em outro idioma |

**Ordem dos blocos do prompt (não trocar a ordem):**
1. **Idioma, afirmativo, na 1ª linha:** `Texto impreso en español neutro (tuteo).` (idioma/variante do mercado).
2. **Foto:** `A real vertical 9:16 amateur iPhone selfie photo, natural light, fine grain` + quem (sentada na cama, roupa), onde está o rosto no quadro, expressão, fundo (planta, janela).
3. **Elenco:** `The woman has the face, the long brown wavy hair and the <acessórios> of the first attached image` (só rosto; roupa e cenário vêm do prompt).
4. **Material + espiral por extenso** (bloco do `ATIVOS.md` § 5 da oferta, § 4 deste arquivo): onde a espiral fica e como são as outras bordas.
5. **Páginas:** `The left page is the second attached image reproduced one to one: <título, nº de semanas, dia 1, painel, rodapé, faixa>. The right page is the third attached image reproduced one to one: <título e seções>. Every number, word, border and illustration is a faithful photographic copy.` (textos exatos entre aspas, na grafia final, sem «não use X»).
6. **Mapa de mãos mão por mão** (§ 1): quantas mãos, qual, onde apoia, braço do celular fora do quadro.
7. **Bloco `LIGHTING:`** de `LUZ-PESSOA-EM-CENA.md` (obrigatório em pessoa).

**Prompt completo que funcionou** (CTV 21 ES; trocar idioma, pessoa, páginas e textos; é a base das próximas):
```
Texto impreso en español neutro (tuteo). A real vertical 9:16 amateur iPhone selfie photo, natural light, fine grain, a woman sitting on a bed with white wrinkled linen sheets, wearing a grey knit hoodie. Her face fills the upper half of the frame, head slightly left of center, looking into the camera with a warm, excited, friendly smile. Behind her, a hanging macrame plant holder with a green trailing plant at the top center-right, and a window with white sheer curtains on the right side.
The woman has the face, the long brown wavy hair and the gold hoop earrings of the first attached image, with a bare forehead and hair falling naturally; her clothes and setting are the grey knit hoodie and the bed described here.
She holds a notebook open at chest height in the lower half of the frame, filling almost the whole width of the picture, with its top edge just below her chin. The notebook is an A4 wire-bound book, portrait pages about 3 to 4 in proportion, opened flat as a spread wider than tall. ONE single metal spiral coil runs vertically down the exact center of the spread, in the gutter between the left page and the right page, its loops passing through holes along the inner edge of each page. The top edge and the bottom edge of both pages are straight, clean paper edges with the whole page artwork reaching them. The outer side edges of both pages are straight and clean. The thickness of a stack of paper pages shows along the bottom of the left page.
The left page is the second attached image reproduced one to one: title «Enero 2027», five week rows, January 1 on a Friday, the side panel «Energías y rituales del mes» to the right of the calendar grid, the black cat in the bottom right corner and the banner «Que mis pasos sean claros y mi camino luminoso.». The right page is the third attached image reproduced one to one: the Agenda Mágica page. Every number, word, border and illustration is a faithful photographic copy of those two images, in neutral Spanish.
Hands: one single hand is visible in the whole photo, the one seen at the top center-right of the notebook, with its fingers resting on the top edge of the right page. The lower part of the notebook rests against her chest and lap, supported by her body, with nothing under it. Her other arm reaches toward the camera holding the phone; only the grey sleeve of that arm shows at the left edge of the frame, and the hand that holds the phone stays outside the frame. Five fingers on the one visible hand.
LIGHTING: soft, diffused, slightly dim indoor light coming from one side, like an overcast window; exposure set for the skin, about half a stop darker than a bright photo. The face is NOT brighter than the room around it. No direct frontal light, no flash, no ring light, no beauty light, no glow, no bloom, no haze. Forehead, nose, cheeks, hair highlights, light clothes, the white sheets and the notebook pages keep full texture and detail; nothing pure white. Gentle contrast, natural muted colors.
```

**Conferir antes de mostrar e antes de animar (por ordem):**
1. Mãos: contar e comparar com o mapa; mão a mais/a menos = regerar.
2. Espiral: ampliar as bordas de cima e de baixo; argola fora do lugar descrito = regerar.
3. Calendário: nº de semanas, dias 1–31 e dia da semana do dia 1 conferidos contra a página real.
4. Texto das duas páginas e da faixa: título, painel lateral, rodapé e «Mi deseo para enero»; erro de palavra = refazer só esta peça com o prompt corrigido (sem acrescentar «nunca X»).
5. Objetos que o modelo acrescenta sozinho (anel nos dedos, corrente na testa, enfeite): o GPT Image 2 1K do CTV 21 ES saiu com 2 anéis dourados mesmo com «bare fingers». Joia que não é do elenco = aceitar se pequena ou regerar; nunca descrever «sem anel» (negação).
6. Rosto: igual ao do elenco do produto + idioma (`ATIVOS.md` § 7).
