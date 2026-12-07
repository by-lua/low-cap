---
name: pedir-openbot-campanha
description: Escreve o texto pronto para a pessoa colar no OpenBot subir uma campanha no Meta Ads (BidCap, normal ou qualquer outra) já com todas as regras fixas da casa — rascunho sem publicar, URL com código do Trackeador, otimizações de anúncio desligadas, otimização de destino desligada, declaração UE, lance, orçamento, país, público e posicionamentos. Use quando a pessoa disser "me dá o texto pro openbot", "pede pro openbot subir a campanha", "instruções pro bot subir", "prompt pro openbot", "/pedir-openbot-campanha <oferta>".
---

# pedir-openbot-campanha — texto pronto para o OpenBot subir campanha

A pessoa só fala o essencial (oferta, país, orçamento, lance, conta, link). **As regras fixas o agente já sabe e escreve sozinho**; ela não precisa repetir otimização de anúncio, UTM etc. Saída = um bloco de texto para colar no OpenBot.

## Antes de escrever (ler, não perguntar)
1. `_memoria/INSTRUCOES-SUBIR-BID-OPENBOT.md` — as ordens fixas (campanha existente × nova, UTM, otimizações, destino, anunciante/pagador) e o padrão de conjunto. **Quem é o anunciante/pagador, ids de conta, página e pixel moram só nesse arquivo e em `_memoria/contas-e-codigos.md` e `<oferta>/BIDCAP.md`; esta skill nunca grava esses dados.**
2. `<pasta da oferta>/CLAUDE.md` e `STATUS.md` — país, idioma, moeda, link da página, onde ficam os criativos (`criativos/CTV-<nn>…/anuncio.md`).
3. Skill `subir-campanha` (o que o rascunho leva) e, se for BidCap, skill `bidcap` (configuração padrão).

## O que a pessoa informa (o resto sai dos arquivos)
Tipo da campanha · nome (padrão `[BID] [dd/mm] SIGLA-PAÍS`) · país · orçamento · lance · conta de anúncios · link da página. Faltou algo que existe nos arquivos (página, pixel, instagram): buscar lá. **Dúvida de verdade (dado que não está em arquivo nenhum, ou duas leituras possíveis do pedido) = PERGUNTAR À PESSOA ANTES de escrever o texto final** (AskUserQuestion, uma pergunta, com a sugestão como 1ª opção). Nunca chutar id, valor ou país.

## Entendimento de voz (a pessoa dita)
A transcrição erra termos. Mapa: «recap/recape/bidcap» = **BidCap** · «ABM/BM» = **portfólio empresarial** · «ADV/Advantage» = **Advantage+** · «traqueador» = **Trackeador** · «a nível de anúncio» = otimizações **do anúncio** · «ativa uma opção de otimizar destino» = **otimização de destino** do link. Na dúvida, escolher pelo nome da campanha e dizer a suposição em uma linha.

