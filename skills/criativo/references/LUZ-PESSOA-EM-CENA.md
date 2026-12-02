# Luz em cena com pessoa — nada estourado (regra de 29/11/2026)

Reclamação que gerou a regra: «a imagem dela tá muito estourada em luz» (abertura falada). Vale para toda oferta,
em toda **imagem inicial** (GPT) e todo **clipe** (Flow) com pessoa. Causa observada: o prompt pedia só «warm
evening light»; a imagem já saiu clara no rosto e o Flow aumentou um pouco as altas luzes na animação
(pixels no branco puro: 0,6% na imagem, ~2% no clipe).

## Colar no prompt da IMAGEM inicial (no lugar de «warm light», «bright», «golden light»)
`LIGHTING: soft, diffused, slightly dim indoor light coming from one side, like an overcast window; exposure set for
the skin, about half a stop darker than a bright photo. The face is NOT brighter than the room around it. No direct
frontal light, no flash, no ring light, no beauty light, no glow, no bloom, no haze. Forehead, nose, cheeks, hair
highlights, light clothes and the cover of the material keep full texture and detail; nothing pure white. Gentle
contrast, natural muted colors, real phone photo.`

## Colar no prompt do CLIPE do Flow (mesma linha, sem quebra)
`LIGHTING: keep exactly the exposure and colors of the start image from the first to the last frame; no brightening,
no exposure or white balance change, no added light, no glow, no bloom; skin, light clothes and the cover keep their
texture, no blown-out highlights.`

## Conferir antes de mostrar e antes de gastar crédito
1. Imagem inicial em tamanho grande, olhando o **rosto**: testa, nariz e maçãs com poro e sombra; sem mancha branca,
   sem rosto mais claro que a parede. Estourado = regerar a imagem (não animar).
2. Clipe: quadro do meio lado a lado com a imagem inicial. Mais claro que ela = regerar ou avisar a pessoa.
3. Correção de cor na edição não é o conserto padrão (`criativo` § 3, sem filtro sobre os clipes): só em clipe já
   gerado, avisando a pessoa e mostrando que foi aplicada.
