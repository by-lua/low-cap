# Modelo: prompts de calendário e agenda mensais (KIE) + QA
Copiados do caso Oferta Exemplo E (06/12/2026). Servem de ponto de partida; trocar idioma, nomes de mês/dia, rótulos e cenas.
- `gerar_prompts.py`: lê `produto/texto/calendario-*.md` e `agenda-*.md` e grava 1 prompt por página (caminhos relativos ao arquivo; pasta com espaço ok). Leva: A4 dito no prompt, língua exata, lista de GRAFIAS exatas da página, referência da ES como estilo.
- `qa-prompts-entregavel.py <pasta da oferta>`: compara cada prompt com o texto aprovado (grade × calendário real, marcas, horas, fita, coluna, passos, correspondências, práticas, 3 perguntas, bênção, língua errada, marcador de layout). Rodar antes de gastar crédito; 0 erros = pode gerar.
