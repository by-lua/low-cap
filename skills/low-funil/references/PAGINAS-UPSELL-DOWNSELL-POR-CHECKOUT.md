# Páginas de upsell e downsell — modelo e nome da pasta por checkout (regra de 13/12/2026)

## 1. Modelo = as páginas da oferta espelho (FR)
As páginas de upsell/downsell de uma oferta nova são **cópia fiel das da oferta de origem**, nunca uma página inventada. O modelo vivo é a pasta do site da FR (`LOW-<ORGANIZAÇÃO>-NOVA/<slug-da-oferta>/site/offre-app/`):

| Papel | Arquivo FR | Observação |
|---|---|---|
| Upsell 1 | `journal.html` | « Non merci » → downsell |
| Downsell do upsell 1 | `journal-derniere.html` | « Non merci » → próximo upsell |
| Upsell 2 / 3 | `guide-nicho.html` (+ `-derniere`), `nicho.html` | último « Non merci » → `/painel/` |
| Oferta de saída (back-redirect) | `retour.html` | |
| Estilo | `funil.css` | |

Se a oferta nova tem outro conjunto de upsells, o nome do arquivo muda, a estrutura não. Em outro idioma: copiar o HTML e traduzir texto; imagens vêm do próprio entregável (páginas do PDF), sem arte nova, a não ser que a pessoa mande gerar no ChatGPT/Playwright.

**Cópia pronta para usar (13/12/2026):** `(referência não incluída no pacote público)/` (as da FR) e `(referência não incluída no pacote público)/` (as da UK, inglês), com placeholders no lugar de marca/domínio/pixel. Ver `../modelos/README.md`.

## 2. O nome da pasta diz de qual checkout é a página
Regra (13/12/2026): o caminho público da página **sempre leva o sufixo do checkout**, para ninguém ligar a página de um gateway no funil de outro.

- `offer-app-track/` — checkout **Trackeador**. Em francês `offre-app-track/`, em espanhol `oferta-app-track/`.
- `offer-app-hot/` — checkout **Hotmart**. Só existe se a oferta tem funil Hotmart (Portugal híbrido, por exemplo). Oferta sem Hotmart **não cria a pasta** (UK: só `-track`).
- Outros gateways: `-ckt` (Cakto) e assim por diante, mesma sigla do nome do item na Biblioteca (`- TRACK`, `- HOT`, `- CKT`).
- Todo link interno da página, o CSS, as imagens (`/offer-app-track/img/...`), o `--pagina` do item na Biblioteca e o link do back-redirect no site usam esse caminho completo. Pasta sem sufixo (`offer-app/`) é erro.
- A pasta é a referência que o script de deploy copia: `montar_deploy_*.py` copia só as pastas com sufixo e não leva rascunho (páginas sem funil ligado).

## 3. Página do Trackeador (`-track`) — o código que tem que estar nela
1. `<head>`: loader do Trackeador do site (`<script src="…/api/pixel?pixel=<ID do pixel do dashboard da oferta>" async>`) e, logo depois, o pixel Meta da oferta (init + PageView). Mesmo bloco da página de vendas da oferta; ID e domínio vêm do arquivo local da oferta (`MAPA-CHECKOUT.md`/`_memoria`), nunca da skill.
2. Fim do `<body>`: `<script src="https://pay.adstrackeador.com/api/funil/widget.js" defer></script>`.
3. Botão de aceitar: `data-tk-funil="aceitar"`, com `<span data-tk-funil-preco>` (o preço vem do item da Biblioteca) e `<p data-tk-funil-erro hidden>`.
4. Link de recusar: `<a data-decline data-tk-funil="recusar" href="/<pasta>-track/<próxima>.html">` — HTML puro, funciona sem JS. O Trackeador decide o próximo passo; o `href` é o plano B.
5. Sem preço escrito no texto, sem `CONFIG`/`PLACEHOLDER_*`/`buy.js` (isso era do rascunho sem checkout).
6. Na Biblioteca do dashboard: item com tipo (upsell/downsell), preço, capa 400×400, descrição, nome terminando em ` - TRACK`, e `cg biblioteca editar <item> --pagina https://<site>/<pasta>-track/<arquivo>.html`. Depois `cg funil <produto-de-frente> ligar --upsell <item> [--downsell <item>]` em cada produto de frente.
7. Conferir: página 200 sem login; `widget.js` e `data-tk-funil="aceitar"` presentes; `cg funil <produto> ver` mostra a ordem certa; produto de membro correspondente criado e dentro do `product_ids` do webhook de entrega.

## 3b. Favicon obrigatório (regra de 13/12/2026)
Toda página do funil, **principalmente o back-redirect (`retour`/`return`)**, leva no `<head>` o favicon: `<link rel="icon" type="image/svg+xml" href="/img/favicon.svg">`, o PNG 32 e o `apple-touch-icon`, e os 3 arquivos existem no deploy (`/img/`). Conferir com `curl` 200 antes de publicar. Os modelos desta skill já trazem as linhas.

## 4. Antes de dar a página por pronta
Abrir as páginas para a pessoa ver (aprovação dela antes de divulgar) e conferir que nenhum link, imagem ou `--pagina` aponta para pasta sem sufixo.
