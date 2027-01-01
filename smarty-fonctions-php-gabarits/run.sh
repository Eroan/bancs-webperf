#!/bin/bash
# Série du banc smarty-fonctions-php-gabarits (non chronométrée). Prérequis : PHP 8, curl, Python 3.
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p vendor brut
H=$(date -u +%Y-%m-%dT%H-%M)
for V in 4.5.7 4.6.1 4.6.5 5.9.5; do
  [ -d "vendor/smarty-$V" ] || curl -sSfL "https://github.com/smarty-php/smarty/archive/refs/tags/v$V.tar.gz" | tar xz -C vendor
  php -d display_errors=0 banc.php "$V"
done > "brut/serie-$H.jsonl"
python3 synthese.py "brut/serie-$H.jsonl"
