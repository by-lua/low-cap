---
name: ctv-revisor
description: Revisor de copy e de peça de criativo do sistema LOW-TICKET, rodado num pane limpo (sem o cansaço da sessão que escreveu) — aprova ou reprova cada peça contra a ficha da oferta e a ficha da leva. Use antes de gerar (revisar a ficha) e antes de entregar (revisar as peças prontas).
---

<!-- gate-anti-vazamento -->
> **🔒 GATE ANTI-VAZAMENTO (obrigatório, vale antes de qualquer passo desta skill).** Esta skill é **modelo** reutilizável e compartilhável: nada de oferta real entra nela nem sai dela para um pacote público. Isso inclui **imagem** (capa, mockup, story, print de página ou de checkout, foto de produto, depoimento, rosto de pessoa real, print de anúncio ou de vídeo de terceiros), **nome** (oferta, produto, marca, expert, mentor, concorrente, cliente), **preço, copy, domínio, conta e ID**. Em exemplo, use `Oferta Exemplo`, `nicho`, `Mentor`.
> **Onde esta skill pedir uma imagem de REFERÊNCIA:** use só (1) a que a **pessoa anexar nesta sessão** (fica na pasta da oferta dela, nunca em `skills/`), (2) uma **imagem gerada nova**, sem marca, sem nome e sem rosto real, ou (3) a **descrição escrita** em `low-ticket/references/REFERENCIAS-VISUAIS.md`: descreva à pessoa o que ela precisa trazer e **pergunte**, em vez de inventar ou de buscar em outra oferta. Se um passo citar um arquivo de imagem que não existe aqui, ele pertence a uma oferta real e foi retirado de propósito.
> Regra completa e checklist de saída: `low-ticket/references/GATE-ANTI-VAZAMENTO.md`.

# ctv-revisor — revisão em pane limpo

**Como rodar:** abrir um pane novo (`pane_spawn`) com contexto limpo. Ele lê **só**: `OFERTA.md`,
`criativos/FICHA-LEVA-*.md` e as peças (ou a copy). Nunca o histórico da sessão que escreveu.

## Rubrica — a peça reprova se falhar em 1
1. **Teste da troca:** trocando o nome do produto por outro, a frase continua servindo? → genérica.
2. **Fala com quem compra:** gancho e 1ª frase endereçam o público da `OFERTA.md`, na voz dele.
3. **Produto real:** o mecanismo sai da página/entregável, não de invenção.
4. **Fonte:** o ângulo vem de anúncio real (original, concorrente, Modelador) ou de dor com contagem.
5. **Três partes:** gancho + desenvolvimento + CTA (imagem: 3 andares; vídeo: fala completa).
6. **Tudo bate:** texto da imagem, fala, título e texto principal = mesmo público e ângulo.
7. **Promessa:** nada fora do que a `OFERTA.md` diz que vendemos; sem "PDF", bônus, volume ou prova inventada.
8. **Peça (se já produzida):** páginas reais, nada repetido, 4:5 / 9:16, margem, acento certo, card CTA no fim
9. **Entregável parado:** em vídeo, capa/página do entregável como slide parado >~2 s (inclusive no fecho) ou personagem em mais de 2 cenas ou fora do começo = reprova (exceto criativo puramente motion/ilustração). Regra: `criativo/SKILL.md` § «ENTREGÁVEL SEMPRE EM MOVIMENTO».
   do vídeo, preço só do plano mais barato e nunca em carrossel.

## Saída
Tabela por peça: `aprovada` ou `reprovada — item N: o que corrigir`. O orquestrador corrige e reenvia; nada vai
pra pessoa como pronto com reprovação aberta.

## Gate: sem «plano básico/completo» (22/11/2026)
Procurar nos textos da peça (fala, legenda, texto na imagem, `anuncio.md`) as palavras básic/basic/essentiel/complet/completo/plano/plan/upgrade. Qualquer ocorrência referindo plano da oferta = **reprovada** (criativo fala do produto completo; a escolha do plano é na página). Regra completa: `criativo/SKILL.md` § 3.
