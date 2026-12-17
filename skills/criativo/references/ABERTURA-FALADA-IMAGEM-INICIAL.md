# Imagem inicial de ABERTURA FALADA (expert que começa a falar) — como ler a origem e escrever o prompt (regra de 13/12/2026)

Vale para toda imagem que vira o 1º quadro de um clipe falado (abertura da expert, UGC falando), em espelho de outro idioma/país ou criação nova. **Não vale para imagem estática/animada de feed** (essa segue `PERSONA-EXPERT-VOZ-POR-PRODUTO.md` § «Referência de cena NÃO se anexa…», boca fechada, rosto neutro).

Caso que gerou a regra (oferta UK, 13/12/2026): 5 aberturas saíram com olhar fixo e rosto de boneca, rosto diferente da expert, dedos cobrindo o texto da página. Quatro causas, todas de skill:

## O que estava errado (e o conserto)
1. **Regra de expressão errada para esta peça.** A regra «relaxed neutral expression, mouth CLOSED, at most a very slight natural smile» (`PERSONA-EXPERT-VOZ…` § Referência de cena, item 3) foi escrita para imagem de feed, sem fala. O agente aplicou nas aberturas faladas: saiu olhar fixo, sem vida, e a cena deixou de espelhar a origem (que tem sorriso, bochecha levantada, olho apertado, cabeça inclinada). **Conserto:** na abertura falada a expressão é a da origem, escrita por extenso: `warm closed-lip smile that lifts her cheeks and softly crinkles her eyes, head tilted slightly toward <ombro>, the look of someone about to <dizer o gancho>`. Boca FECHADA no 1º quadro (o clipe começa calado: «0–0.7 s silent smile»), mas com o sorriso vivo da origem. Origem com boca aberta no meio da fala = 1º quadro com o mesmo sorriso fechado.
2. **Rosto de referência cortado.** O arquivo `ref/rosto-…png` do lote terminava nos lábios (sem queixo nem mandíbula): o modelo inventou a metade de baixo e o rosto saiu mais redondo que o da expert. **Conserto:** anexar a **foto base inteira** da expert (`PERSONAGEM/…-personagem-base.png`: rosto, queixo, cabelo, ombros) e escrever «only her face and hair come from that image; clothes and room are the ones described». Nunca anexar recorte de rosto.
3. **Origem não foi lida.** O prompt saiu de um modelo genérico (rosto centralizado, reto, neutro). **Conserto:** antes de escrever, abrir a imagem de origem e preencher a **ficha de leitura** abaixo; o prompt copia a ficha.
4. **Dedos sobre o conteúdo.** O mapa de mãos dizia «segura a borda» sem dizer onde tocam; os dedos caíram sobre dias e rótulos do calendário. **Conserto:** `fingertips and thumbs touch only the outer decorative border of the page; the calendar grid and the side panel stay fully visible`.

## Ficha de leitura da origem (preencher ANTES do prompt; origem = quadro aprovado de outro idioma, não se anexa se tem texto)
| Campo | O que anotar |
|---|---|
| Câmera | selfie com braço (manga na borda, mão do celular fora do quadro) × celular apoiado (nenhum braço vai à lente) |
| Rosto | tamanho (grande/médio), posição no quadro (terço, lado), inclinação da cabeça (ombro), queixo, olhar |
| Expressão | sorriso fechado/aberto, bochecha, olhos; o que ela vai fazer a seguir |
| Roupa e acessórios | peça, cor, colar, pulseiras, anel (sem ornamento de cabeça se a regra da expert proíbe) |
| Cenário | o que está à esquerda, à direita, atrás; mesa/cama/sofá; folha ou objeto entrando no canto |
| Material | tamanho em % da largura e da altura, apoiado onde, inclinação, espiral (regra da encadernação), o que aparece na dupla |
| Mãos | por lado do QUADRO: quantas, de qual lado vêm, onde tocam, o que sustenta o resto |
| Luz | de onde vem, hora |

## Montagem do prompt (ordem fixa)
1. Idioma do texto impresso. 2. Foto (celular apoiado × selfie) e luz. 3. Quem + cenário da ficha. 4. Rosto: «exactly the face of the first attached image: <oval, queixo, sardas, olhos, lábios, cabelo>; only her face and hair come from it». 5. **Expressão da origem** (item 1 acima). 6. Material + espiral por extenso + página 1:1 com título/linhas/painel/faixa. 7. Mapa de mãos mão por mão, com «tocam só a borda decorativa». 8. Bloco `LIGHTING:`.
- Anexos: foto base inteira da expert + páginas/capa do idioma novo. Nunca o quadro da origem.
- Gerar em **2K, tipo `entregavel`** quando a página/capa precisa ficar legível; 1K só sem texto crítico. Teste 1 peça, mostrar lado a lado com a origem, só então o resto.

## Conferir antes de mostrar
Rosto parece a expert (queixo, sardas, olhos) · sorriso vivo, não olhar fixo · cabeça e rosto como na origem · dedos fora do conteúdo e cinco por mão · espiral onde a regra manda · texto da página 1:1 (dias 1–31, painel, faixa) · cenário igual à origem.
