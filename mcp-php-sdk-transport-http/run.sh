#!/bin/bash
# Installe mcp/sdk 0.8.1, 0.9.0 et 0.10.0 dans un dossier temporaire, joue b/cas.php pour chacune, puis la synthèse.
# Prérequis : PHP 8.2 ou plus, Composer, Python 3.
set -euo pipefail
B="$(cd "$(dirname "$0")" && pwd)"; T="$(mktemp -d)"; trap 'rm -rf "$T"' EXIT
mkdir -p "$B/brut"
for v in 0.8.1 0.9.0 0.10.0; do
  mkdir "$T/$v"
  # 0.8.1 est visée par un avis de sécurité : Composer refuse de l'installer sans ce réglage, propre au dossier jetable.
  (cd "$T/$v" && composer init -q --no-interaction --name=banc/mcp && composer config policy.advisories.block false && composer require -q --no-interaction "mcp/sdk:$v" nyholm/psr7:^1.8 nyholm/psr7-server:^1.1)
  php "$B/b/cas.php" "$T/$v" "$v" > "$B/brut/$v.json" || { echo "ÉCHEC $v"; exit 1; }
done
python3 "$B/synthese.py"
