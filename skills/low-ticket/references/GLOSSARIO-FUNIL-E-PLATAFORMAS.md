# Glossário do funil + onde cada peça mora (regra de 10/12/2026)

Fonte única dos termos. Agente que mistura estes nomes cria peça no lugar errado e bagunça o gateway e a área de membros.
Antes de criar, renomear ou ligar qualquer peça (bump, upsell, downsell, upgrade, saída, app): leia esta página.

## 1. Quatro coisas diferentes (nunca trocar o nome de uma pela outra)

| Termo | O que é | Quando aparece | No Trackeador |
|---|---|---|---|
| **Order bump** | item extra marcável no checkout, soma no mesmo pedido | **durante** o checkout, antes de pagar | Biblioteca tipo `bump`, ligado com `cg bumps <produto> add` |
| **Upsell** | produto novo oferecido **depois** de pagar (1 clique), preço acima do principal | **depois** da compra (U1, U2) | Biblioteca tipo `upsell`, ligado com `cg funil <produto> ligar --upsell` |
| **Downsell** | versão menor do U1, só para quem **recusou o U1** | depois de recusar o upsell | Biblioteca tipo `downsell`, `cg funil … --downsell` |
| **Upgrade / oferta de saída** | a **mesma página de vendas** (ou o checkout) oferecendo o **Completo mais barato** ou o Básico mais barato quando a pessoa tenta sair (pop-up de saída, roleta, botão voltar) | ao **sair** da página ou do checkout; é um **preço** do produto | **oferta** do produto (`cg ofertas <produto> …`: `sortie`, `saida-auto`, `saida-upgrade`), ligada com `--popup-saida` / `--roleta` / `--voltar-oferta` |

Pop-up de saída com «Completo mais barato» = **upgrade**. **Não é upsell e não é downsell.** Não entra na Biblioteca, não entra em `cg funil`.

### Armadilha do campo `papel` das ofertas do Trackeador
`cg ofertas <produto> listar` mostra a coluna PAPEL (`front`, `upgrade`, `downsell`). Isso é rótulo interno **da oferta de preço** (saída automática vem como `downsell`). **Não é** o downsell do funil pós-compra. Nunca concluir «tem downsell» olhando esta coluna: a prova é `cg funil <produto> ver`.

## 2. O App não é upsell nem downsell
- App Oferta Exemplo E (acesso vitalício) = **order bump** (checkout) + **oferta de membro** (área de membros). Nunca `--tipo upsell` nem `downsell`.
- App/assinatura vendida de verdade como produto-recorrente fica **fora do grafo** (`PECAS-DO-FUNIL.md` §0.3); a skill `low-upsell-app` trata a página/mecânica, e o nome «upsell» ali é histórico.
- Item de App cadastrado na Biblioteca como `upsell` (ou `downsell`) = nomeado errado: corrigir (recriar como `bump`) quando for tocar nele; não ligar no funil.

## 3. A peça mora na plataforma onde a pessoa paga
Quem compra **no checkout do Trackeador** (cartão, Apple/Google Pay, PayPal e as formas já configuradas nele) usa o funil **do Trackeador**: bumps, upsell, downsell, saída.
Quem o nosso checkout **redireciona** para outra plataforma (ex.: MB WAY/Multibanco → Hotmart em Portugal) compra lá, e **lá também precisa ter** o mesmo funil: upsell, downsell, upgrade, saída e as ofertas de membro, com os mesmos valores. O Trackeador não enxerga o que acontece dentro da Hotmart.
- Vale para qualquer redirecionamento (Hotmart, Cakto, outro): oferta que sai do nosso checkout para plataforma X → conferir e criar a peça **em X** E no Trackeador.
- Conferência obrigatória na entrega: Trackeador `cg funil <produto> ver` **e** a ferramenta de funil da plataforma externa (Hotmart: Ferramentas → Funil de Vendas, filtrando pelo produto). Reportar os dois lados, não só um.
- Hotmart: o funil de vendas fica em `Ferramentas → Funil de Vendas`; um funil «Inativo» ou de outro produto **não conta**.

## 4. Área de membros: o checkout dos botões segue o mercado
- **Portugal:** a maior parte da compra vem da Hotmart (MB WAY/Multibanco). A área de membros **continua com links Hotmart** (ofertas de membro, upgrade, combos).
- **Qualquer outro mercado** (FR, ES, AR…): os botões da área de membros apontam para o **checkout do Trackeador** (`…/<produto>-m-…/membre` ou equivalente).
- **Trocou o checkout de uma oferta** (ex.: Hotmart → Trackeador): trocar **na mesma hora** os links da área de membros (`site/painel/` da oferta e o painel de ofertas) e conferir que a peça existe no destino novo. Sem isso o cliente paga no checkout velho.

## 5. Checklist de 6 linhas antes de dizer «tem upsell»
1. Qual é a peça: bump, upsell, downsell ou upgrade/saída? (tabela §1)
2. Em que checkout a pessoa paga: Trackeador, plataforma externa, ou os dois?
3. `cg funil <produto> ver` (Trackeador) e funil da plataforma externa: conferidos com data?
4. Item da Biblioteca com o tipo certo? App nunca `upsell`/`downsell`.
5. Área de membros aponta para o checkout do mercado (§4)?
6. Divergência entre os lados → registrar na `STATUS.md` da oferta e corrigir; não dizer «ok» por um lado só.
