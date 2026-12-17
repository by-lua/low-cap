# Copo azul — procedimento de variação de criativo validado (regra de 13/11/2026)

Quando a pessoa pedir «variação / copo azul / faz variações do CT X» (método do Mentor, `(referência não incluída no pacote público)` § «A variação que ele AUTORIZA»):

1. **Pegar o criativo ORIGINAL VALIDADO, inteiro, como está** (a imagem final do CT de origem; se a variação será animada, a **peça COMPLETA** — headline, nota, selo e botão na arte — porque a base da animação é derivada dela depois, só sem botão/seta/valor; vídeo vencedor → um frame/cena). Ele é a única referência anexada.
2. **PRIMEIRO pensar as modificações** (com pessoa: preencher a ficha de cena — local, roupa, pose, câmera, material, luz; `PERSONA-EXPERT-VOZ-POR-PRODUTO.md` § Ficha de cena; vale em imagem estática e animada) e escrevê-las (arquivo `nossa/modificacoes.md` do CT novo): o que muda — QUEM, ONDE (outro cenário/superfície), DESIGN (composição, ângulo) e FORMATO (imagem↔carrossel↔vídeo). **QUEM = o elenco do produto+idioma (`ATIVOS.md` § 7):** a variação mantém expert/UGC/voz; trocar pessoa só com autorização da pessoa e registro de novo membro do elenco — nunca pessoa de outro produto, nem no mesmo idioma. O que NÃO muda: produto, copy, cores, páginas/material da arte.
3. **Só então escrever o prompt:** anexa o criativo validado e o prompt fala SÓ das mudanças de composição («mantenha tudo como está; mude apenas X, Y, Z»). **Não reanexar páginas, capa ou elementos e não redescrevê-los:** eles já estão na imagem anexada. (Erro real 13/11: reanexar as páginas e redescrever os elementos fez o GPT redesenhar as páginas e trocar texto, ex. «Mi deseo» → «Mi dono».)
4. Margem de segurança no prompt (topo/base com fundo), 4:5 → medir e escalar/cortar a 1080×1350; peça animada: a variação é aplicada na **peça completa** e a **base da animação** é essa variação **sem botão, sem seta e sem valor** (só esses entram por código — headline/nota/selo ficam parados).
5. Conferir o texto das páginas em crop contra o validado; registrar em `ATIVOS.md` §4 «modelada de» = o CT validado.
6. Entregar a peça pronta (a pessoa pede ajustes depois); variação entra em campanha nova, nunca duplica a que roda.

## Replicar a variação em outro mercado (AR → FR) — método da TRIPLA (regra de 13/11/2026)
Não anexar páginas soltas nem a peça AR sozinha (o texto/tema do AR vaza para as páginas FR). Fazer assim, por peça:
1. Achar o **mesmo criativo original no mercado de destino** (FR CTV 6 / 9 / 5 originais).
2. Anexar **3 imagens, nesta ordem:** (1) original do FR, (2) original do AR, (3) variação nova do AR. Peça animada: as três **COMPLETAS** (headline, nota, selo e botão na arte) — o botão/seta saem só depois, na base da animação; para os meses, a (1) é a página real do mês.
3. Prompt (fixo, `ctv-modelar`/`_ferramentas/gerar-tripla.sh` do FR): «aplique em (1) exatamente as mesmas mudanças que transformaram (2) em (3); mantenha de (1) o produto, as páginas com TODO o texto francês, a pessoa do elenco FR do produto (1) e o título de (1); não copie texto, página nem rosto de (2) e (3)». A pessoa é sempre a do elenco do produto no idioma de destino (`ATIVOS.md` § 7), nunca a de outro produto. Sem reanexar páginas.
4. Conferir título/tema de cada página contra o arquivo real FR; depois animar com a camada de código no idioma do mercado.

## Páginas de referência: da pasta OFICIAL e com o mês conferido (erro real 16/11/2026)
Erro: os arquivos `cal-mars.jpg`, `agenda-mai.jpg` e `agenda-aout.jpg`, copiados de uma pasta de trabalho antiga, eram na verdade Février, Avril e Juillet. O GPT recebeu páginas de um mês e um prompt dizendo outro; saiu conteúdo misturado e inventado (Março com tema de outro mês). O nome do arquivo não prova o conteúdo.
Regras: (1) página de referência vem SEMPRE da pasta oficial do produto (`produto/ENTREGA/paginas/NN-…`, conforme `ATIVOS.md` § 1), nunca de cópia de trabalho; (2) antes de anexar, abrir uma montagem das páginas e **ler o título do mês de cada uma**, igual ao que o prompt diz; (3) se o prompt cita o mês, o mês no arquivo tem que ser o mesmo; (4) conferir o resultado contra a página oficial no recorte do título e do tema.
