# Preço local na página = o que o Trackeador cobra (regra de 08/12/2026)

**Regra:** o preço em moeda local mostrado na página tem de ser **igual ao que o checkout do Trackeador cobra** naquela moeda. Nunca valor lido da Hotmart/de outro gateway, nem cotação do dia do navegador, nem número lido "a olho" do checkout público (a leitura de 07/12 errou a Colômbia e deixou o desconto da saída em zero). **Fonte = API do Trackeador via CLI**, não print nem navegador.

## Como ler (API)
- CLI >= 1.80 (`trackeador update` se for mais velho: a 1.73 não mostra preço por moeda).
- **Nunca leia o preço abrindo o checkout público com `?pais=XX`** (desde o item 287, 11/12/2026, o link com `?pais=` responde 308 para o país do IP do SERVIDOR e o preço lido sai errado; item 303). A fonte é só a tabela abaixo (a mesma da API `GET /api/cg/checkouts/:id/price-table`); `scripts/gerar-hm-track.py` faz isso e tem `--so-imprimir` (mostra a tabela sem gravar nada).
- `trackeador --org <org> cg ofertas <produto> listar --todas-moedas` (ou `--moedas MXN,COP,CRC,…`; desde o item 303 a tabela inclui CRC, DOP, GTQ, HNL e NIO) → por oferta, tabela `MOEDA · PREÇO COBRADO · ORIGEM` (`auto (convertido)` ou `editado`). Preço fixo editado numa moeda vence a conversão.
- O checkout converte SEMPRE automático a partir da moeda base da oferta (cotação própria do Track); por isso a tabela muda quando a cotação muda: regenerar de vez em quando e **sempre depois de mudar preço ou fixar valor numa moeda**.
- O site não chama a API ao vivo (precisa de login); a tabela vai embutida no script da página.

## Script da página
- Padrão da página: um script de preço local com a tabela `HM[<preço USD>][<moeda>]` (linha única `  var HM = {...};`) que troca o preço de cada `.price-note[data-usd]` pela moeda do país da visita, com o US$ embaixo e o aviso «valor aproximado». País: `/cdn-cgi/trace`, depois fuso/idioma; `?pais=XX` força para teste.
- **Moeda que o Track não cota** (checkout cobra em USD): o script deixa a página só em US$ (conjunto `SEM_COTIZACION`). Em 08/12/2026 o Track não cotava CRC, DOP, GTQ, HNL, NIO, PAB. Conferir com `listar --todas-moedas` antes de decidir.
- Moeda ausente da tabela mas cotada pelo Track: aborta o gerador (não inventar).

## Gerar
```
python3 -I _skills/low-pagina/scripts/gerar-hm-track.py <caminho-do-script.js> --org <org> \
  --mapa "<produto>:<código-da-oferta>:<preço-usd>,..."
```
Depois: `node --check` no script, copiar para a pasta de deploy da página, publicar e conferir no ar (`curl` do arquivo e do valor de uma moeda). O dado de cada oferta (org, slugs, mapa preço→oferta) fica no `STATUS.md`/`CLAUDE.md` da oferta, nunca aqui.

## Conferência
Comparar a tabela do site com o Track (script de comparação = mesmo parse do gerador): qualquer diferença em qualquer moeda = regenerar. Atenção a preço que sai igual entre ofertas diferentes numa moeda (ex.: piso do gateway) — avisar a pessoa, o desconto some.

## Atualizar sozinho (08/12/2026)
Padrão: um `.sh` por oferta que roda o gerador numa CÓPIA do script, compara, e só publica se mudou (com trava: variação > 25% por valor = não publica, só loga), agendado por timer `systemd --user` (4x ao dia, `Persistent=true`). Em unidade systemd, **caminho com espaço vai entre aspas no `ExecStart`** e o `PATH` precisa incluir o `~/.local/bin` (CLI do Track e wrangler). O arquivo da oferta guarda o `.sh`, o `MAPA` e o log; a skill não.
