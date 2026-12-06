#!/bin/bash
# Récupère Chrome for Testing (chrome-headless-shell) à la version de la série, macOS arm64, et contrôle son empreinte.
# Binaire tiers, jamais commité (vendor/chrome/ est ignoré par git).
set -euo pipefail
cd "$(dirname "$0")"
V=159.0.8154.59
[ -x chrome/chrome-headless-shell-mac-arm64/chrome-headless-shell ] && exit 0
curl -sSfL -o chs.zip "https://storage.googleapis.com/chrome-for-testing-public/$V/mac-arm64/chrome-headless-shell-mac-arm64.zip"
shasum -a 256 -c SHA256SUMS-chrome
rm -rf chrome && mkdir chrome && unzip -q chs.zip -d chrome && rm chs.zip
