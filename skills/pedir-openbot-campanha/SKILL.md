---
name: pedir-openbot-campanha
description: Escreve o texto pronto para a pessoa colar no OpenBot subir uma campanha no Meta Ads (BidCap, normal ou qualquer outra) já com todas as regras fixas da casa — rascunho sem publicar, URL com código do Trackeador, otimizações de anúncio desligadas, otimização de destino desligada, declaração UE, lance, orçamento, país, público e posicionamentos. Use quando a pessoa disser "me dá o texto pro openbot", "pede pro openbot subir a campanha", "instruções pro bot subir", "prompt pro openbot", "/pedir-openbot-campanha <oferta>".
---

# pedir-openbot-campanha — texto pronto para o OpenBot subir campanha

A pessoa só fala o essencial (oferta, país, orçamento, lance, conta, link). **As regras fixas o agente já sabe e escreve sozinho**; ela não precisa repetir otimização de anúncio, UTM etc. Saída = um ARQUIVO com o texto completo + uma mensagem curta para a Lua colar no OpenBot (ver «Entrega»).

## Antes de escrever (ler, não perguntar)
1. `_memoria/INSTRUCOES-SUBIR-BID-OPENBOT.md` — as ordens fixas (campanha existente × nova, UTM, otimizações, destino, anunciante/pagador) e o padrão de conjunto. **Quem é o anunciante/pagador, ids de conta, página e pixel moram só nesse arquivo e em `_memoria/contas-e-codigos.md` e `<oferta>/BIDCAP.md`; esta skill nunca grava esses dados.**
2. `<pasta da oferta>/CLAUDE.md` e `STATUS.md` — país, idioma, moeda, link da página, onde ficam os criativos (`criativos/CTV-<nn>…/anuncio.md`).
3. Se for BidCap, skill `bidcap` (configuração padrão). Instagram: o mesmo dos anúncios que já estão na campanha; se a página não tem Instagram, «usar a página».

## O que a pessoa informa (o resto sai dos arquivos)
Tipo da campanha · nome (padrão `[BID] [dd/mm] SIGLA-PAÍS`) · país · orçamento · lance · conta de anúncios · link da página. Faltou algo que existe nos arquivos (página, pixel, instagram): buscar lá. **Dúvida de verdade (dado que não está em arquivo nenhum, ou duas leituras possíveis do pedido) = PERGUNTAR À PESSOA ANTES de escrever o texto final** (AskUserQuestion, uma pergunta, com a sugestão como 1ª opção). Nunca chutar id, valor ou país.

## Entendimento de voz (a pessoa dita)
A transcrição erra termos. Mapa: «recap/recape/bidcap» = **BidCap** · «ABM/BM» = **portfólio empresarial** · «ADV/Advantage» = **Advantage+** · «traqueador» = **Trackeador** · «a nível de anúncio» = otimizações **do anúncio** · «ativa uma opção de otimizar destino» = **otimização de destino** do link. Na dúvida, escolher pelo nome da campanha e dizer a suposição em uma linha.

**🛑 GATE OPENBOT: TODA LEVA QUE VAI SUBIR TERMINA COM O ARQUIVO PARA O OPENBOT (Lua, 12/12/2026: «agora quem está subindo as campanhas é o OpenBot»).** Leva de criativos pronta para subir (BidCap, normal, teste 1-3-9 ou qualquer campanha) NÃO está entregue sem o arquivo `OFERTAS|LOW-<ORGANIZAÇÃO>-NOVA/<slug>/trabalho/trafego-<data>/SUBIR-OPENBOT-<data>.md`, que o agente grava e entrega à Lua só como mensagem curta («Leia as instruções do arquivo <caminho absoluto completo> e siga-as») para colar no OpenBot (receita e regras: skill `pedir-openbot-campanha`). O arquivo leva TUDO para montar a campanha por completo: (1) tipo e nome da campanha e dos conjuntos, data/hora de início (ex.: «segunda 14/12 00:01») e onda; (2) conta de anúncios, página do Facebook, perfil do Instagram, pixel/dataset; (3) país(es), idioma, segmentação/público e posicionamentos; (4) as travas fixas: **rascunho, nunca publicar**, otimizações de criativo/anúncio DESLIGADAS, otimização de destino DESLIGADA, declaração UE, UTM e **código do Trackeador** na URL; (5) **link de destino de cada conjunto** (a página do ângulo, de `PAGINAS-POR-ANGULO.md`); (6) **caminho absoluto exato de cada vídeo e do `anuncio.md`** de cada CTV, conjunto por conjunto, com texto principal, título e descrição; (7) se é BidCap: em qual campanha BidCap atual os conjuntos novos entram (nome e id da campanha que está rodando) e o **lance (bid cap)** de cada conjunto novo, que é o lance do conjunto de referência (a Lua olha no Ads Manager; o agente pergunta, nunca chuta); orçamento. **Dúvida de verdade (conta, página, Instagram, público, lance, campanha de destino, data) = o agente pergunta à Lua ANTES de gravar o arquivo (AskUserQuestion, uma pergunta, sugestão como 1ª opção), nunca assume e nunca deixa lacuna para o bot descobrir.** O agente nunca cria nem publica nada no Meta (regra da BidCap): o arquivo é o pedido; o OpenBot sobe como rascunho. Registrar a leva em `USO-CRIATIVOS.md` como «pedido ao OpenBot em <data>» só depois que a Lua disser que mandou.

