#!/bin/bash
# Télécharge la règle d'axe-core aux deux étiquettes comparées (code MPL-2.0 de Deque, non redistribué ici).
set -euo pipefail
cd "$(dirname "$0")/vendor"
for v in v4.13.0 v4.14.1; do
  curl -fsS "https://raw.githubusercontent.com/dequelabs/axe-core/$v/lib/checks/mobile/meta-viewport-scale-evaluate.js" | sed 's/^export default //' > "regle-$v.cjs"
  echo "module.exports = metaViewportScaleEvaluate;" >> "regle-$v.cjs"
done
shasum -a 256 regle-*.cjs
