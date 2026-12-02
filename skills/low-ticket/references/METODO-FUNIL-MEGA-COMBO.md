# Método «Funil Mega Combo» (origem: Mentor, Guia de Arte oferta-exemplo-g) — 23/11/2026

Estado: **em avaliação** (pessoa mandou registrar em 23/11/2026; ainda não validou para nenhum mercado). Não migra oferta ativa.
Modelo da página de upsell (cópia offline, mecânica do 1 clique): `_referencias/paginas/guiadeoferta-exemplo-g-combo-2026-11-23/LEIA-ME.md`. Primeira oferta modelada com o método: `OFERTAS/oferta-exemplo-g/`.
Caso de origem e prova: `_referencias/paginas/guiadeoferta-exemplo-g-checkout-2026-11-23/LEIA-ME.md` (+ página em `guiadeoferta-exemplo-g-online-2026-11-20/`).

## A ideia em uma frase
Entrada **baratíssima** (a menor da escada) → **vários order bumps do mesmo tema**, cada um um material pequeno → **um único upsell «Mega Combo»** que empacota o catálogo inteiro com âncora alta («de 197 por 47,90») na página de obrigado → recusa cai numa página simples de acesso.

## Estrutura (valores do caso BR)
| Peça | Caso | Papel |
|---|---|---|
| Front | R$ 4,99 (âncora 99,99), 1 guia PDF | Barato demais pra pensar; compra impulso. Ganha quem vende volume de entrada |
| Bumps | 7 × R$ 5,99 (âncora 9,99), multi-seleção, nenhum marcado como padrão | Cada um = 1 material do mesmo mundo (técnica/ferramenta). Sobe o ticket de R$ 4,99 para ~R$ 47 se pegar todos |
| Upsell | 1 página `/combo/` R$ 47,90 (âncora 197), 15 materiais + extra digital | O ticket real. O combo contém os bumps, então não parece caro pra quem já pegou vários |
| Downsell | nenhum (recusa vai direto pro obrigado) | — |

Princípios que valem copiar (da leitura do caso):
1. **Catálogo de ~15 materiais pequenos do mesmo tema**, escrito uma vez; cada bump e o combo reaproveitam as mesmas peças.
2. **Bumps = os 7 primeiros itens do combo.** Quem comprou bump enxerga o combo como «os outros 8 + desconto».
3. **Upsell como página própria no domínio da oferta** (thank-you do gateway aponta pra ela), com «Pedido recebido!» no topo para tranquilizar antes de vender.
4. **Tabela «só o guia × guia + combo»** e âncora riscada alta; FAQ curto («vou pagar o guia de novo?»).
5. Checkout sem contador, sem formulário longo, Pix + cartão.

## O que NÃO entra direto na nossa casa (conflitos com regras vigentes)
- **Escada de preço:** a casa fixa peças do funil em 2,90–5,90 internacional e **AR 2.900–5.900 ARS (teto)**. O combo (≈10× o front) passa do teto. Precisa decisão da pessoa (ver `ESCADA-DE-PRECO.md` § Argentina).
- **Front:** na Argentina o front padrão é 7.900/14.900 ARS (<Oferta Exemplo>), não o piso. Entrada «a menor possível» exige decisão explícita.
- **Oferta de membro:** todo item que entra no funil nasce com oferta de membro (regra 10/11) e área externa; o caso original entrega por e-mail (ZIP). Nosso padrão é área de membros.
- **Entregável:** nunca HTML/código; é imagem A4 do GPT. 15 materiais × ~18 páginas = ~270 páginas de imagem — **custo de produção é o gargalo do método**.
- **Checkout:** Wiven BR (Pix/CPF) não serve para Argentina. Usar gateway do país conforme `_memoria/contas-e-codigos.md` e a regra de bump/upsell separados no tracker (`CHECKOUT-BUMP-UPSELL.md`).
- **Upsell:** o padrão da casa pós-compra é a escada Escada (`PLAYBOOK-FUNIL-Escada.md`); o combo seria **U1** dessa escada, sem U2 próprio, ou combinado.

## Como usar (quando a pessoa ligar)
Entra como **formato de funil** no Passo 4 (`low-ficha-oferta` + `low-funil`): onde o padrão manda «bump + upsell microSaaS», o método Mega Combo propõe «N bumps do catálogo + 1 combo». Roda o passo a passo normal (Referência → Raio-X/SpyX → Validação → Ficha) e, no 🛑 de funil, mostra as duas opções por extenso.

## Nome
Registrado como **Funil Mega Combo**. Alternativas dadas à pessoa: «Funil Catálogo 4,99», «Funil Mentor Combo». Renomear = trocar aqui, em `_memoria/METODOS-ATIVOS.md` e na linha do `INDICE.md`.