**Saída = ARQUIVO + mensagem curta (Lua, 13/12/2026):** gravar o texto completo em `SUBIR-OPENBOT-<data>.md` (pasta da oferta, `trabalho/trafego-<data>/`) e entregar à Lua só isto, pronto para colar no OpenBot: «Leia as instruções do arquivo `<caminho absoluto completo do arquivo>` e siga-as.» O bot lê o arquivo direto (economiza token); o texto do arquivo não se repete no chat.

## Regras fixas que SEMPRE entram no texto (a pessoa não precisa pedir)
1. **SEMPRE sobe em RASCUNHO (regra de 07/12/2026). Nunca publicar nem ativar**; publicar só com ordem escrita da pessoa. **Dúvida de qualquer tipo = o bot PARA e PERGUNTA antes de criar/mudar qualquer coisa** (escolha de conta, campanha, valor, texto, mídia); nunca decide sozinho. Esta ordem vai escrita, literal, em todo texto que a skill produz.
2. **Campanha existente × nova:** se o nome dado já tem data no padrão e a pessoa disse que é nova, criar nova; se for remessa em campanha que já está na conta, subir nela e **não duplicar** (1 BidCap por conta).
3. **Rastreamento de URL em TODOS os anúncios:** `utm_source=facebook&utm_medium=cpc&utm_campaign={{campaign.id}}&utm_content={{adset.id}}&utm_term={{ad.id}}`, e o link sem UTM fixa.
4. **Desligar TODAS as otimizações a nível de anúncio:** melhorias de criativo / Advantage+ criativo, melhorias de texto e títulos por IA, música, efeitos visuais, **detalhes da loja de aplicativos** (regra de 13/12/2026: desligar sempre), vários anunciantes, otimização de link, qualquer «Otimizações».
5. **Desligar a «otimização de destino»** que aparece ao colocar o link; fica só o link e o botão «Saiba mais» (`LEARN_MORE`).
6. **Declaração UE** (país da UE): anunciante e pagador conforme `_memoria/INSTRUCOES-SUBIR-BID-OPENBOT.md`, nos dois campos, em todos os conjuntos.
7. **Texto do anúncio vem do `anuncio.md` da pasta de cada criativo**; o bot não inventa texto.
8. **Conferência final:** reler cada anúncio (texto, link, parâmetros, lance, otimizações), porque o Ads Manager religa opções sozinho e pode trazer até 5 títulos de IA: desmarcar.
9. **BidCap:** `LOWEST_COST_WITH_BID_CAP`, `bid_amount` em CADA conjunto, orçamento CBO na campanha; 1 conjunto = 1 ângulo (~5 vídeos). Público Advantage+ aberto, só o país pedido, posicionamentos Advantage+, pixel + `PURCHASE`. Padrões em `_skills/bidcap/references/CONFIG-PADRAO.md`.
10. **Mídia (regra de 10/12/2026): SEMPRE COM MÍDIA.** O bot anexa o vídeo de cada anúncio, e o texto traz o **caminho absoluto exato do arquivo** (`<pasta absoluta>/CTV<nn>-<id>-v<n>.mp4` e `<pasta absoluta>/anuncio.md`) de cada CTV, escrito por inteiro em cada linha, nunca só «pasta base + relativo». Arquivo que não existe no disco não vai na lista.
    **Atribuição = padrão do Meta (regra de 10/12/2026): não escrever atribuição no texto nem tocar nela.**
