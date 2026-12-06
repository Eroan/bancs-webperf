#!/bin/bash
# Récupère les fichiers tiers lus par le banc, à leur étiquette, et contrôle leur empreinte (jamais commités).
set -euo pipefail
cd "$(dirname "$0")"
curl -sSfL -o Connection.php https://raw.githubusercontent.com/PrestaShop/PrestaShop/9.2.1/classes/Connection.php
curl -sSfL -o lighthouse-13.7.0-constants.js https://raw.githubusercontent.com/GoogleChrome/lighthouse/v13.7.0/core/config/constants.js
curl -sSfL -o lighthouse-9.6.8-constants.js https://raw.githubusercontent.com/GoogleChrome/lighthouse/v9.6.8/lighthouse-core/config/constants.js
shasum -a 256 -c SHA256SUMS
