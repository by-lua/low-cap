---
name: ctv-formatos
description: Catálogo de formatos de criativo do sistema LOW-TICKET — o "atalho": a pessoa pede pelo nome ("faz igual o Mentor 139", "iPhone com preço", "carrossel de páginas", "demonstrativo", "POV") e aqui está a receita de cada um (gancho, desenvolvimento, CTA, cena, mídia e blocos de edição). Use ao escolher ou produzir qualquer formato de criativo.
---

<!-- gate-anti-vazamento -->
> **🔒 GATE ANTI-VAZAMENTO (obrigatório, vale antes de qualquer passo desta skill).** Esta skill é **modelo** reutilizável e compartilhável: nada de oferta real entra nela nem sai dela para um pacote público. Isso inclui **imagem** (capa, mockup, story, print de página ou de checkout, foto de produto, depoimento, rosto de pessoa real, print de anúncio ou de vídeo de terceiros), **nome** (oferta, produto, marca, expert, mentor, concorrente, cliente), **preço, copy, domínio, conta e ID**. Em exemplo, use `Oferta Exemplo`, `nicho`, `Mentor`.
> **Onde esta skill pedir uma imagem de REFERÊNCIA:** use só (1) a que a **pessoa anexar nesta sessão** (fica na pasta da oferta dela, nunca em `skills/`), (2) uma **imagem gerada nova**, sem marca, sem nome e sem rosto real, ou (3) a **descrição escrita** em `low-ticket/references/REFERENCIAS-VISUAIS.md`: descreva à pessoa o que ela precisa trazer e **pergunte**, em vez de inventar ou de buscar em outra oferta. Se um passo citar um arquivo de imagem que não existe aqui, ele pertence a uma oferta real e foi retirado de propósito.
> Regra completa e checklist de saída: `low-ticket/references/GATE-ANTI-VAZAMENTO.md`.

# ctv-formatos — catálogo

Todo formato tem **gancho → desenvolvimento (mecanismo) → CTA**. No vídeo são falados; na imagem viram 3 andares
(headline = gancho · texto de baixo = mecanismo · CTA). Copy: `ctv-copy`. Edição: blocos da `ctv-edicao`.
> **Todo formato (regra de 04/12/2026):** entregável sempre em movimento, nunca slide parado; formato com personagem = no máximo 2 cenas dele no começo, o resto takes do material (exceto puramente motion/ilustração). Regra: `criativo/SKILL.md` § 🔒 «ENTREGÁVEL SEMPRE EM MOVIMENTO».

