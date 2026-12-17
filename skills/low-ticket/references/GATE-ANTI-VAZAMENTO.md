# 🔒 GATE ANTI-VAZAMENTO — vale para TODA skill, template e pacote

Este kit é **modelo reutilizável e compartilhável**. Nada de oferta real, de pessoa real ou de material de terceiro
entra numa skill, num template ou num pacote público. Esta regra vale para o agente que **cria ou edita** skill e para
o agente que **usa** a skill dentro de uma oferta.

## 1. O que NUNCA entra (nem como "só um exemplo")

| Tipo | Exemplos do que é proibido |
|---|---|
| **Imagem** | capa, mockup de produto, story, print de página de vendas / checkout / área de membros, banner, foto de produto, depoimento ou comentário em imagem, foto ou print com rosto de pessoa, print de anúncio ou de vídeo de terceiros, captura de tela de painel ou de ferramenta com dado real |
| **Nome** | nome de oferta, produto, marca, empresa, canal, expert, mentor, criador de curso, concorrente, cliente ou aluna |
| **Número** | preço, vendas, métrica, ROAS, CPA, faturamento de uma oferta real |
| **Texto** | copy de página, roteiro, anúncio, depoimento, e-book ou módulo de uma oferta real |
| **Identificador** | domínio, subdomínio, conta, pixel, ID de campanha ou de pedido, webhook, e-mail, telefone, CNPJ/CPF, caminho de pasta da máquina |
| **Credencial** | chave, token, senha, segredo, cookie, sessão |

Dúvida se algo é "de oferta real"? **É.** Não entra.

## 2. Como escrever exemplo sem vazar

Use sempre marcadores neutros:

- ofertas: `Oferta Exemplo`, `Oferta Exemplo B`, `Oferta Exemplo C`…
- tema da oferta: `nicho` (ou `nicho-h` para um segundo nicho no mesmo texto)
- pessoas que ensinam um método: `Mentor`
- domínio / conta / pasta: `<seu-dominio>`, `<sua-conta>`, `<pasta-do-projeto>`
- e-mail de teste: `teste-demo@teste.com`

O exemplo ensina a **estrutura** (o que aparece, em que ordem, por quê), nunca o **conteúdo** de uma oferta de verdade.

## 3. Onde a skill pediria uma IMAGEM DE REFERÊNCIA

Imagem de oferta real **nunca** viaja dentro de skill, template ou pacote. Onde um passo diz "use como referência a
imagem X", o agente resolve assim, nesta ordem:

1. **A pessoa anexa a referência dela nesta sessão** (print de um criativo de mercado que ela mesma capturou para
   estudo, foto do produto dela, referência de estilo). Ela fica **na pasta da oferta da pessoa**, nunca em `skills/`.
2. **Imagem gerada nova**, sem marca, sem nome, sem rosto de pessoa real, sem texto de oferta.
3. **A descrição escrita da referência**, em `references/REFERENCIAS-VISUAIS.md` (o que a imagem mostrava, por que
   servia, o que trazer no lugar). O agente descreve para a pessoa o que ela precisa trazer e **pergunta**, em vez
   de inventar ou de buscar em outra oferta.

Proibido: copiar imagem de outra oferta para "servir de exemplo"; colar print de anúncio ou de vídeo de terceiros no
pacote; deixar um arquivo de imagem em `skills/` que não esteja na lista de imagens genéricas aprovadas.

## 4. Antes de gravar em skill, template ou pacote

1. Releia o que vai gravar com a tabela da seção 1 na mão.
2. Troque todo nome real por marcador (seção 2).
3. Se o passo precisa de imagem de referência, escreva a **descrição** (seção 3), não o arquivo.
4. Anexo, print e arquivo da pessoa ficam **só** na pasta da oferta dela.

## 5. Checklist de saída (antes de publicar um pacote)

- [ ] Texto: nenhum termo da lista de proibidos sobrou (nome de oferta, mentor, marca, conta, domínio).
- [ ] Imagens: **só** as que estão na lista de imagens genéricas aprovadas (comparação por hash). Imagem nova = barrada.
- [ ] Imagens revisadas olhando de verdade (folha de contato): sem rosto, sem nome, sem texto de oferta.
- [ ] Credenciais: varredura sem achado.
- [ ] Referências quebradas: nenhum passo aponta para arquivo que não veio; todo ponto sem imagem aponta para a
      descrição em `REFERENCIAS-VISUAIS.md`.
- [ ] Na dúvida, **não publica**.

## 6. Se o gate barrar

Não contorne. Troque o nome por marcador, apague a imagem e escreva a descrição, ou tire o arquivo do pacote.
Para liberar uma imagem genérica nova (selo, ícone, placeholder): gere sem marca, olhe a imagem, e só então
registre o hash dela na lista de aprovadas.