## Regras fixas que SEMPRE entram no texto (a pessoa não precisa pedir)
1. **SEMPRE sobe em RASCUNHO (regra de 07/12/2026). Nunca publicar nem ativar**; publicar só com ordem escrita da pessoa. **Dúvida de qualquer tipo = o bot PARA e PERGUNTA antes de criar/mudar qualquer coisa** (escolha de conta, campanha, valor, texto, mídia); nunca decide sozinho. Esta ordem vai escrita, literal, em todo texto que a skill produz.
2. **Campanha existente × nova:** se o nome dado já tem data no padrão e a pessoa disse que é nova, criar nova; se for remessa em campanha que já está na conta, subir nela e **não duplicar** (1 BidCap por conta).
3. **Rastreamento de URL em TODOS os anúncios:** `utm_source=facebook&utm_medium=cpc&utm_campaign={{campaign.id}}&utm_content={{adset.id}}&utm_term={{ad.id}}`, e o link sem UTM fixa.
4. **Desligar TODAS as otimizações a nível de anúncio:** melhorias de criativo / Advantage+ criativo, melhorias de texto e títulos por IA, música, efeitos visuais, vários anunciantes, otimização de link, qualquer «Otimizações».
5. **Desligar a «otimização de destino»** que aparece ao colocar o link; fica só o link e o botão «Saiba mais» (`LEARN_MORE`).
6. **Declaração UE** (país da UE): anunciante e pagador conforme `_memoria/INSTRUCOES-SUBIR-BID-OPENBOT.md`, nos dois campos, em todos os conjuntos.
7. **Texto do anúncio vem do `anuncio.md` da pasta de cada criativo**; o bot não inventa texto.
8. **Conferência final:** reler cada anúncio (texto, link, parâmetros, lance, otimizações), porque o Ads Manager religa opções sozinho e pode trazer até 5 títulos de IA: desmarcar.
9. **BidCap:** `LOWEST_COST_WITH_BID_CAP`, `bid_amount` em CADA conjunto, orçamento CBO na campanha; 1 conjunto = 1 ângulo (~5 vídeos). Público Advantage+ aberto, só o país pedido, posicionamentos Advantage+, atribuição 7d clique / 1d view / 1d vídeo, pixel + `PURCHASE`. Padrões em `_skills/bidcap/references/CONFIG-PADRAO.md`.
10. **Mídia:** por padrão o bot cria **sem mídia** (a pessoa põe os vídeos), como na skill `subir-campanha`; se ela pedir com mídia, dizer qual pasta.
11. **Dúvida = perguntar:** o texto termina com «Se tiver QUALQUER dúvida (conta, valor, texto, mídia, opção do Ads Manager que não está aqui), pare e pergunte à pessoa antes de continuar. Nunca assuma.»
12. **Fim do texto:** pedir resumo com nome e id da campanha, conjuntos criados e pendências.

## Modelo do texto (preencher os `<…>`; tirar o que não se aplica)
O texto leva **só a tarefa**: sem «abra a skill…», sem «leia o RECIBO/INDICE» (regra de 07/12/2026). O bot recebe os dados prontos; quem leu os arquivos foi o agente que escreveu.
```
TAREFA: montar no RASCUNHO do Meta Ads uma campanha <tipo> da oferta <nome> (<país>). SEMPRE em rascunho: não publicar, não ativar nada. Deixar tudo pronto; a pessoa <põe os vídeos e> publica. Qualquer dúvida: PARE e PERGUNTE à pessoa antes de continuar, nunca assuma.

CONTA DE ANÚNCIOS: <portfólio>, conta «<nome>», id <id> (moeda <moeda>). Não usar nenhuma outra.
CAMPANHA (<NOVA|EXISTENTE: id>): nome exato <nome> · objetivo Vendas, pixel <id> + PURCHASE · CBO <valor>/dia · LOWEST_COST_WITH_BID_CAP · lance máximo <valor> em CADA conjunto.
CONJUNTOS: somente <país> · público Advantage+ aberto · posicionamentos Advantage+ · atribuição 7d clique/1d view/1d vídeo · 1 conjunto = 1 ângulo (~5 vídeos): <lista de conjuntos/CTVs>.
ANÚNCIOS (todos): link <url> · botão «Saiba mais» · texto/título/descrição do anuncio.md de cada pasta · Parâmetros de URL exatamente: <UTM com macros>.
OTIMIZAÇÕES: (1) desligar TODAS as de anúncio (<lista>); (2) desligar a «otimização de destino» do link; só link + «Saiba mais».
DECLARAÇÃO UE: anunciante e pagador = <conforme _memoria>, nos dois campos, em todos os conjuntos.
DEPOIS: reler cada anúncio (texto, link, parâmetros, lance, otimizações; desmarcar títulos de IA que voltarem). Tudo em rascunho. Se tiver QUALQUER dúvida, pergunte antes. Devolver resumo: nome e id da campanha, conjuntos criados, pendências.
```

## Entrega
Mostrar o bloco pronto, depois **uma linha** com as suposições (ex.: «recap = BidCap»). Pendência real = já foi perguntada antes (regra da dúvida), não sobra para o fim. Sem explicação do que cada regra faz. Não executar o upload: quem sobe é o OpenBot.

## A skill aprende a cada uso
Regra nova da pessoa sobre o pedido ao OpenBot entra aqui (e em `_memoria/INSTRUCOES-SUBIR-BID-OPENBOT.md` se for dado da casa), substituindo a antiga, sem duplicar e sem dado de conta/empresa. Dizer no fecho, em uma linha, o que aprendeu (ou que não houve novidade).
