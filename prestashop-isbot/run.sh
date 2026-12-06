#!/bin/bash
# Série du banc prestashop-isbot (non chronométrée). Prérequis : PHP 8 en ligne de commande.
set -euo pipefail
cd "$(dirname "$0")"
[ -f vendor/Connection.php ] || vendor/recuperer.sh
(cd vendor && shasum -a 256 -c SHA256SUMS > /dev/null)
H=$(date -u +%Y-%m-%dT%H-%M)
php isbot.php > "brut/serie-$H.jsonl"
python3 synthese.py "brut/serie-$H.jsonl"
