#!/usr/bin/env bash
# Récupère gtm.js (Google, non redistribuable : jamais commité) et compare son empreinte à celle de la
# série de référence (vendor/SHA256SUMS). gtm.js change à chaque publication du conteneur et à chaque
# mise à jour du moteur par Google : un écart est SIGNALÉ, et run.sh recopie l'empreinte réellement
# utilisée dans le dossier de la série.
# Conteneur : GTM-PZ7GMV9, conteneur public de simoahava.com (site de référence sur GTM), relevé dans le
# HTML de sa page d'accueil. Le banc remplace sa configuration (data.resource) par des conteneurs
# minimaux, sauf la variante « gtm-reel », qui garde la sienne.
# Usage : bash vendor/recuperer.sh [--force]
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p tiers
if [ ! -s tiers/gtm.js ] || [ "${1:-}" = "--force" ]; then
  code=$(curl -s -A "Mozilla/5.0 (banc-gtm-variables-et-clics)" -o tiers/gtm.js -w '%{http_code}' "https://www.googletagmanager.com/gtm.js?id=GTM-PZ7GMV9")
  [ "$code" = 200 ] || { echo "ÉCHEC $code"; rm -f tiers/gtm.js; exit 1; }
fi
grep -q 'var l,aa=' tiers/gtm.js || { echo "POINT D'INSERTION ABSENT (var l,aa=) : moteur gtm.js changé, adapter conteneurs.mjs"; exit 1; }
if [ -s SHA256SUMS ]; then
  a=$(shasum -a 256 tiers/gtm.js | cut -d' ' -f1); r=$(cut -d' ' -f1 SHA256SUMS)
  [ "$a" = "$r" ] && echo "gtm.js identique à la série de référence" || echo "ÉCART : gtm.js diffère de la série de référence ($a)"
fi
