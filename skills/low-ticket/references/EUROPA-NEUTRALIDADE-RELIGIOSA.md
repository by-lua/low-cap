# Europa: copy e página neutras quanto a religião (regra de 09/12/2026)

**Regra:** oferta para país da Europa (FR, PT, ES-Espanha, IT e demais): a PÁGINA e a copy da página saem neutras em tema religioso/esotérico. A Meta marcou o dataset do <Oferta Exemplo> FR como «Religião» (04/12/2026, bloqueio UE em ~2 dias) e a revisão passou depois da neutralização (09/12/2026).
**Só página.** Criativo (ângulo, gancho, fala) fica livre: não restringir por causa disso.

## Quando vale
- Oferta nova com público europeu: já nasce neutra, antes do 1º deploy.
- Oferta espelho (outro idioma de produto já neutro): herda a versão neutra do original, nunca a esotérica.
- Mesmo dataset/pixel em mais de um domínio: um domínio marcado contamina os outros; neutralizar todos.

## Como (receita do FR, replicada no ES e PT em 09/12/2026)
1. Backup `site/index-pre-neutro-<data>.html`.
2. Script de troca de texto: modelo `<slug-da-oferta>/site/scripts/neutralizar_copy.py` (ES/PT em `oferta-exemplo-e-{es,pt}/site/scripts/`). Caminho por argumento; troca só texto visível/alt; imprime `SOBROU:` com o que falta. Rodar até sobrar só nome de arquivo e comentário.
3. Trocas de termo: ritual→rotina/routine · sabbat→estação · bruxa/Sorcière→Principiante (guia do iniciante) · Oferta Exemplo I Mágico do Zodíaco→Oferta Exemplo I dos 12 Signos · Roda do Ano e 8 Sabbats→Calendário das 8 Estações · Ritual de Passagem→Balanço e Partida · Agenda Mágica→Agenda de Bem-Estar · stickers mágicos→stickers · «acende uma vela»→«tira um momento para ti» (ícone ☕) · altar/grimório/cristais/deusas/energia/arquétipos fora · «ano mágico»→«ano». Nome do produto («Oferta Exemplo E») fica.
4. Imagens da página (OCR da Meta lê imagem): 7 capas de bônus com título novo e sem fundo esotérico, kit, depoimentos, foto de uso com altar, galeria `img/pages` (8) e loops hero/agenda. Mesmo visual do original, troca só elementos e texto; 1 de cada tipo para a pessoa revisar antes do lote.
5. Pendente por padrão (não bloqueou no FR): produto PDF, `/painel`, `/app`, páginas legais.
6. Publicar só com OK da pessoa; depois pedir revisão da Meta e registrar no `STATUS.md`.

Fonte: `LOW-<ORGANIZAÇÃO>-NOVA/<slug-da-oferta>/CLAUDE.md` § NEUTRALIZAÇÃO; memória `feedback-religiao-meta-so-pagina`.
