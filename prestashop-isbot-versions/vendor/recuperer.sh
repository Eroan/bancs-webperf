#!/bin/bash
# Récupère les trois versions de classes/Connection.php et contrôle leurs empreintes.
set -euo pipefail
cd "$(dirname "$0")"
R=https://raw.githubusercontent.com/PrestaShop/PrestaShop
curl -fsS "$R/8.2.9/classes/Connection.php" -o Connection-8.2.9.php
curl -fsS "$R/9.2.2/classes/Connection.php" -o Connection-9.2.2.php
curl -fsS "$R/b2385f7778864a776eea3e196f81de7f9150e474/classes/Connection.php" -o Connection-9.3-b2385f7.php
shasum -a 256 -c SHA256SUMS
