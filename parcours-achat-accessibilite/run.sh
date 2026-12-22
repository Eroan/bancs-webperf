#!/bin/bash
# bash run.sh <série> [woocommerce|demos]. Sans second argument : les deux.
# Prérequis : npm ci ; Chrome installé ; accès réseau (WordPress Playground télécharge WordPress, WooCommerce et Storefront).
set -euo pipefail
cd "$(dirname "$0")"
serie="${1:-serie-$(date +%Y-%m-%dT%H-%M)}"; quoi="${2:-tout}"
if [ "$quoi" != demos ]; then
  npx wp-playground-cli server --port=9471 --php=8.4 --blueprint=blueprint.json > brut/playground.log 2>&1 & pid=$!
  trap 'kill $pid 2>/dev/null || true' EXIT
  for i in $(seq 1 130); do grep -q "Ready!" brut/playground.log && break; sleep 2; done
  curl -sf -o /dev/null http://127.0.0.1:9471/product/maillot/ || { echo 'boutique locale absente'; tail -c 2500 brut/playground.log; exit 1; }
  node banc.mjs "$serie" http://127.0.0.1:9471 woocommerce
fi
[ "$quoi" = woocommerce ] || node banc.mjs "$serie" http://127.0.0.1:9471 shopify-dawn,prestashop
