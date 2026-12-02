# Render sem perder qualidade (medido em 13/11/2026)

Sintoma: «todos os criativos estão com clipes de baixa qualidade». Causas encontradas, em ordem de peso:
1. **Clipe do Flow em 720p ampliado** para 1080×1920 → (13/11) (13/11, **revogado em 29/11/2026**: gerar 720p e baixar o 720p original, sem upscale; ver `flow-mcp` § QUALIDADE). O render segue como abaixo (final 1×, 1080×1920).
2. **Prévia em 0,4×** (432×768): parece ruim por si só → prévia em 0,667× (720×1280) e final em 1×.
3. **Padrões do Remotion 4.0.481:** quadros intermediários em **JPEG qualidade 80**; saída `yuvj420p` (full range) com matriz `bt470bg` (bt601) e sem marcação de primárias, enquanto os clipes do Flow são `yuv420p` bt709; **CRF 18**.

Teste (mesmo trecho, mesma fonte 1080p, PSNR contra o clipe original, recorte do rosto): padrão **37,3 dB** × ajustes **40,0 dB** (+2,7 dB), arquivo ~14% maior.

Comando padrão (já no `scripts/render-remotion.sh`):
```
npx remotion render src/index.ts Criativo out.mp4 --props=props.json --scale=1 --concurrency=3 \
  --image-format=png --pixel-format=yuv420p --color-space=bt709 --crf=14 --x264-preset=slow
```
Áudio: `alimiter=limit=0.708` (−3 dBFS) com `-c:v copy` (o vídeo não é recodificado de novo).

Conferência no arquivo final: `ffprobe -show_entries stream=width,height,pix_fmt,color_space,color_range` → 1080×1920, `yuv420p`, `bt709`, `tv`.
