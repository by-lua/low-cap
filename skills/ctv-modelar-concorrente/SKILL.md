---
name: ctv-modelar-concorrente
description: Modela criativos de concorrente (ou de oferta vizinha) pra nossa oferta no sistema LOW-TICKET — transcreve os vídeos, identifica o formato (POV, demonstração, expert, UGC…), entende por que converte e refaz trocando só a oferta. Também analisa criativos que a pessoa trouxer. Use para "modela os criativos dele", "transcreve os vídeos do anunciante", "olha esse anúncio e faz o nosso".
---

<!-- gate-anti-vazamento -->
> **🔒 GATE ANTI-VAZAMENTO (obrigatório, vale antes de qualquer passo desta skill).** Esta skill é **modelo** reutilizável e compartilhável: nada de oferta real entra nela nem sai dela para um pacote público. Isso inclui **imagem** (capa, mockup, story, print de página ou de checkout, foto de produto, depoimento, rosto de pessoa real, print de anúncio ou de vídeo de terceiros), **nome** (oferta, produto, marca, expert, mentor, concorrente, cliente), **preço, copy, domínio, conta e ID**. Em exemplo, use `Oferta Exemplo`, `nicho`, `Mentor`.
> **Onde esta skill pedir uma imagem de REFERÊNCIA:** use só (1) a que a **pessoa anexar nesta sessão** (fica na pasta da oferta dela, nunca em `skills/`), (2) uma **imagem gerada nova**, sem marca, sem nome e sem rosto real, ou (3) a **descrição escrita** em `low-ticket/references/REFERENCIAS-VISUAIS.md`: descreva à pessoa o que ela precisa trazer e **pergunte**, em vez de inventar ou de buscar em outra oferta. Se um passo citar um arquivo de imagem que não existe aqui, ele pertence a uma oferta real e foi retirado de propósito.
> Regra completa e checklist de saída: `low-ticket/references/GATE-ANTI-VAZAMENTO.md`.

# ctv-modelar-concorrente — ideias a partir de criativo dos outros

> **Regra (09/11/2026) — adaptar = refazer cena a cena com o NOSSO material:** cada cena/take do original vira referência de composição e é refeita com o nosso produto oficial do mercado (ATIVOS.md) e texto no idioma do mercado; vídeo = imagem do take no GPT → clipe no Flow com o mesmo movimento; fala, legenda e anuncio.md adaptados; pessoa = elenco do produto+idioma de destino (`ATIVOS.md` § 7) — se ainda não existir, criar e registrar; nunca puxar pessoa/expert/voz de outro produto. Nunca reaproveitar cena com produto/texto de outro idioma ou oferta. Texto completo: skill `criativo` § 3.

**Entrada:** link da Biblioteca do anunciante (o original ou uma oferta vizinha — ex.: atividades pra idosos →
nossa de Alzheimer), ou vídeos/imagens que a pessoa mandou. `OFERTA.md` da nossa oferta.
**Saída:** seção "Do concorrente" em `criativos/IDEIAS-<AAAA-MM-DD>.md`.

## Passos
0. **Fontes de concorrente:** o original (Modelador) + os anunciantes **validados** da `pesquisa/VALIDACAO-*.md`
   (diretos e ofertas vizinhas, achados pelos termos PT/ES/EN).
1. **Já tem análise?** `criativos_analise` do `modelador-*.json` cobre os criativos do original — partir dela.
2. **Baixar** os vídeos/imagens em `~/Documentos/TRAMPO/midia/CRIATIVOS-CONCORRENTES/<SLUG>-<assunto>/`
   (mídia de terceiro fora da pasta sincronizada) + symlink em `pesquisa/referencia/`. Material da pessoa: salvar
   cru em `pesquisa/da-pessoa/` primeiro.
3. **Transcrever** cada vídeo: `yt-transcricao` (YouTube) ou whisper local (`watch` faz frames + transcrição).
4. **Por criativo, uma linha:** link · dias no ar · formato (catálogo `ctv-formatos`) · gancho literal ·
   desenvolvimento (mecanismo) · prova · CTA · cena (quem aparece, o que faz, gesto, cenário) · por que converte.
5. **Nossa versão:** mesmo formato e estrutura, trocando só a oferta (nosso produto, público e dor da `OFERTA.md`),
   no idioma do nosso mercado. Oferta muito parecida → modelagem quase 1 pra 1 da estrutura.
6. Imagem que a pessoa trouxe pra modelar: anexar a referência no GPT e refazer pra nossa oferta (mecânica:
   `biblioteca-de-formatos` se o método Escalados estiver ativo; senão `criativo`).

As ideias seguem pra `ctv-estudo-leva`.


## Modelar um anunciante INTEIRO (rotina validada em 12/11/2026)
1. **Catalogar** a página do anunciante na Biblioteca (perfil `adslib` aberto na página dele): `python3 scripts/biblioteca.py catalogo --session adslib --cdp 9232 --out "<midia>/CRIATIVOS-CONCORRENTES/<SLUG>"` → `CATALOGO.tsv` com id, dias no ar, nº de anúncios que usam o mesmo criativo, duração e gancho. O mesmo criativo aparece em várias páginas/ids: agrupar.
2. **Agrupar em famílias** por formato/ângulo (depoimento UGC só mãos, ensino com colagem, expert no estúdio, história ilustrada…), anotando dias no ar e volume (os de mais dias e mais anúncios usando são os campeões).
3. **Baixar e transcrever** cada um que a pessoa escolher: `biblioteca.py baixar --out … ID…` e `biblioteca.py transcrever --out … ID…` (Groq; idioma `--lang`). Ver 12-16 frames de cada (ffmpeg `fps=1/6`, saída PNG — JPG falha em YUV não padrão) para saber: quem aparece (rosto ou só mãos), gênero da voz, cenário, o que segura, tipos de cena, onde entra o CTA.
4. **Tabela por criativo** (`FONTES-<data>.md`): id · dias · duração · quem fala · gancho PT→idioma-alvo · estrutura em 6-8 passos · o que o original promete que o nosso produto NÃO tem (cortar). Mapear cada peça nossa a UM original; a pessoa numera (CT1, CT2…).
5. **Referências de cena** que a pessoa escolhe (prints dos takes que gostou, expert, vídeos de b-roll): salvar em `midia/` com `LEIA-ME.md` (id de origem, o que mostra, observação da pessoa) e symlink em `criativos/`.
6. **Mídia nossa gravada pela pessoa** (tela, celular): copiar para `criativos/GRAVACOES-*` com nome pelo conteúdo e `LEIA-ME.md` (formato, resolução, fps, o que aparece, problemas).
7. Nunca `curl` direto no shell (hook redireciona): o script chama `curl` por dentro do Python.


## Capturar o TEXTO do anúncio junto com o vídeo (regra 13/11/2026)
Ao baixar o criativo do concorrente (vídeo + transcrição), capturar NA MESMA HORA o texto escrito do anúncio na Biblioteca (texto principal, título, descrição, CTA, link) e salvar em `referencia/anuncio-original.txt` com o id. O `anuncio.md` da nossa peça é modelado desse texto (só troca produto, idioma e moeda; prova social = a do original). Erro real: CTV 10 AR/FR saíram sem `anuncio.md` completo porque só vídeo e fala foram baixados.