11. **Dúvida = perguntar:** o texto termina com «Se tiver QUALQUER dúvida (conta, valor, texto, mídia, opção do Ads Manager que não está aqui), pare e pergunte à pessoa antes de continuar. Nunca assuma.»
12. **Fim do texto:** pedir resumo com nome e id da campanha, conjuntos criados e pendências.

## Modelo do texto (preencher os `<…>`; tirar o que não se aplica)
O texto leva **só a tarefa e os ativos**: sem «abra a skill…», sem «leia o RECIBO/INDICE», sem mandar o bot ler arquivo de contexto (regra de 07/12/2026). O bot recebe tudo pronto; quem leu os arquivos foi o agente que escreveu.

**Estrutura e ativos (a parte que a pessoa quer clara):**
- **Nome da campanha de TESTE por ângulo (Lua, 13/12/2026) = `[dd/mm] <SIGLA da oferta> - <ÂNGULO> [<estrutura>]`**, com a estrutura no fim: `[1-1-5]` ou `[1-3-9]` (ex.: `[14/12] <SIGLA> - CT1 [1-1-5]`; uma campanha por ângulo; a sigla vem do `CLAUDE.md` da oferta). Nunca a estrutura no começo nem `[1-1-5] [dd/mm] …`. BidCap segue o padrão próprio `[BID] [dd/mm] <SIGLA>`.
- **Nome do conjunto = LETRA - ÂNGULO - dd/mm** (ex.: `A - PESSOA-PROVA - 08/12`). Letras e ângulos vêm do plano de BidCap da oferta (`criativos/PLANO-BIDCAP-*.md` ou `BIDCAP.md`); a data é a da campanha. Anúncio = «CTV <nn>».
- **Para cada conjunto, listar um por um os ativos que sobem:** número do CTV, **caminho absoluto do vídeo final** (`<pasta do CTV>/CTV<nn>-<idioma>-v<n>.mp4`) e da ficha de texto (`anuncio.md` da mesma pasta). Conferir no disco que o arquivo existe; o que não existe vai numa linha «AINDA SEM VÍDEO (não subir): …».
- **Antes de listar, conferir cada CTV:** (a) o vídeo final existe no disco; (b) o `anuncio.md` tem a seção «Texto do anúncio»; (c) o `anuncio.md` diz «EM TESTE / aguarda aprovação» ou a pessoa aprovou? Pendente de aprovação vai na linha de aviso para a pessoa decidir **antes** de colar, não entra calada.
- **Conjunto com menos de 5 vídeos** (regra da casa: ~5, mín. 5): avisar a pessoa em uma linha, com os CTVs que faltam; não completar com criativo de outro ângulo.
- Sobe **com mídia**: o bot anexa cada vídeo pelo caminho absoluto da lista (regra 10).

```
TAREFA: montar no RASCUNHO do Meta Ads uma campanha <tipo> da oferta <nome> (<país>). SEMPRE em rascunho: não publicar nem ativar nada. Qualquer dúvida: PARE e PERGUNTE à pessoa antes de continuar, nunca assuma.

CONTA DE ANÚNCIOS: <portfólio>, conta «<nome>», id <id> (moeda <moeda>). Não usar outra.
CAMPANHA (<NOVA|EXISTENTE: id>): nome exato <nome> · Vendas, pixel <id> + PURCHASE · CBO <valor>/dia · LOWEST_COST_WITH_BID_CAP · lance máximo <valor> em CADA conjunto.
PÁGINA DO FACEBOOK / INSTAGRAM: <…>
CONFIGURAÇÃO DE CADA CONJUNTO (conferir um por um): pixel <id> + evento PURCHASE · localização: somente <países> · idioma <idioma> (oferta em francês: «Francês (Todos)», pessoa 13/12/2026; nunca só uma variante) · público Advantage+ aberto · posicionamentos Advantage+ · LOWEST_COST_WITH_BID_CAP, lance máximo <valor> · início <data hora>.
LINK DE CADA ANÚNCIO: escrito na linha de cada CTV (pode haver um link por anúncio); o bot usa exatamente o da linha e confere no fim.
ANÚNCIOS (todos): botão «Saiba mais» · texto principal, título e descrição da seção «Texto do anúncio» do anuncio.md do próprio CTV · CÓDIGO DO TRACKEADOR, obrigatório em TODO anúncio: campo «Parâmetros de URL» (url_tags) = <UTM com macros>, copiado tal qual; o link vai limpo, sem UTM fixa.
OTIMIZAÇÕES (em CADA anúncio, depois de colar o link): (1) desligar TODAS as de anúncio (<lista>), inclusive títulos/textos de IA e os «detalhes da loja de aplicativos»; (2) desligar TAMBÉM a «otimização de destino» que aparece ao colocar o link. Fica só o link, «Saiba mais» e os parâmetros de URL. Reabrir cada anúncio no fim: o Ads Manager religa sozinho.
DECLARAÇÃO UE: anunciante e pagador = <conforme _memoria>, nos dois campos, em todos os conjuntos.

O QUE SOBE (COM MÍDIA: anexar o vídeo de cada anúncio; caminhos absolutos exatos):
Conjunto «<LETRA> - <ÂNGULO> - <dd/mm>»
  CTV <nn> → vídeo: <caminho absoluto completo>/CTV<nn>-<id>-v1.mp4
            texto: <caminho absoluto completo>/anuncio.md
            link: <URL deste anúncio, da seção «Página do ângulo» do anuncio.md>
  …
AINDA SEM VÍDEO (não subir): <CTV, motivo>

DEPOIS: reler cada anúncio (texto, link, parâmetros, lance, otimizações; desmarcar títulos de IA que voltarem). Devolver resumo: nome e id da campanha, conjuntos e anúncios criados, o que ficou de fora.
```

