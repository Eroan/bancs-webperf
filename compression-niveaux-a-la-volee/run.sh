#!/bin/bash
# run.sh : voir PROTOCOLE.md. Fichiers réels tirés de l'image wordpress:7.2, et page boutique d'un WooCommerce (fichiers/boutique.html, versionné)
set -eu
cd "$(dirname "$0")"; ICI=$PWD; mkdir .verrou 2>/dev/null || { echo "banc déjà en cours (.verrou)"; exit 1; }; trap 'rm -rf "$ICI/.tmp"; rmdir "$ICI/.verrou"' EXIT; mkdir -p brut .tmp
docker run --rm --entrypoint tar wordpress:7.2-php8.4-apache -C /usr/src/wordpress/wp-includes -cf - js/jquery/jquery.min.js js/dist/block-editor.min.js css/dist/block-library/style.min.css | tar -xf - -C .tmp
mkdir .tmp/f; cp fichiers/boutique.html .tmp/f/; find .tmp/js .tmp/css -type f -exec cp {} .tmp/f/ \;; mv .tmp/f/style.min.css .tmp/f/blocs.min.css; ls -l .tmp/f
docker run --rm --cpus 1 -v "$ICI/.tmp/f":/f:ro -v "$ICI/mesure.mjs":/m.mjs:ro node:24-slim node /m.mjs > brut/mesures.jsonl; wc -l brut/mesures.jsonl
