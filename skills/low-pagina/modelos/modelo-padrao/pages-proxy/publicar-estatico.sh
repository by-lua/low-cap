#!/usr/bin/env bash
set -euo pipefail

# Uso: publicar-estatico.sh preview|production
#
# Publica o HEAD do repo do site no Cloudflare Pages, DEPOIS de provar que o HTML
# do Pages é IDÊNTICO ao da origem Coolify. Se divergir, FALHA antes do deploy.
# Regra: mudou a página = publicar no Coolify E rodar este script (preview → produção).
#
# Copie para `OFERTAS/<slug>/pages-proxy/` junto do `_worker.js` e troque os
# {{PLACEHOLDERS}}. Domínio, projeto, conta e credencial moram na oferta/_memoria,
# NUNCA neste molde.
STAGE="${1:-}"
case "$STAGE" in
  preview) BRANCH="hosting-preview" ;;
  production) BRANCH="main" ;;
  *) echo 'Uso: publicar-estatico.sh preview|production' >&2; exit 2 ;;
esac

OFFER_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SITE="$OFFER_DIR/site"
PAGES="$OFFER_DIR/pages-proxy"
PROJECT="{{PROJETO_PAGES}}"
ORIGIN="{{ORIGEM_HOST}}"
# Arquivos HTML publicados como asset do Pages (o 1º é a home).
HTML_FILES=( {{ARQUIVOS_HTML}} )
# Pastas de assets estáticos enviadas junto (ex.: img).
STATIC_DIRS=( {{DIRETORIOS_ESTATICOS}} )
# Credencial e conta Cloudflare (valores reais na oferta/_memoria).
CRED_FILE="{{ARQUIVO_CREDENCIAIS}}"
CF_ACCOUNT="{{CONTA_CLOUDFLARE}}"

BUILD="$PAGES/.public-build-$$"
trap 'rm -rf -- "$BUILD"' EXIT
mkdir -p "$BUILD"

HEAD="$(git -C "$SITE" rev-parse HEAD)"
REMOTE="$(git -C "$SITE" rev-parse origin/main)"
if [[ "$HEAD" != "$REMOTE" ]]; then
  echo 'FALHA: o commit local ainda não foi enviado a origin/main.' >&2
  exit 1
fi
for file in "${HTML_FILES[@]}"; do
  if ! git -C "$SITE" diff --quiet HEAD -- "$file"; then
    echo "FALHA: $file tem mudanças sem commit." >&2
    exit 1
  fi
done

# HEAD é a fonte do build Coolify. O diretório de trabalho pode ter arquivos ainda não publicados.
git -C "$SITE" archive HEAD "${HTML_FILES[@]}" "${STATIC_DIRS[@]}" | tar -x -C "$BUILD"
for file in "${HTML_FILES[@]}"; do
  if [[ "$file" == "index.html" ]]; then path=/; else path="/$file"; fi
  if ! curl -fsS --max-time 25 -H 'Accept-Encoding: identity' "$ORIGIN$path" | cmp -s "$BUILD/$file" -; then
    echo "FALHA: $file diverge do HTML da origem Coolify. Publique o Coolify e tente de novo." >&2
    exit 1
  fi
done

cp "$PAGES/_worker.js" "$BUILD/_worker.js"
count="$(find "$BUILD" -type f | wc -l)"
largest="$(find "$BUILD" -type f -printf '%s\n' | sort -nr | head -1)"
if (( count > 20000 || largest > 26214400 )); then
  echo "FALHA: limites Pages excedidos: $count arquivos, maior $largest bytes." >&2
  exit 1
fi

if [[ ! -f "$CRED_FILE" ]]; then
  echo "FALHA: falta $CRED_FILE." >&2
  exit 1
fi
# shellcheck disable=SC1090
source "$CRED_FILE"
if [[ -z "${CLOUDFLARE_PAGES_TOKEN:-}" ]]; then
  echo "FALHA: falta CLOUDFLARE_PAGES_TOKEN em $CRED_FILE." >&2
  exit 1
fi
export CLOUDFLARE_API_TOKEN="$CLOUDFLARE_PAGES_TOKEN"
export CLOUDFLARE_ACCOUNT_ID="$CF_ACCOUNT"
old_id=''
if [[ "$STAGE" == production ]]; then
  old_id="$(cf pages projects deployments list --project-name "$PROJECT" --env production --per-page 1 -q | jq -r '.[0].id // empty')"
  if [[ -z "$old_id" ]]; then echo 'FALHA: não consegui registrar o deployment anterior.' >&2; exit 1; fi
  echo "Rollback disponível: cf pages projects deployments rollback $old_id --project-name $PROJECT"
fi
echo "Verificado: $PROJECT, commit $HEAD, $count arquivos, maior $largest bytes; deploy $STAGE."
deploy_output="$(npx wrangler pages deploy "$BUILD" --project-name "$PROJECT" --branch "$BRANCH" --commit-hash "$HEAD" --commit-dirty=false 2>&1)" || {
  printf '%s\n' "$deploy_output" >&2
  exit 1
}
printf '%s\n' "$deploy_output"
deployment_url="$(printf '%s\n' "$deploy_output" | grep -Eo "https://[a-f0-9]{8}\.${PROJECT//./\\.}\.pages\.dev" | head -1)"
if [[ -z "$deployment_url" ]]; then echo 'FALHA: URL de deployment não encontrada.' >&2; exit 1; fi
for file in "${HTML_FILES[@]}"; do
  if [[ "$file" == "index.html" ]]; then path=/; else path="/$file"; fi
  verified=0
  for attempt in 1 2 3 4 5 6 7 8; do
    if curl -fsS --max-time 25 -H 'Accept-Encoding: identity' "$deployment_url$path" 2>/dev/null | cmp -s "$BUILD/$file" -; then
      verified=1
      break
    fi
    sleep 2
  done
  if [[ "$verified" != 1 ]]; then
    if [[ "$STAGE" == production ]]; then
      cf pages projects deployments rollback "$old_id" --project-name "$PROJECT" >&2
    fi
    echo "FALHA: HTML publicado diverge da origem em $file." >&2
    exit 1
  fi
done
rsync -a --delete "$BUILD/" "$PAGES/public/"
echo 'HTML do Pages idêntico ao da origem nas páginas publicadas.'
