#!/bin/bash
# Récupère les deux versions de WooCommerce du banc (wordpress.org) et contrôle leur empreinte. Archives non commitées.
set -euo pipefail
cd "$(dirname "$0")"
for v in 11.2.1 11.3.1; do [ -f woocommerce.$v.zip ] || curl -sSfL -o woocommerce.$v.zip https://downloads.wordpress.org/plugin/woocommerce.$v.zip; done
shasum -a 256 -c SHA256SUMS-woocommerce
