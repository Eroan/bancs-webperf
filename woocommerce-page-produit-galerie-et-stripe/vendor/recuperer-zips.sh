#!/bin/bash
# Récupère WooCommerce 11.4.1, WooCommerce Stripe Gateway 11.3.0 et Storefront 4.6.2 (wordpress.org), contrôle leur empreinte. Archives non commitées.
set -euo pipefail
cd "$(dirname "$0")"
for z in plugin/woocommerce.11.4.1.zip plugin/woocommerce-gateway-stripe.11.3.0.zip theme/storefront.4.6.2.zip; do
  [ -f "${z#*/}" ] || curl -sSfL -o "${z#*/}" "https://downloads.wordpress.org/$z"
done
shasum -a 256 -c SHA256SUMS-zips
