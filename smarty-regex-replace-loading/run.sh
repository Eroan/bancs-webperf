#!/bin/bash
# Série du banc smarty-regex-replace-loading (non chronométrée). Prérequis : PHP 8, Composer.
set -euo pipefail
cd "$(dirname "$0")"
[ -f vendor/autoload.php ] || composer install -q
H=$(date -u +%Y-%m-%dT%H-%M)
php banc.php > "brut/serie-$H.jsonl"
python3 synthese.py "brut/serie-$H.jsonl"
