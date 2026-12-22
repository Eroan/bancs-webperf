#!/bin/bash
# Rejoue le banc : PHPCS et PHPStan par Composer sur le poste, Plugin Check dans un WordPress jetable (Docker).
# Prérequis : PHP 8.2 ou plus, Composer, Docker. PFX change le préfixe des conteneurs.
set -euo pipefail
B="$(cd "$(dirname "$0")" && pwd)"; PFX=${PFX:-banc-statique}; MDP=$(openssl rand -hex 12); T=$(mktemp -d)
menage() { docker rm -f $PFX-cli $PFX-db >/dev/null 2>&1 || true; docker network rm $PFX-net >/dev/null 2>&1 || true; rm -rf "$T"; }
trap menage EXIT; mkdir -p "$B/brut"
cp "$B"/exemple/* "$T/"; cd "$T"
printf '%s' '{"name":"banc/exemple","require-dev":{},"config":{"allow-plugins":{"dealerdirect/phpcodesniffer-composer-installer":true,"phpstan/extension-installer":true}},"minimum-stability":"alpha","prefer-stable":true}' > composer.json
composer require --dev -q wp-coding-standards/wpcs:3.4.1 phpcompatibility/phpcompatibility-wp:3.0.0-alpha3 szepeviktor/phpstan-wordpress:2.0.5 phpstan/phpstan:2.4.1 phpstan/extension-installer php-stubs/wordpress-stubs:7.2.0
composer show 2>/dev/null | awk '{print $1, $2}' | grep -iE 'phpstan|wpcs|codesniffer|compat|stubs' > "$B/brut/versions.txt"
vendor/bin/phpcs -s --report=emacs --basepath=. > "$B/brut/phpcs.txt" || true
vendor/bin/phpstan analyse --no-progress --error-format=raw --memory-limit=1G 2>/dev/null | sed "s#^.*/exemple-banc.php#exemple-banc.php#" | grep '^exemple-banc.php' > "$B/brut/phpstan.txt" || true
{ for c in "0 80100" "5 80100" "8 80100" "8 80400"; do set -- $c; echo "== niveau $1, phpVersion $2"; sed "s/level: 8/level: $1/; s/80100/$2/" phpstan.neon.dist > essai.neon
  vendor/bin/phpstan analyse -c essai.neon --no-progress --error-format=raw --memory-limit=1G 2>/dev/null | grep 'exemple-banc.php:' | sed 's#^.*/exemple-banc.php#exemple-banc.php#' || true; done; } > "$B/brut/phpstan-niveaux.txt"
docker network create $PFX-net >/dev/null
docker run -d --name $PFX-db --network $PFX-net --tmpfs /var/lib/mysql -e MARIADB_ROOT_PASSWORD="$MDP" -e MARIADB_DATABASE=wp mariadb:11.4 >/dev/null
docker run --rm --name $PFX-cli --network $PFX-net --user 0:0 -e HOME=/tmp -e DBH=$PFX-db -e DBP="$MDP" -v "$B/exemple":/exemple:ro -v "$B/pcp.sh":/pcp.sh:ro --entrypoint sh wordpress:cli-php8.6 /pcp.sh > "$B/brut/plugin-check.txt" 2>&1
{ echo '# Résultats'; echo; echo 'Sorties brutes de `run.sh`.'; for f in versions phpcs phpstan phpstan-niveaux plugin-check; do echo; echo "## $f"; echo; echo '```'; cat "$B/brut/$f.txt"; echo '```'; done; } > "$B/RESULTATS.md"
cat "$B/RESULTATS.md"
