#!/bin/bash
# Série du banc html-attribut-php. Prérequis : PHP 8.4 ou plus (extension dom), curl, Python 3.
set -euo pipefail
cd "$(dirname "$0")"
WP=7.2.0
V="vendor/html-api-$WP"
mkdir -p "$V" brut
B="https://raw.githubusercontent.com/WordPress/wordpress-develop/$WP/src/wp-includes"
for f in html5-named-character-references class-wp-html-attribute-token class-wp-html-span class-wp-html-doctype-info class-wp-html-text-replacement \
  class-wp-html-decoder class-wp-html-tag-processor class-wp-html-unsupported-exception class-wp-html-active-formatting-elements class-wp-html-open-elements \
  class-wp-html-token class-wp-html-stack-event class-wp-html-processor-state class-wp-html-processor; do
  [ -s "$V/$f.php" ] || curl -sSf "$B/html-api/$f.php" -o "$V/$f.php"
done
for f in utf8 compat-utf8; do [ -s "$V/$f.php" ] || curl -sSf "$B/$f.php" -o "$V/$f.php"; done
[ -s "$V/class-wp-token-map.php" ] || curl -sSf "$B/class-wp-token-map.php" -o "$V/class-wp-token-map.php"
S="serie-$(date +%Y-%m-%dT%H-%M)"
repos=$(top -l 2 -n 0 -s 2 | grep 'CPU usage' | tail -1 | sed 's/.* \([0-9.]*\)% idle.*/\1/')
php banc.php "$V" 200 > "brut/$S.jsonl"
printf '{"type":"contexte","wordpress":"%s","repos":"%s"}\n' "$WP" "$repos" >> "brut/$S.jsonl"
python3 synthese.py "brut/$S.jsonl"
