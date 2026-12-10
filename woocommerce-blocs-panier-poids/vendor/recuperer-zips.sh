#!/bin/bash
# Récupère WooCommerce 11.3.1 et Storefront 4.6.2 (wordpress.org) et contrôle leur empreinte. Archives non commitées.
set -euo pipefail
cd "$(dirname "$0")"
[ -f woocommerce.11.3.1.zip ] || curl -sSfL -o woocommerce.11.3.1.zip https://downloads.wordpress.org/plugin/woocommerce.11.3.1.zip
[ -f storefront.4.6.2.zip ] || curl -sSfL -o storefront.4.6.2.zip https://downloads.wordpress.org/theme/storefront.4.6.2.zip
shasum -a 256 -c SHA256SUMS-zips
