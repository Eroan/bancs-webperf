#!/bin/bash
# Prépare une image Drupal + Drush + client MariaDB. Usage : prepare.sh <étiquette drupal> <version de drush> <nom court> [autre paquet Composer]
set -uo pipefail
cd "$(dirname "$0")"; mkdir -p brut
N=edl-cms-frameworks-drupal-img-$3
docker rm -f $N >/dev/null 2>&1
docker run -d --name $N drupal:$1 sleep 900 >/dev/null
echo "### drupal:$1 et drush $2" > brut/composer-$3.txt
docker exec -w /opt/drupal -e COMPOSER_ALLOW_SUPERUSER=1 $N composer require --no-interaction --no-progress "drush/drush:$2" ${4:+"$4"} 2>&1 | tail -25 >> brut/composer-$3.txt
if docker exec -w /opt/drupal $N sh -c 'test -d vendor/drush/drush'; then docker exec $N sh -c 'apt-get update -qq && apt-get install -y -qq mariadb-client sqlite3' >/dev/null 2>&1; docker commit $N edl-cms-frameworks-drupal:$3 >/dev/null; echo "image $3 prête"; else echo "drush $2 non installé sur drupal $1"; fi
docker rm -f $N >/dev/null
