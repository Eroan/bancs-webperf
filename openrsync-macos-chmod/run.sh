#!/bin/bash
# Rejoue le banc. Prérequis : macOS, Docker.
set -euo pipefail
cd "$(dirname "$0")"; mkdir -p brut
/bin/sh essais.sh > brut/macos.txt
sw_vers -productVersion > brut/macos-version.txt
docker run --rm -i --name edl-obs-rsync -v "$PWD/essais.sh:/e.sh:ro" debian:13 sh -c 'apt-get -qq update >/dev/null 2>&1; apt-get -qq install -y rsync >/dev/null 2>&1; sh /e.sh' > brut/debian.txt
python3 synthese.py
