# Motion explicativo com voz (Remotion) — receita da casa (Lua, 08/12/2026)

Para vídeo curto de ensino/explicação (Reel, Stories, parte de criativo) feito 100% em código: fundo preto, linha fina, um desenho por ideia, voz masculina ou feminina e legenda. Nasceu do motion "madrugada" do projeto TRACKEADOR-SOCIAL, aprovado pela Lua ("gostei de como você fez esse motion").
Estilo visual e regras gerais do motion preto: `FORMATOS-ABERTURA-REMIX-E-MOTION.md` § «Motion padrão da casa». Esta receita cobre o pipeline completo (roteiro → quadros → voz → render) e as correções que a Lua pediu.

## Template pronto
> **09/12/2026:** o pipeline por especificação com cenas ricas está em `MOTION-KIT-REMOTION.md` (`scripts/motion-kit/`); este arquivo descreve o template antigo de um vídeo só.

`scripts/motion/` (Remotion 4, 1080×1920, 30 fps). Copiar a pasta inteira para dentro do projeto (nunca trabalhar em `/tmp`), ligar `node_modules` (`npm install`, ou symlink para um projeto Remotion que já tenha) e trocar os textos.
| Arquivo | Para quê |
|---|---|
| `src/timeline.ts` | fonte única da narração: uma constante `L1…Ln` por cena (o `gerar-voz.py` lê daqui) e a duração de cada cena |
| `src/scenes.exemplo.tsx` | 9 cenas de exemplo (gancho com número, curva, lista de passos, card de interface, degrau, diagrama, fecho, CTA). Copiar para `scenes.tsx` e reescrever; **cada vídeo tem desenhos próprios** |
| `src/components/CaptionPhrases.tsx` | legenda em frases (ver regra 2) |
| `src/components/Motion.tsx` · `chart.tsx` | entradas, headline, rótulos, hachura, curva |
| `scripts/gerar-voz.py` | narração por cena no ElevenLabs, com o tempo de cada palavra |
| `scripts/render-versoes.sh` | renderiza uma prévia por voz, uma por vez, com pouca RAM |

## Ordem de trabalho (não pular)
1. **Roteiro** por cenas, cada uma com o que a voz diz (`timeline.ts`) e o desenho que a ilustra. Estrutura que funciona: gancho com número concreto → causa → nome do método → passos numerados → contra-objeção → frase-espelho → CTA.
2. **Quadro-chave de cada cena** (`remotion still … --frame=N --scale=0.5`), montar a **grade** (`montage … -tile 5x2`) e abrir (`xdg-open`). **A Lua aprova a grade antes de voz e de render final** (regra da grade de `SKILL.md`).
3. **Voz:** dizer o custo antes (ElevenLabs cobra por caractere; um motion de ~55 s tem ~650 caracteres por voz). Se a Lua pediu várias vozes, gerar todas e renderizar uma prévia por voz.
4. **Render da prévia** a 540×960 (`--scale=0.5`); final a 1080×1920 pelo `ctv-edicao/scripts/render-remotion.sh` (PNG, yuv420p, bt709, CRF 14).
5. **Conferir** o vídeo (transcrição × roteiro, volume, legenda legível) e só então dizer «pronto».

## Regras que a Lua pediu neste motion
1. **A headline de cada cena diz o que a voz diz naquele momento.** Título que não conversa com a fala foi reprovado («O comprador dorme. A verba, não.» sobre a fala «Não é o criativo. É o relógio.»). Escreva a narração primeiro, depois o título tirado dela. Passo numerado vira título numerado («2 · Devolve o orçamento normal»).
2. **Legenda em FRASES, não palavra por palavra.** A frase curta (até 5 palavras ou ~30 letras, quebrando na pontuação) fica inteira na tela enquanto é dita; a palavra falada agora fica na cor de destaque, as já ditas em branco, as que faltam em branco a 42%. Fonte Inter 800, ~54 px, centralizada a ~75% da altura. Uma palavra por vez foi reprovada («só uma palavra é ruim demais»). Isto vale para motion explicativo com voz; o motion preto de anúncio sem voz continua como em `FORMATOS-ABERTURA-REMIX-E-MOTION.md`.
3. **A palavra «vermelho» (e só ela) aparece em vermelho `#FF4D4D`, sem sublinhado.** O formato preto normalmente não usa vermelho; esta é exceção declarada pela Lua para a palavra que nomeia a cor. Fora dela, só dois tons: branco (dado) e cinza `#8A8A8A` (contexto) mais o verde de destaque da marca.
4. **Sem rótulo «exemplo ilustrativo».** A Lua dispensou (08/12/2026): tudo no motion já é ilustração. Mesmo assim, dado inventado nunca é apresentado como fato nem como resultado de cliente.
5. **Não afirmar o que o produto não faz.** Antes de escrever a copy, ler o código/documento da função (o `docs/` do repositório do produto) e a escrita da narração só promete o que ele faz. Parâmetro padrão ≠ valor fixo: dizer «a janela que você escolher».
6. **Respeitar a área segura:** nada abaixo de ~78% da altura (interface do Instagram); legenda a ~75%; margem lateral de 13%.
7. **Um desenho por ideia**, construído na frente do espectador (eixo → rótulos → curva → valor); depois a imagem para. Crossfade de 0,3 s entre cenas.

## Voz (ElevenLabs)
- Modelo `eleven_v4_turbo`, `language_code: pt`, endpoint `…/text-to-speech/{voice_id}/with-timestamps` (devolve o tempo de cada caractere; o script agrupa em palavras → legenda casa com a voz).
- Voz da biblioteca pública precisa estar na conta: o script adiciona sozinho com `public_owner_id` se a API recusar. Listar vozes pt-BR: `GET /v1/shared-voices?language=pt&gender=male|female&use_cases=social_media`; preview grátis em `preview_url`.
- Para ensino calmo preferir vozes «crisp/casual/gentle»; evitar as «hyped» de vendedor.
- Gerar a prévia de **cada voz** e a Lua escolhe. Registrar a escolhida no `ATIVOS.md` da oferta (voz fixa por produto + idioma).
- Chave em `<COFRE-DE-CREDENCIAIS>` (`ELEVENLABS_API_KEY`), nunca no código nem no chat.

## Armadilhas já vividas
- `--scale=0.667` falha (altura fracionária no encoder). Use 0.5 ou 1.
- Texto de gráfico dentro de `<svg>`: usar `<foreignObject>` para rótulos; coordenadas do gráfico em coordenadas da página com `translate(0,-top)` no grupo.
- Cor de texto dentro de card não herda branco: declarar `color` em todo `div` com texto (um valor ficou preto sobre preto).
- `pkill -f` com um padrão que aparece na própria linha de comando mata o shell (exit 144). Matar por PID (`pgrep -f "[r]emotion render"`).
- Render em série e com `--concurrency=1`; antes de lote, `oc-mem-check`.
- Mídia de terceiros usada como referência (print, reel) vai para `midia/` com `.stignore`; só o texto da análise entra no projeto.
- **Cena do produto é visual, não ficha técnica.** Card de interface parado, com lista de campos, foi reprovado («chato, paradão, técnico»). Mostrar o que a função faz com desenho em movimento (liga, sobe, freia) e deixar nome de campo para o post de tutorial.
