#!/bin/bash
# Usage : maj.sh <préfixe> <port>. Écrit brut/serie-<date>.txt.
set -uo pipefail
P=$1; PORT=$2; F="brut/serie-$(date -u +%Y-%m-%dT%H-%M).txt"
c(){ echo "\$ $*"; local d=$SECONDS; docker exec -u www-data "$P-web" php modules/autoupgrade/bin/console "$@" --no-ansi --no-interaction 2>&1 | tail -${LIGNES:-12} | cut -c1-240; echo "  sortie ${PIPESTATUS[0]}, $((SECONDS-d)) s"; }
q(){ docker exec "$P-db" mariadb -uroot -pbanc -N prestashop -e "$1"; }
etat(){
  echo "== État : $1"
  echo "  version en base : $(q "select value from ps_configuration where name='PS_VERSION_DB'") ; fichiers : $(docker exec "$P-web" sed -nE "s/.*const VERSION = '([^']+)'.*/\1/p" src/Core/Version.php)"
  echo "  accueil : $(curl -s -L -o /dev/null -w '%{http_code}' "http://localhost:$PORT/") ; produit : $(curl -s -L -o /dev/null -w '%{http_code}' "http://localhost:$PORT/index.php?id_product=1&controller=product") ; maintenance : $(q "select if(value='1','levée','active') from ps_configuration where name='PS_SHOP_ENABLE'")"
  echo "  module maison en base : $(q "select concat(count(*),' ligne, actif ',max(active)) from ps_module where name='bancmaison'")"
  docker exec "$P-web" bash /tmp/temoins.sh
}
{
  docker cp temoins.sh "$P-web:/tmp/temoins.sh" >/dev/null; docker exec "$P-web" bash /tmp/temoins.sh pose; etat "départ"
  c backup:create admin-banc
  c update:check-requirements admin-banc; c update:start admin-banc; etat "après la version recommandée"
  docker exec "$P-web" bash -c 'grep -qs BANC override/classes/Product.php || true'
  c update:check-requirements admin-banc --channel=online; LIGNES=40 c update:check-modules admin-banc --channel=online; c update:start admin-banc --channel=online; etat "après le canal online"
  c backup:list admin-banc
  S=$(docker exec "$P-web" bash -c 'ls admin-banc/autoupgrade/backup | sed -nE "s/^auto-backupfiles_(.*)\.zip$/\1/p" | head -1'); echo "sauvegarde : $S"
  c backup:restore admin-banc --backup="$S"; etat "après restauration"
} | tee "$F"
