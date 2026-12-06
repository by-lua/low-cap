# Modelo: prompts de calendário e agenda mensais (KIE) + QA
Copiados do caso Oferta Exemplo E (06/12/2026). Servem de ponto de partida; trocar idioma, nomes de mês/dia, rótulos e cenas.
- `gerar_prompts.py`: lê `produto/texto/calendario-*.md` e `agenda-*.md` e grava 1 prompt por página (caminhos relativos ao arquivo; pasta com espaço ok). Leva: A4 dito no prompt, língua exata, lista de GRAFIAS exatas da página, referência da ES como estilo.
- `qa-prompts-entregavel.py <pasta da oferta>`: compara cada prompt com o texto aprovado (grade × calendário real, marcas, horas, fita, coluna, passos, correspondências, práticas, 3 perguntas, bênção, língua errada, marcador de layout). Rodar antes de gastar crédito; 0 erros = pode gerar.

## Atualização 06/12/2026 (lote real PT-PT, ~70 páginas)
- `gerar_prompts_bonus.py`: 1 prompt por página de bónus/abertura a partir de `produto/texto/` (seções «## Página N»), página FINAL da ES como referência (`.ref`), `.asp` (3:4 ou 9:16).
- `gerar-lote-paginas.sh` (calendário/agenda) e `gerar-lote-bonus.sh`: `xargs -P 3-4`, pulam o que já existe em `bruto/`, 2 tentativas, log por página. Não editar um .sh enquanto ele roda (bash lê o arquivo aos poucos). Para encadear lotes não usar `pgrep -f <nome do .sh>` dentro de `bash -c` com esse nome (acha a si mesmo e nunca começa): rodar o 2º lote direto, com outro paralelismo.

## 06/12/2026 (fim do dia)
- `gerar_prompts.py` / `gerar_prompts_bonus.py` já geram no formato de blocos (função `blocos()`), sem citar outra língua, com título em bloco separado, soletração das palavras que falham e grafias só da página. Usar estes como base; trocar idioma, rótulos, meses, cenas.
- Bónus: o título de seções sem linha «Título:» vem do cabeçalho «## Página N — …» (`com_titulo()`): sem isso o signo/datas do B3 não entram na imagem.
- Fluxo obrigatório: teste de 1 página de CADA tipo → revisão da pessoa → lote em fatias (ver SKILL § REGRA DURA).

- **PASSO 0:** a referência tem de estar no idioma certo. Os geradores usam `refs-guia-<idioma>/guia-<tipo>.png` (aprovada) e só caem na origem se a guia não existe.

## Scripts de portão (regra de 06/12/2026)
- `lote-comum.sh`: portão comum (custo, saldo KIE, guia aprovada, `CONFIRMADO`).
- `gerar-lote-paginas.sh <oferta> <paralelo> [--teste <n> | --regenerar a,b]` e `gerar-lote-bonus.sh` (mesma forma). Sem opção = só o que falta. `--teste` = 1 página com a ref da origem.
- `aprovar-guia.sh <oferta> <tipo> <png>`: só depois do OK da pessoa; grava `APROVADAS.txt`.
- `conferir-pagina.py <png|pasta> <prompt|pasta>`: OCR.
- `aprovar-pagina.sh <oferta> <nome> <destino em ENTREGA>`: exige OCR aprovado + `OK_DA_PESSOA=sim`; é o único caminho para `produto/ENTREGA/`.
