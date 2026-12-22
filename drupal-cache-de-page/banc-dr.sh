#!/bin/bash
# Même banc pour Drupal 12 et Drush 15, dont les commandes passent par vendor/bin/dr. Base SQLite, créée par « dr install ».
set -uo pipefail
cd "$(dirname "$0")"; mkdir -p brut; P=edl-cms-frameworks-drupal-$1; IMG=edl-cms-frameworks-drupal:$1
docker rm -f $P-web >/dev/null 2>&1; trap 'docker rm -f $P-web >/dev/null 2>&1' EXIT
docker run -d --name $P-web -p 127.0.0.1::80 $IMG apache2-foreground >/dev/null
H=$(docker port $P-web 80/tcp | head -1); U=http://$H; MDP=$(openssl rand -hex 12)
docker exec $P-web chown -R www-data:www-data /opt/drupal/web/sites; docker exec $P-web sh -c 'mkdir -p /opt/drupal/config && chown www-data /opt/drupal/config'
dr(){ docker exec -u www-data -e HOME=/tmp -w /opt/drupal $P-web vendor/bin/dr -n "$@" 2>&1 < /dev/null; }
c(){ echo "\$ dr $*"; s=$(dr "$@"); r=$?; echo "$s" | grep -v '^ *$' | cut -c1-150 | head -6; echo "code de sortie : $r"; }
e(){ curl -s -o /dev/null -D - "$@" | tr -d '\r' | grep -i -E '^(HTTP|cache-control|expires|etag|last-modified|vary|x-drupal|x-generator)'; }
nb(){ curl -s "$1" | grep -c "$2"; }
serie(){
echo "### versions"; dr install standard --password=$MDP --site-name=Banc | tail -2; echo "entrée vendor/bin/drush : $(docker exec $P-web test -e /opt/drupal/vendor/bin/drush && echo présente || echo absente)"
docker exec -w /opt/drupal $P-web composer show 2>/dev/null | grep -E '^(drupal/core |drush/drush|chi-teck)' | cut -c1-70; docker exec $P-web php -v | head -1
echo "commandes disponibles :"; dr list --raw | awk '{print $1}' | tr '\n' ' '; echo
docker cp montage.php $P-web:/tmp/montage.php >/dev/null; N=$(dr php:script /tmp/montage.php | tail -1); A=$U/node/$N; echo "nœud créé : $N"
echo "### réglages de sortie d'usine"; dr config:get system.performance
echo "### T0 : page anonyme, réglages d'usine"; dr cache:rebuild >/dev/null; echo "1re lecture"; e $A; echo "2e lecture"; e $A; echo "autre URL (?utm_source=a) : $(e "$A?utm_source=a" | grep -i '^x-drupal-cache:')"
echo "### T1 : durée navigateur et proxy à 900 s"; c config:set system.performance cache.page.max_age 900; echo "page déjà en cache :"; e $A | grep -i cache-control; dr cache:rebuild >/dev/null; echo "après cache:rebuild :"; curl -s $A >/dev/null; e $A
echo "### T3 : nœud modifié par l'API des entités"; dr php:eval '$n=\Drupal\node\Entity\Node::load('$N');$n->setTitle("Titre modifie");$n->save();'; echo "après : $(e $A | grep -i '^x-drupal-cache:') ; lignes avec le nouveau titre : $(nb $A 'Titre modifie')"
echo "### T8 : commandes publiées dans la fiche"
c system:status; c cache:tags node:$N; c cache:rebuild; c config:status; c watchdog:show --severity-min=Error; c sql:dump --result-file=/tmp/base.sql; docker exec $P-web sh -c 'wc -c < /tmp/base.sql'
c updatedb; c config:export -y; c config:status; c deploy; c maint:status; c core:requirements --severity=1; c pm:list --status=enabled
echo "### maintenance"; curl -s $A >/dev/null; c maint:enable; echo "page déjà en cache : $(e $A | head -1)"; echo "page hors cache : $(e "$A?hors=cache" | head -1)"; dr cache:rebuild >/dev/null; echo "après cache:rebuild : $(e $A | head -1)"; c maint:disable; echo "maintenance levée, sans vidage : $(e $A | head -1)"
echo "### T9 : image d'un article"; echo "format par défaut : $(curl -s $A | grep -oE '<img [^>]*essai[^>]*>')"
}
serie 2>&1 | sed "s#$H#<hote>#g;s#$MDP#<mdp>#g" > brut/serie-$1.txt
grep -c . brut/serie-$1.txt
