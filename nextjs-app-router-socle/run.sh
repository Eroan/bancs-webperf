#!/bin/bash
# Rejoue le banc. Prérequis : Node 26, Chrome stable installé ; npm i ici et dans app-next/.
# Seuls des octets et du balisage sont publiés, aucune durée : pas de garde de repos de la machine.
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p brut
( cd app-next && npx next build >/dev/null )
PASSAGES="${PASSAGES:-3}" node banc.mjs
python3 synthese.py