## Lance (regra de 10/12/2026)
Se a pessoa não ditou o lance, ele é o lance (bid cap) configurado nos conjuntos que já rodam e vendem em volume mantendo o CPA: seguir `_skills/bidcap/SKILL.md` § 4 (script `lance-por-conjunto.py` + ler o lance desses conjuntos no Meta). Dizer à pessoa qual é o conjunto de referência (nome e id) e pedir o lance dele: ela olha no Ads Manager e responde. Até ela responder, o bloco leva `[LANCE = o do conjunto <nome>]` no lugar do número. Nunca copiar lance de memória ou de rascunho antigo.

## Entrega
Entregar a mensagem curta com o caminho absoluto completo do arquivo (não colar o bloco inteiro no chat), depois **uma linha** com as suposições (ex.: «recap = BidCap»). Pendência real = já foi perguntada antes (regra da dúvida), não sobra para o fim. Sem explicação do que cada regra faz. Não executar o upload: quem sobe é o OpenBot.

## Limites e fatos já vistos
- O agente **não consegue enviar** ao OpenBot (app separado, sem CLI/API/ferramenta; o Clock do Overclock é outra coisa). A saída é sempre o arquivo + a mensagem curta com o caminho para a pessoa colar. Não oferecer «mando direto».
- Remessa de uma oferta espelho (ex.: PT espelha ES/FR): a composição dos conjuntos (A, B, C, D, F, G; E das animadas fora pela regra «só vídeo») vem do plano de BidCap da oferta-mãe, trocando só o idioma e as pastas.
- Pixel, página do Facebook e Instagram da oferta nova, quando não estão em arquivo nenhum, entram como `[PREENCHER]` no bloco **e** são perguntados à pessoa na mesma resposta (uma pergunta só).
- Moeda da conta ≠ moeda da oferta (ex.: conta em USD, oferta em euro): o orçamento e o lance ficam na moeda da conta, como a pessoa ditou.

## Texto do bot tem de ser autossuficiente (regra de 13/12/2026)
O bot não adivinha. O bloco traz, escritos: pixel e evento, localização, idioma, público, posicionamentos, lance e início **por conjunto**; o **link de cada anúncio** na linha do CTV; o **código do Trackeador** (url_tags com as macros) como ordem expressa para todo anúncio; e as duas famílias de otimização a desligar (anúncio inteiro + «otimização de destino») em cada anúncio. Frase tipo «o mesmo dos conjuntos que já estão» ou «ver arquivo» não vale: escrever o valor.

## A skill aprende a cada uso
Regra nova da pessoa sobre o pedido ao OpenBot entra aqui (e em `_memoria/INSTRUCOES-SUBIR-BID-OPENBOT.md` se for dado da casa), substituindo a antiga, sem duplicar e sem dado de conta/empresa. Dizer no fecho, em uma linha, o que aprendeu (ou que não houve novidade).

## Link do anúncio = página do ângulo (regra de 10/12/2026)
No bloco para o OpenBot, o link de cada anúncio vem da seção `## Página do ângulo` do `anuncio.md` do CTV (registro em `<oferta>/PAGINAS-POR-ANGULO.md`), não da página principal. Anúncios de ângulos diferentes levam links diferentes: escrever a URL por anúncio ou por conjunto. Falta a seção ou a página não está no ar = perguntar à pessoa antes de escrever o texto.
