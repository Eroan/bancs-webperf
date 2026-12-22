#!/bin/bash
# Complément Drupal 12 : installation de Drush 15 avec -W, rôle restant de vendor/bin/drush, modules actifs sans pm:list,
# durée appliquée par l'étiquette http_response, composer install --no-dev.
set -uo pipefail
cd "$(dirname "$0")"; mkdir -p brut; P=edl-cms-frameworks-drupal-c; docker rm -f $P >/dev/null 2>&1; trap 'docker rm -f $P >/dev/null 2>&1' EXIT
docker run -d --name $P -p 127.0.0.1::80 drupal:12.0.1-php8.5-apache apache2-foreground >/dev/null
H=$(docker port $P 80/tcp | head -1); U=http://$H; MDP=$(openssl rand -hex 12)
co(){ docker exec -w /opt/drupal -e COMPOSER_ALLOW_SUPERUSER=1 $P composer "$@" --no-interaction 2>&1; }
dr(){ docker exec -u www-data -e HOME=/tmp -w /opt/drupal $P vendor/bin/dr -n "$@" 2>&1 < /dev/null; }
cc(){ curl -s -o /dev/null -D - $U/user/login | tr -d '\r' | grep -i '^cache-control'; }
{
echo "### composer require drush/drush:15.0.0-rc1 -W --dry-run"; s=$(co require drush/drush:15.0.0-rc1 -W --dry-run); r=$?; echo "$s" | grep -E 'Problem|drush/drush|symfony/console|drupal/core ' | cut -c1-170 | head -6; echo "code de sortie : $r"
echo "### composer require drush/drush:15.0.0-rc1 chi-teck/drupal-code-generator:4.x-dev"; co require drush/drush:15.0.0-rc1 chi-teck/drupal-code-generator:4.x-dev >/dev/null; echo "code de sortie : $?"
docker exec $P chown -R www-data:www-data /opt/drupal/web/sites; dr install standard --password=$MDP --site-name=Banc >/dev/null
echo "### vendor/bin/drush core:status"; docker exec -u www-data -e HOME=/tmp -w /opt/drupal $P vendor/bin/drush core:status 2>&1 < /dev/null | grep -v '^ *$' | cut -c1-200 | head -8; echo "code de sortie : ${PIPESTATUS[0]}"
echo "### module JSON:API actif ou non, sans pm:list"
essai(){ echo "-- $1"; echo "config:get core.extension : code $(dr config:get core.extension >/dev/null; echo $?), lignes avec json : [$(dr config:get core.extension | grep -i json)]"
  echo "php:eval moduleExists : [$(dr php:eval 'echo \Drupal::moduleHandler()->moduleExists("jsonapi") ? "actif" : "inactif";')]"
  echo "GET /jsonapi : HTTP $(curl -s -o /dev/null -w '%{http_code}' $U/jsonapi)"; }
dr config:get core.extension | head -4
essai "site neuf"; echo "ex:install jsonapi -y : $(dr ex:install jsonapi -y | grep -v '^ *$' | head -3)"; essai "après ex:install jsonapi"
echo "ex:uninstall jsonapi -y : $(dr ex:uninstall jsonapi -y | grep -v '^ *$' | head -3)"; essai "après ex:uninstall jsonapi"
echo "### durée à 900 s puis étiquette http_response"; dr cache:rebuild >/dev/null; cc >/dev/null; echo "avant : $(cc)"; dr config:set system.performance cache.page.max_age 900 >/dev/null; echo "réglage changé : $(cc)"; dr cache:tags http_response >/dev/null; echo "après cache:tags http_response : $(cc)"
echo "### composer install --no-dev"; co install --no-dev | tail -3; echo "code de sortie : ${PIPESTATUS[0]}"
} 2>&1 | sed "s#$H#<hote>#g;s#$MDP#<mdp>#g" | tee brut/complement-12.txt
