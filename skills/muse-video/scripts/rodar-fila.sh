#!/bin/bash
# fila simples: uso rodar-fila.sh <pasta-do-lote> <id1> <id2> ...   (pasta-do-lote tem jpg/<id>.jpg e prompts/<id>.txt; saída em clipes/<id>-muse.mp4)
# um clipe por vez; pula quem já tem clipe; PARA no 1º erro (nada de gastar clipe em cima de falha); resumo em <pasta>/resumo.txt
B=$(realpath "$1"); shift
G="$(dirname "$(realpath "$0")")/gerar.sh"
mkdir -p "$B/clipes"; : >> "$B/resumo.txt"
for id in "$@"; do
  [ -f "$B/clipes/$id-muse.mp4" ] && { echo "$id já existe, pulo" >> "$B/resumo.txt"; continue; }
  LARG=656 bash "$G" "$B/jpg/$id.jpg" "$B/prompts/$id.txt" "$B/clipes/$id-muse.mp4" > "$B/log-$id.txt" 2>&1; rc=$?
  echo "$id rc=$rc $(tail -3 "$B/log-$id.txt" | tr '\n' ' ' | cut -c1-260)" >> "$B/resumo.txt"
  [ $rc -ne 0 ] && { echo "PAROU em $id (rc=$rc)" >> "$B/resumo.txt"; exit $rc; }
done
echo FIM >> "$B/resumo.txt"
