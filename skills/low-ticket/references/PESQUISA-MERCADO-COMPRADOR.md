# PESQUISA DE MERCADO COMPRADOR — prova de compra antes de escolher peça

**Padrão da casa desde 21/11/2026 (pessoa).** Serve para entender quem paga de verdade e o que ela paga, antes de decidir upsell, bump, downsell ou oferta nova.

**Princípio:** o que a pessoa **compra** vale mais que o que ela **busca**. Busca, views e curtidas são só apoio. Prova de compra = venda nossa, anúncio rodando há muito tempo, mais vendido em loja, app pago, preço praticado.

## Quando rodar
- Antes de escolher upsell, bump ou downsell de uma oferta (e antes de produzir a peça).
- Antes de abrir oferta nova ou trocar o ativo central (ex.: tema A × tema B).
- Quando uma peça do funil vende abaixo da banda do método (`PECAS-DO-FUNIL.md` §4) e não se sabe se o erro é a peça ou a página.

Não rodar para peça já validada pelo gate da casa e vendendo dentro da banda.

## Convenção do relatório
`F` = fato com fonte, número e data · `I` = inferência · `⚠` = lacuna, não medido. Nunca misturar. Número que não está na fonte não entra.

## Passo a passo

1. **Nossos compradores (rastreador de vendas)** — CLI do rastreador: `<cli> --org <org> analise --dashboard "<dashboard>" --periodo max` e 30 dias; `bumps --period max`; `vendas pagamentos`; `publico --dim genero|idade|pais|dispositivo`; `events --type sale_paid`.
   Registrar: vendas, receita do front, ticket líquido, CPA, ROAS; aceite de cada bump/upsell (compras e %); plano caro × barato; países; forma de pagamento; idade/gênero (só gasto, se não houver venda por faixa); celular × desktop.
   Medir a visita à página do upsell (PageView) antes de concluir que a peça não vende: 0% sem prova de visita pode ser nó quebrado.

2. **Biblioteca de Anúncios da Meta, país do mercado** — filtro anúncios ativos, `search_type=keyword_unordered`, mídia todas, sem login. Para cada termo: total (~N), lidos, quantos com 30+ dias, anunciantes e produtos.
   Regra da casa: 1 criativo com 30+ dias = peça validada; 3–5 criativos a cada 15 dias = validada. Anúncio antigo = alguém comprando.
   Termos: o tema em teste (vários sinônimos no idioma local), temas vizinhos do nicho e termos de produto (curso, agenda, diário, nicho…). Palavra solta ambígua polui o resultado: anotar e não usar o número.

3. **Mais vendidos em loja** — Amazon do país (posição na subcategoria, avaliações, preço, data) e Etsy (anúncio, preço, vendas **da loja**, avaliações). Etsy e Amazon bloqueiam curl: usar navegador real.

4. **Apps** — App Store do país (notas, preço, compras no app) e Google Play (downloads, que são globais). Anotar modelo: grátis + anúncio, assinatura, vitalício, pago.

5. **Faixa de preço** — tabela por categoria (físico, curso, printable, app) com o preço lido **na landing**, não no card do anúncio. Comparar com o nosso front, bumps e upsells.

6. **Comparativo de temas** — uma tabela com as mesmas linhas para cada tema candidato: anúncios ativos, anúncios 30+ dias, anúncio mais antigo, curso digital, livro/Amazon, app, printable, público do conteúdo.

7. **Teste de upsell** — aplicar `PECAS-DO-FUNIL.md` a cada peça candidata, uma por uma:
   - Próxima dor? (resolve a etapa que vem logo depois do principal, não a mesma com outro nome.)
   - Formato rápido de produzir e consumir?
   - Cobre lacuna que o concorrente não entrega?
   3 sim para entrar. Depois: validação (passo 2), matriz anti-overlap (duas peças na mesma célula = uma sobra), formato e lugar (simples → bump barato; complexo → upsell, nunca bump), preço (bandas do método: bump 10–30%, upsell pós-compra 3–10%, downsell 1–3%) e checklist de upsell (`_skills/low-upsell-app/references/CHECKLIST-UPSELL-QUALQUER-OFERTA.md`).

8. **Veredito** — ativo forte, médio ou fraco por tema; escada recomendada (U1, U2, oferta final, downsell); o que fica fora do funil; o que não fazer. Se a pessoa insistir num ativo fraco: validar antes de produzir (landing + 2–3 criativos por 15 dias).

9. **Limitações** — listar o que não foi medido (Trends, redes que exigem login, totais aproximados da Biblioteca, vendas de loja global, rankings que mudam de hora em hora, split de plano inferido). Sem isso o relatório não está pronto.

## Entrega
- Relatório `.md` na pasta `pesquisa/` da oferta, com data no nome, com a convenção F/I/⚠ e as fontes.
- Página visual em português para a pessoa (resposta curta no topo, gráficos, fato separado de inferência, termo estrangeiro com tradução ao lado), salva ao lado do `.md` e publicada como Artifact privado.
- Dados brutos (scripts de coleta, JSON) na mesma pasta; nada de dado pessoal ou da empresa neste método.

## Como repetir
Mesmos termos, mesmos filtros e o mesmo período-base, anotando a data. Para comparar rodadas, manter a tabela do passo 6 com as mesmas linhas. Rodada nova só depois de 30+ dias ou de mudança grande no funil.
