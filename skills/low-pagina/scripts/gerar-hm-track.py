#!/usr/bin/env python3
"""Regrava a tabela `HM` (preço local por moeda) de um script de preço local de página com o que o Checkout Global do
Trackeador COBRA, lido pela API via CLI (`cg ofertas <produto> listar --todas-moedas`, CLI >= 1.80).

Uso:
  python3 -I gerar-hm-track.py <script.js> --org <org> \
      --mapa "<produto>:<codigo-oferta>:<preco-usd>,<produto>:<codigo>:<preco-usd>,..." [--moedas MXN,COP,...] [--so-imprimir]
  --so-imprimir: só mostra a tabela HM lida do Trackeador; NÃO escreve no <script.js> (use para conferir antes de publicar).
Exemplo de --mapa: "meu-produto-basico:front:5.90,meu-produto-basico:saida:4.90,meu-produto-completo:completo:14.90"

A linha do script a regravar tem de ser `  var HM = {...};` (uma linha). Moeda que o Track não lista para a oferta
=> aborta (não inventa). Preço lido SÓ da tabela de preço por moeda (CLI `cg ofertas <produto> listar --moedas ...`, que usa
a API GET /api/cg/checkouts/:id/price-table): NUNCA do checkout público com `?pais=` (item 287: devolve 308 para o país do IP
do servidor, o que lia preço errado; item 303). Países cuja moeda o Track não cota ficam em USD: ver references/PRECO-LOCAL-TRACK.md."""
import json, re, subprocess, sys

def arg(nome, padrao=None):
    return sys.argv[sys.argv.index(nome) + 1] if nome in sys.argv else padrao

if len(sys.argv) < 2 or sys.argv[1].startswith('--'):
    sys.exit(__doc__)
js, org, mapa = sys.argv[1], arg('--org'), arg('--mapa')  # js é só lido (e gravado só sem --so-imprimir)
moedas = arg('--moedas', 'MXN,COP,ARS,PEN,CLP,UYU,BOB,PYG,CRC,DOP,GTQ,HNL,NIO,EUR').split(',')
if not org or not mapa:
    sys.exit('faltou --org e/ou --mapa\n' + __doc__)

cache, hm = {}, {}
for item in mapa.split(','):
    produto, oferta, chave = item.split(':')
    if produto not in cache:
        cache[produto] = subprocess.run(['trackeador', '--org', org, 'cg', 'ofertas', produto, 'listar', '--moedas', ','.join(moedas)],
                                        capture_output=True, text=True, check=True).stdout
    atual, tab = None, {}
    for l in cache[produto].splitlines():
        m = re.match(r'Preços por moeda — .*\(/([\w-]+)\)', l)
        if m:
            atual = m.group(1); continue
        m = re.match(r'([A-Z]{3})\s+([\d.]+)\s+', l)
        if m and atual == oferta:
            tab[m.group(1)] = float(m.group(2))
    faltam = [c for c in moedas if c not in tab]
    if faltam:
        sys.exit('Track sem %s em %s/%s' % (faltam, produto, oferta))
    hm['%.2f' % float(chave)] = {c: tab[c] for c in moedas}

if '--so-imprimir' in sys.argv:
    print('HM (só imprimindo, nada gravado):', json.dumps(hm, ensure_ascii=False))
    sys.exit(0)
t = open(js, encoding='utf8').read()
t2, n = re.subn(r'^  var HM = \{.*?\};', lambda _: '  var HM = ' + json.dumps(hm, ensure_ascii=False) + ';', t, count=1, flags=re.M)
if n != 1:
    sys.exit('linha "  var HM = {...};" não encontrada em ' + js)
open(js, 'w', encoding='utf8').write(t2)
print('HM regravada:', json.dumps(hm, ensure_ascii=False))
