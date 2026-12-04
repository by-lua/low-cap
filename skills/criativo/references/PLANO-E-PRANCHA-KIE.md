# PLANO, PRANCHA DE IMAGENS E STORYBOARD ANTES DE GERAR NO KIE (regra de 04/12/2026)
Vale para **toda** geração no KIE (imagem OU vídeo), de entregável ou de criativo, lote grande ou 1 peça. Quem delega cola esta regra no prompt do ajudante. Sem os 3 passos abaixo, não gera.

## 1. PLANO primeiro (mensagem à pessoa, espera o sinal)
Antes de qualquer chamada ao KIE, escrever o plano com:
- **O que vai gerar**: lista peça a peça (nome, imagem ou vídeo, modelo, resolução, proporção, de qual referência parte).
- **O que NÃO vai gerar**: o que já existe e será reaproveitado (com o arquivo).
- **Quanto gasta**: nº de peças × créditos = créditos e US$; **saldo antes e depois** (`kie-cli.mjs balance`).
- **Tempo estimado** (imagem ≈ 4 min por peça, 4 em paralelo; vídeo medido no 1º clipe) e quantas rodam juntas.
- Refazer 1 peça com erro: aviso de 1 linha (peça, créditos, tempo) antes de gerar.
Só depois do sinal da pessoa chama o KIE. Depois do lote, registra o gasto real (e o saldo) no `STATUS.md`.

## 2. IMAGENS PRIMEIRO, TODAS JUNTAS, ANTES DE QUALQUER VÍDEO
- Gerar **todas as imagens** do lote (páginas, capas, quadros iniciais dos vídeos) **antes** de gerar vídeo.
- **Apresentar todas juntas** numa folha de contato (lado a lado, numeradas, rótulo = nome da peça), **abrir na tela da pessoa** (`xdg-open` ou navegador do Overclock) **e dizer o caminho do arquivo**: o que a pessoa não vê na tela dela não foi mostrado. Antes disso, eu mesma olho cada imagem em tamanho real (texto, acento, voseo, mão, cena, capa errada) e digo o que achei.
- Só gera vídeo **depois do «aprovado»** da pessoa sobre a folha. Imagem com erro: refaz só ela e mostra de novo.

## 3. CRIATIVO EM VÍDEO = STORYBOARD POR CRIATIVO (sempre)
Uma prancha por criativo, **cada cena numa coluna, na ordem de montagem**, com a **imagem da cena em cima** e **embaixo o que vai acontecer** (o script monta: `scripts/storyboard-kie.py <spec.json> <saida.jpg>`):
| Tipo da cena | Imagem em cima | Faixa embaixo |
|---|---|---|
| `novo` (take a gerar) | imagem inicial da cena (já gerada e aprovada) | **VAI GERAR** + movimento em 1 linha + créditos |
| `existente` (take já feito) | **foto/quadro do take existente** | **JÁ EXISTE, NÃO REGENERA** + arquivo e criativo onde já foi usado |
| `motion` (motion/ilustração) | **a cena do motion certinha** (o quadro como vai aparecer) | **MOTION (código/edição), 0 crédito** |
| `tela` (gravação do painel/app) | quadro da gravação | **GRAVAÇÃO DE TELA, 0 crédito** |
- Fala/legenda da cena na faixa. Rodapé: cenas novas × créditos = US$, existentes, motion.
- A prancha é aprovada **antes** de gerar qualquer vídeo; cena que muda depois volta à prancha.
- Take existente nunca é regerado só porque a prancha o mostra: a faixa verde existe justamente para a pessoa ver que é o mesmo arquivo.

## 4. DURAÇÃO DO CLIPE = TEMPO NA TELA (regra de 04/12/2026; KIE cobra por segundo)
- **Não existe teto de 8 s no KIE** (é do Flow): `duration` vai de 1 a 15 s e o custo é segundos × taxa (Grok Imagine Video 1.5: 720p = 4,5 cr/s; conferir `kie-cli.mjs price`). Cena que precisa ficar mais tempo na tela **fica mais tempo no MESMO clipe**; não se geram 2 takes para segurar a cena, a menos que algo mude (outra ação, outro ângulo, outra página).
- **Cena curta = clipe curto.** Não gerar 8 s para uma cena que fica 3 s na tela: gasto à toa. Duração = tempo que a cena fica na montagem + ~0,5 a 1 s de respiro de corte.
- **Como achar o tempo certo:** (1) criativo novo: pelo roteiro (fala/legenda da cena); (2) take reaproveitável de outra oferta: medir quantos segundos cada uso real dele ficou na tela nas montagens existentes (`spec.json`: cenas × linhas × duração do `corpo.mp4`) e cobrir o **maior uso observado** (ou, se for um caso isolado, o uso alto típico), arredondando para cima.
- No storyboard e no plano, cada cena mostra **segundos × taxa = créditos** (campo `dur` na spec do `storyboard-kie.py`); o total é a soma, não «N clipes × 8 s».
- **Loop de página (hero, mid-pitch) NÃO é geração própria (regra de 04/12/2026):** é montagem (ffmpeg, 0 crédito) com cortes de takes do entregável que já foram gerados. Nunca gerar um vídeo só para o loop; o plano lista os takes e depois a montagem do loop (quais takes, quantos s de cada). Receita e dimensões: `MAPA.md` da oferta-mãe (hero 9:16 8 s; mid-pitch 4:5 6 s; muted, sem trilha).
- **Take do ENTREGÁVEL (material em cena: capa, página, agenda): 4 a 6 s é mais que suficiente (regra de 04/12/2026).** Padrão 5 s; 6 s só quando o movimento é mais longo (ex.: mão percorrendo a agenda); nunca 8 s por hábito. Medir o uso real do AR serve para saber se a cena pede mais, mas o padrão do entregável é 4 a 6 s.
- **Taxa real medida (04/12/2026): o Grok Imagine Video 1.5 a 720p cobrou ~5,5 créditos/s (8 clipes, 41 s = 226,5 créditos, US$ 1,13), não os 4,5 da tabela de preço.** Nos planos usar **5,5 cr/s** (e dizer à pessoa que a tabela do `price` está abaixo do cobrado); reconferir no 1º clipe de cada lote pelo `balance`.
