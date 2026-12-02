# Sem crédito pra 720p no Flow: 360p + upscale natural local (regra de 29/11/2026: «perfeito»)

**Só vale para clipe gerado em 360p por falta de crédito.** Gerou em 720p = baixa o 720p original e **não passa por upscale nenhum** (`flow-mcp` § QUALIDADE).

Fonte única deste fluxo. Quando **não há crédito para gerar em 720p**, a peça é feita assim, nesta ordem.

## 1. Imagem inicial no GPT em ALTA QUALIDADE (primeiro passo, escrito no prompt)
O clipe em 360p herda o que a imagem inicial tem de nítido. O prompt do GPT **diz isso por extenso**; colar este
bloco além das regras normais da cena (`LIGHTING:` de `criativo/references/LUZ-PESSOA-EM-CENA.md`, material, persona):

```
IMAGE QUALITY: generate in the HIGHEST possible quality and resolution. Tack-sharp focus on the eyes, face, hair,
hands and on the printed cover/pages of the material; fine natural skin texture with visible pores; crisp, clean
printed lettering. Natural photographic look: no soft focus, no skin smoothing, no oversharpening, no halos, no HDR
effect, no blown highlights, no crushed blacks, no noise or compression artifacts.
```

Salvar o arquivo ORIGINAL baixado do GPT (não print, não recompressão) como `nossa/flow-manual/imagem-inicial.jpg`.
Conferir em 1:1 (rosto, capa, mãos) antes de animar; mole ou com texto embaralhado no título = regerar.

## 2. Gerar no Flow em 360p e baixar o 360p mesmo
Baixar o **tamanho original (360×640)**. **Não** usar o «720p Upscaled/Aprimorada» do Flow: medido no CT23 (PT),
ele esmaga o preto (média do mínimo 1,0 × 11,6 no original), estoura o branco (252,6 × 237), cria halo e redesenha
detalhes (sol e letras miúdas da capa). Salvar como `nossa/flow-manual/abertura-flow-360.mp4`.
Conferências de sempre (quadro × imagem inicial, fala, sem texto queimado) continuam valendo.

## 3. Upscale natural no PC (0 crédito)
```
bash ~/.claude/skills/ctv-edicao/scripts/upscale-natural.sh "<pasta>/abertura-flow-360.mp4" "<pasta>/abertura-flow-1080-natural.mp4" 50
```
Real-ESRGAN (`~/Applications/realesrgan/`, GPU) em **dose 50** misturado com Lanczos + nitidez leve + grão fino.
Sai 1080×1920, 24 fps, áudio copiado. ~6 min por clipe de 8 s. Não sobrescreve arquivo. 70+ alisa a pele.

## 4. Montar com o arquivo `-1080-natural`
A montagem usa o `abertura-flow-1080-natural.mp4`; o 360p fica guardado. Peça que já tinha final feito com o 360p
cru: a remontagem é **versão nova** (`v2`) e a `v1` vai para `nossa/`. No Oferta Exemplo o `montar_pt.py` faz o
passo 3 sozinho; lote: `criativos/PT/_ferramentas/recompilar-natural.sh [CT ...]`.
Clipe falado que passa pela troca para a voz clonada: o upscale não muda o áudio; a regra de voz continua igual.

## Limite
Upscale não recupera o que o 360p já perdeu: letra miúda embaralhada continua embaralhada.