| # | Formato | Mídia | Gancho | Desenvolvimento | CTA | Em cena | Edição (blocos) |
|---|---|---|---|---|---|---|---|
| 1 | Demonstrativo | vídeo | dor, 1-2 frases | por que funciona + material por dentro | comando | tela do painel + mesa real, ninguém em quadro | 1-10, layouts tela/70-30/mesa |
| 2 | UGC cliente | vídeo | identificação com a dor | "existe uma maneira…" + "aprendi nesse material" | comando pessoal | cliente segurando o material, falando | 1-10, texto topo = Story |
| 3 | Expert | vídeo | dor ou contraste de autoridade | mecanismo + frase de autoridade | comando | especialista com o material aberto | 1-10, topo = promessa |
| 4 | Caixinha — expert | vídeo | a pergunta (objeção real) | expert responde com o mecanismo | comando | expert lendo e respondendo | 1-10 |
| 5 | Caixinha de perguntas | imagem | caixinha com a pergunta (objeção real) | resposta com o mecanismo, 1-2 linhas | CTA curto | pessoa segurando o material + caixinha de Stories | — |
| 6 | Ugly iPhone | imagem | promessa/dor | o que o produto faz | CTA curto | foto feia de celular, 1-2 aparelhos + 3-4 folhas reais | — |
| 7 | Ugly iPhone com preço | imagem | promessa/dor | o que faz + preço do plano mais barato | CTA | igual ao 6 (única peça de preço da campanha) | — |
| 8 | Antes e depois | imagem | o "antes" (a dor em cena) | o "depois" + o material | CTA | modelado de um que roda na Biblioteca | — |
| 9 | **Frase direta** (o "direto" do Mentor, versão clara) | imagem | promessa/dor clara — **nunca curiosidade** | **nome do produto** + o que ele faz pela pessoa, 1-2 linhas | "Acesse agora" / "Acesse aqui" (+ preço do plano mais barato, opcional — se tiver preço, é a peça de preço da campanha) | **só texto**: fundo **branco** (texto preto + destaque vermelho) **ou** fundo **preto** (texto branco + destaque vermelho); alterna branco/preto entre levas | — |
| 11 | Carrossel de páginas | carrossel | card 1 = dor/promessa | páginas reais do entregável (recorte 4:5) | card final "ver por dentro" | ≥5 cards, **sem preço** | — |
| 12 | POV | vídeo | "POV: você…" (cena da dor) | a virada com o material | comando | 1ª pessoa, mãos + material | 1-10 |
| 13 | **Explicador de mecanismo** — 🧪 PILOTO (01/11/2026) | vídeo | dor/pergunta concreta, ≤2 frases | produto real até a 3ª frase + "por que funciona" em 2-4 mecanismos | comando | pessoa ou voz como âncora · cena real pro concreto · **animação** pro que não se filma | 1-10 + **bloco E** |
| 14 | **Imagem animada** (4:5, `.mp4` 7,2 s com trilha) — ✅ ATIVO (07/11/2026) | imagem animada | o da arte pronta (já na base) | o da arte pronta (já na base) | **só o CTA anima:** botão pulsando + seta vermelha pulando acima dele (+ valor, se houver) | **1 modo (regra de 14/11/2026):** estática completa pronta do GPT + **base = a mesma peça sem botão/seta/valor**; headline/nota/selo/páginas ficam parados. Sem zoom. | `scripts/animar-imagem/animar-imagem.sh` · `scripts/animar-paginas/` (páginas deslizando + `finalizar-animada.sh`) · 3 estilos prontos A/B/C e regra 16/11 (pessoa/cena de vídeo nunca por código; entregável por dentro nunca no Flow) em `formatos/imagem-animada.md` |
| 15 | **Grade 2×2 de páginas abertas** (ugly iPhone) | imagem 4:5 | título em caixa branca no topo | 4 páginas reais abertas em grade + elementos crus do nicho | CTA curto | foto tosca de celular, mesa, sem preço | — · receita `formatos/imagens-4x5-grade-e-pessoa.md` |
| 16 | **Pessoa com 2 páginas abertas** | imagem 4:5 (estática ou animada) | frase ou selo de valor | pessoa de rosto base segura 2 páginas abertas no meio | botão CTA + selo | rosto parcial atrás das páginas | — · receita `formatos/imagens-4x5-grade-e-pessoa.md` |
| 17 | **História ilustrada** (imagens paradas + narração) | vídeo 9:16 ~60 s | fato surpreendente do tema | 5-7 beats de pintura/colagem + legenda palavra por palavra | ponte + CTA com o material | sem pessoa | — · receita `formatos/historia-ilustrada.md` |
| 18 | **Personagem animado** (minissérie de mascote) — 🧪 NOVO (26/11/2026) | vídeo 9:16 | personagem fala a dor/promessa em 1ª pessoa | o produto/tema personificado explica, 1 ideia por episódio | comando ou «amanhã na série…» | mascote 3D do produto, cenário fixo, legenda palavra por palavra | 1-10 · GPT cria personagem → folha de poses → **storyboard em imagem** → Flow · receita `formatos/personagem-animado.md` |

**Frase direta = clareza, não mistério (regra de 01/11/2026).** Quem vê em 1 segundo sabe **o que é o produto, o que
faz e onde clicar**. Frase que só desperta curiosidade ("o segredo que ninguém conta…") reprova.

**Expert e UGC não são formato — são QUEM APARECE (regra de 01/11/2026).** Qualquer formato pode ter cliente ou
especialista em cena. **Imagem:** a pessoa entra na foto segurando o material e os 3 andares não mudam (headline
dor/promessa · mecanismo · CTA) — não existe "expert estático" nem imagem que "passa autoridade". **Vídeo:** UGC = opinião
de quem usou; expert = a mesma copy + a frase de autoridade antes do CTA (só no vídeo).

**Pedido pelo nome de um vídeo do Mentor** ("igual o Mentor 139"): achar o vídeo em
`metodo-Mentor-Mentor/references/INDICE.md`, entender o que ele faz (gesto, cenário, fala, ordem) e aplicar
na nossa oferta, com o fecho padrão nosso (card preto + CTA mudo).

Formato novo → linha nova aqui (+ arquivo `formatos/<nome>.md` se a receita for longa). Detalhe dos formatos
de vídeo: `criativo/references/ROTEIRO-POR-FORMATO.md` · imagem: `criativo/references/tipos-de-imagem.md`.
