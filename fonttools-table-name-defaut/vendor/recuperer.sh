#!/bin/bash
# Récupère les cinq polices variables de Google Fonts (dépôt google/fonts, commit 4662aa00aa3cbe69de11428b65ead922c2ab9683) et contrôle leurs empreintes.
# Polices sous licence OFL, non commitées ici : le banc les récupère à leur commit.
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p polices
G=https://raw.githubusercontent.com/google/fonts/4662aa00aa3cbe69de11428b65ead922c2ab9683
curl -sSfL -o polices/Oswald.ttf "$G/ofl/oswald/Oswald%5Bwght%5D.ttf"
curl -sSfL -o polices/Lora.ttf "$G/ofl/lora/Lora%5Bwght%5D.ttf"
curl -sSfL -o polices/Bitter.ttf "$G/ofl/bitter/Bitter%5Bwght%5D.ttf"
curl -sSfL -o polices/Montserrat.ttf "$G/ofl/montserrat/Montserrat%5Bwght%5D.ttf"
curl -sSfL -o polices/Inter.ttf "$G/ofl/inter/Inter%5Bopsz,wght%5D.ttf"
shasum -a 256 -c SHA256SUMS
