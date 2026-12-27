#!/bin/bash
# Série du banc prestashop-isbot-versions (non chronométrée). Prérequis : PHP 8 en ligne de commande.
set -euo pipefail
cd "$(dirname "$0")"
[ -f vendor/Connection-9.2.2.php ] || vendor/recuperer.sh
(cd vendor && shasum -a 256 -c SHA256SUMS > /dev/null)
mkdir -p brut
H=$(date -u +%Y-%m-%dT%H-%M)
php isbot.php > "brut/serie-$H.jsonl"
for v in 8.2.9 9.2.2; do php surcharge.php $v; done > brut/surcharge.jsonl
python3 synthese.py "brut/serie-$H.jsonl"
