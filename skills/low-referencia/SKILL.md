---
name: low-referencia
description: Etapa E1 (porta manual) do sistema LOW-TICKET — a pessoa achou uma oferta na Biblioteca e manda o link + explicação. Salva tudo cru, abre a página e o checkout do anunciante, baixa as imagens da página e escreve o REFERENCIA.md. Use quando a pessoa mandar link de anunciante/anúncio/página pra modelar, ou "achei essa oferta".
---

<!-- gate-anti-vazamento -->
> **🔒 GATE ANTI-VAZAMENTO (obrigatório, vale antes de qualquer passo desta skill).** Esta skill é **modelo** reutilizável e compartilhável: nada de oferta real entra nela nem sai dela para um pacote público. Isso inclui **imagem** (capa, mockup, story, print de página ou de checkout, foto de produto, depoimento, rosto de pessoa real, print de anúncio ou de vídeo de terceiros), **nome** (oferta, produto, marca, expert, mentor, concorrente, cliente), **preço, copy, domínio, conta e ID**. Em exemplo, use `Oferta Exemplo`, `nicho`, `Mentor`.
> **Onde esta skill pedir uma imagem de REFERÊNCIA:** use só (1) a que a **pessoa anexar nesta sessão** (fica na pasta da oferta dela, nunca em `skills/`), (2) uma **imagem gerada nova**, sem marca, sem nome e sem rosto real, ou (3) a **descrição escrita** em `low-ticket/references/REFERENCIAS-VISUAIS.md`: descreva à pessoa o que ela precisa trazer e **pergunte**, em vez de inventar ou de buscar em outra oferta. Se um passo citar um arquivo de imagem que não existe aqui, ele pertence a uma oferta real e foi retirado de propósito.
> Regra completa e checklist de saída: `low-ticket/references/GATE-ANTI-VAZAMENTO.md`.

# low-referencia — E1, porta manual

**Entrada:** link (Biblioteca do anunciante, anúncio ou página de vendas) + o que a pessoa explicou.
**Saída:** `OFERTAS/<slug>/pesquisa/da-pessoa/<AAAA-MM-DD>-<assunto>.md` · `pesquisa/REFERENCIA.md` ·
`pesquisa/referencia/imagens-origem/*`. Depois: `low-modelador`.

## Passos
1. **Salvar cru ANTES de pensar.** `pesquisa/da-pessoa/<data>-<assunto>.md`: link exato, texto da pessoa **literal**
   (sem resumir), data, prints que ela mandou (copiar pra mesma pasta). Nada que a pessoa manda se perde.
2. **Pasta da oferta.** Não existe → criar `OFERTAS/<slug>/` no padrão (skill `organizar-projeto`), slug curto
   + sufixo de mercado se precisar (`-ar`, `-us`). Oferta já ativa: não mexer em nada além de `pesquisa/`.
3. **Abrir a página até o checkout** — `agent-browser` com perfil do sistema (`~/.claude/docs/browsers.md`; nunca
   `agent-browser open` cru). Ler do topo ao rodapé; seguir quiz/VSL; abrir o checkout (preço, bumps, gateway).
4. **Baixar TODAS as imagens da página** (todo `src`, inclusive lazy) → `pesquisa/referencia/imagens-origem/`,
   nomes em ordem de aparição (`01-hero.webp`…).
5. **Escrever `pesquisa/REFERENCIA.md`:**
   - anunciante, link da Biblioteca, nº de anúncios ativos, há quantos dias roda o mais antigo, país/idioma;
   - o que é (1 frase) · entregável · bônus · garantia · preço e planos · order bumps · upsell/downsell · gateway;
   - o que protege a oferta (o que é difícil de copiar);
   - **tabela das imagens baixadas**: arquivo · o que mostra (mockup, página por dentro, mapa, pôster, folha de
     exercício, depoimento) · seção onde aparece. É a base visual da página (E3/E5) e do entregável (E4);
   - o que não deu pra ver.
6. **Vídeos dos anúncios** (se for modelar criativo): baixar em
   `~/Documentos/TRAMPO/midia/CRIATIVOS-CONCORRENTES/<SLUG>-<assunto>/` (mídia de terceiro não
   fica na pasta sincronizada — ver `PROJETOS/CLAUDE.md`), symlink em `pesquisa/referencia/videos`.
   Transcrição e análise: `ctv-modelar-concorrente`.
7. Devolver à pessoa: 5 linhas (o que é, preço, funil, quantas imagens baixadas, o que faltou) → `low-modelador`.
