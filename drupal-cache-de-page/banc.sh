#!/bin/bash
# Banc : cache de Drupal (Internal Page Cache, Dynamic Page Cache, BigPipe, durée navigateur et proxy, agrégation,
# invalidation par tags, commandes Drush). Usage : banc.sh <nom court de l'image préparée par prepare.sh>.
# Aucun accès réel : identifiants tirés au sort à chaque lancement.
set -uo pipefail
cd "$(dirname "$0")"; mkdir -p brut; P=edl-cms-frameworks-drupal-$1; IMG=edl-cms-frameworks-drupal:$1; CJ=$(mktemp)
menage(){ docker rm -f $P-web $P-db >/dev/null 2>&1; docker network rm $P >/dev/null 2>&1; rm -f "$CJ"; }
docker rm -f $P-web $P-db >/dev/null 2>&1; docker network rm $P >/dev/null 2>&1; trap menage EXIT
MDP=$(openssl rand -hex 12); docker network create $P >/dev/null
docker run -d --name $P-db --network $P -e MARIADB_ROOT_PASSWORD=$MDP -e MARIADB_DATABASE=d --tmpfs /var/lib/mysql mariadb:11.8 >/dev/null
until docker exec $P-db mariadb -uroot -p$MDP -e 'select 1' d >/dev/null 2>&1; do sleep 1; done
docker run -d --name $P-web --network $P -p 127.0.0.1::80 $IMG apache2-foreground >/dev/null
H=$(docker port $P-web 80/tcp | head -1); U=http://$H
dr(){ docker exec -u www-data -w /opt/drupal $P-web vendor/bin/drush -y --uri=$U "$@" 2>&1; }
docker exec $P-web chown -R www-data:www-data /opt/drupal/web/sites
dr site:install standard --db-url="mysql://root:$MDP@$P-db/d" --account-name=banc --account-pass=$MDP --site-name=Banc | tail -2
e(){ curl -s -o /dev/null -D - "$@" | tr -d '\r' | grep -i -E '^(HTTP|cache-control|expires|etag|last-modified|set-cookie|content-encoding|vary|x-drupal|x-generator|age)' | sed -E 's/(set-cookie: )[^=]+=[^;]+/\1<session>=<valeur>/I'; }
med(){ for i in $(seq 21); do curl -s -o /dev/null -w '%{time_starttransfer}\n' "$@"; done | sort -n | sed -n 11p; }
cache(){ e "$1" | grep -i '^x-drupal-cache:'; }
nb(){ curl -s "$1" | grep -c "$2"; }
ress(){
  curl -s "$1" > brut/page.html
  for t in css js; do
    n=0; b=0; g=0
    grep -oE "(href|src)=\"/[^\"]+\.$t[^\"]*\"" brut/page.html | sed -E 's/^(href|src)="//;s/"$//;s/&amp;/\&/g' | sort -u > brut/liste.txt
    while read -r r; do n=$((n+1)); curl -s "$U$r" > brut/f.bin; b=$((b+$(wc -c < brut/f.bin))); g=$((g+$(gzip -6 -c brut/f.bin | wc -c))); done < brut/liste.txt
    echo "$t : $n fichier(s), $b octets, $g en gzip -6"
  done
  rm -f brut/page.html brut/liste.txt brut/f.bin
}
serie(){
echo "### versions"; dr core:status --fields=drupal-version,drush-version,php-version --format=yaml
echo "### réglages de sortie d'usine"; dr config:get system.performance
echo "modules actifs parmi ceux du cache :"; dr pm:list --status=enabled --format=list | grep -E '^(page_cache|dynamic_page_cache|big_pipe|jsonapi|automated_cron)$'
docker cp montage.php $P-web:/tmp/montage.php >/dev/null; N=$(dr php:script /tmp/montage.php | tail -1); A=$U/node/$N; echo "nœud créé : $N"
echo "### T0 : page anonyme, réglages d'usine (nœud $N)"; dr cache:rebuild | tail -1
echo "1re lecture"; e $A; echo "2e lecture"; e $A; echo "autre URL (?utm_source=a)"; cache "$A?utm_source=a"
echo "### T1 : durée navigateur et proxy à 900 s"; dr config:set system.performance cache.page.max_age 900 >/dev/null; echo "valeur en base : $(dr config:get system.performance cache.page.max_age | tail -1)"; echo 'page déjà en cache :'; curl -s $A >/dev/null; e $A; dr cache:rebuild >/dev/null; echo 'après cache:rebuild :'; curl -s $A >/dev/null; e $A
E1=$(curl -s -o /dev/null -D - $A | tr -d '\r' | sed -n 's/^etag: //Ip'); echo "If-None-Match :"; e -H "If-None-Match: $E1" $A | head -1
echo "### T2 : TTFB médian de 21 lectures (s)"; echo "Page Cache HIT :"; med $A
dr pm:uninstall page_cache | tail -1; curl -s $A >/dev/null; e $A | grep -i x-drupal; echo "Dynamic Page Cache seul :"; med $A
dr pm:uninstall big_pipe,dynamic_page_cache | tail -1; curl -s $A >/dev/null; e $A | grep -i x-drupal; echo "ni l'un ni l'autre (cache de rendu gardé) :"; med $A
dr pm:install page_cache,dynamic_page_cache,big_pipe | tail -1
echo "### T3 : nœud modifié par l'API des entités"; echo "liste /node : HTTP $(curl -s -o /dev/null -w '%{http_code}' $U/node), titre d'origine $(nb $U/node 'Titre d origine')"; curl -s $A >/dev/null; curl -s $U/node >/dev/null; echo "avant :"; cache $A; cache $U/node
dr php:eval '$n=\Drupal\node\Entity\Node::load('$N');$n->setTitle("Titre modifie");$n->save();'
echo "après :"; cache $A; echo "lignes avec le nouveau titre : page $(nb $A 'Titre modifie'), liste $(nb $U/node 'Titre modifie')"
echo "écriture directe en base :"; docker exec $P-db mariadb -uroot -p$MDP d -e "update node_field_data set title='Titre SQL' where nid=$N"
echo "nouveau titre : $(nb $A 'Titre SQL')"; dr cache:tags node:$N | tail -1; echo "après cache:tags node:$N : $(nb $A 'Titre SQL')"; dr cache:rebuild | tail -1; echo "après cache:rebuild : $(nb $A 'Titre SQL')"
echo "### T4 : utilisateur connecté"; L=$(dr user:login --no-browser | tail -1); curl -s -L -c $CJ -b $CJ -o /dev/null "$L"; curl -s -b $CJ $A >/dev/null; e -b $CJ $A; echo "TTFB connecté :"; med -b $CJ $A
curl -s -b $CJ $A | grep -o -E 'data-big-pipe-(placeholder-id|replacement-for|event="(start|stop)")' | sort | uniq -c
echo "### T5 : agrégation"; echo "activée :"; ress $A
curl -s $A | grep -oE 'href="/[^"]+\.css[^"]*"' | head -1 | sed -E 's/href="//;s/"$//;s/&amp;/\&/g' > brut/un.txt; F=$(cat brut/un.txt); rm -f brut/un.txt; echo "$F" | cut -c1-90; e -H 'Accept-Encoding: gzip' "$U$F"
dr config:set system.performance css.preprocess 0 | tail -1; dr config:set system.performance js.preprocess 0 | tail -1; dr cache:rebuild >/dev/null; echo "désactivée :"; ress $A
dr config:set system.performance css.preprocess 1 >/dev/null; dr config:set system.performance js.preprocess 1 >/dev/null; dr cache:rebuild >/dev/null
echo "### T6 : cache vidé"; for i in 1 2 3; do dr cache:rebuild >/dev/null; for k in 1re 2e; do curl -s -o /dev/null -w "$k lecture après cache:rebuild : %{time_starttransfer} s\n" $A; done; done
echo "### T7 : commandes Drush"
while read -r c; do echo "\$ drush $c"; dr $c < /dev/null | cut -c1-140 | head -12; done <<'C'
updatedb:status
updatedb --no-cache-clear
config:status
core:cron
watchdog:show --count=3
core:requirements --severity=1 --fields=title,severity,value
pm:list --status=enabled --type=theme --format=list
maint:status
maint:set 1
C
echo "maintenance active, page déjà en cache : $(e $A | head -1)"; echo "maintenance active, page hors cache : $(e "$A?hors=cache" | head -1)"; dr cache:rebuild >/dev/null; echo "après cache:rebuild : $(e $A | head -1)"; dr maint:set 0; echo "maintenance levée, sans vidage : $(e $A | head -1)"
dr sql:dump --gzip --result-file=/tmp/s.sql | tail -1; docker exec $P-web ls -la /tmp/s.sql.gz
echo "\$ composer audit"; docker exec -w /opt/drupal -e COMPOSER_ALLOW_SUPERUSER=1 $P-web composer audit 2>&1 | head -5
echo "\$ composer outdated drupal/*"; docker exec -w /opt/drupal -e COMPOSER_ALLOW_SUPERUSER=1 $P-web composer outdated 'drupal/*' 2>&1 | head -8
echo "### T8 : commandes publiées dans la fiche"
c(){ echo "\$ $*"; docker exec -u www-data -e HOME=/tmp -w /opt/drupal $P-web "$@" > /tmp/$P.txt 2>&1 < /dev/null; r=$?; grep -v '^ *$' /tmp/$P.txt | cut -c1-150 | head -6; echo "code de sortie : $r"; rm -f /tmp/$P.txt; }
D="vendor/bin/drush --uri=$U"
c $D core:status; c $D core:requirements --severity=1; c $D pm:list --status=enabled; c $D cache:tags node:$N; c $D cache:rebuild; c $D config:status
c $D watchdog:show --severity-min=Error; c $D sql:dump --result-file=/tmp/base.sql; c $D -y config:export; c $D config:status; c $D -y deploy; c $D maint:set 1; c $D maint:set 0
echo "\$ composer update drupal/core-*"; docker exec -w /opt/drupal -e COMPOSER_ALLOW_SUPERUSER=1 $P-web composer update "drupal/core-*" --with-all-dependencies --no-interaction --no-progress 2>&1 | tail -4; echo "code de sortie : ${PIPESTATUS[0]}"
c $D -y updatedb; c $D cache:rebuild; echo "page après mise à jour :"; e $A | head -1
echo "### T9 : image d'un article"; echo "format par défaut : $(curl -s $A | grep -oE '<img [^>]*essai[^>]*>')"
dr php:eval '$d=\Drupal\Core\Entity\Entity\EntityViewDisplay::load("node.article.default");$c=$d->getComponent("field_image");$c["settings"]["image_loading"]["attribute"]="eager";$d->setComponent("field_image",$c)->save();'
echo "réglé sur Eager : $(curl -s $A | grep -oE '<img [^>]*essai[^>]*>')"
echo "### robots.txt et .htaccess"; curl -s $U/robots.txt | grep -c Disallow; docker exec $P-web grep -n -i -E 'expires|cache-control|deflate|brotli' web/.htaccess; docker exec $P-web ls /etc/apache2/mods-enabled | tr '\n' ' '; echo
}
serie 2>&1 | sed "s#$H#<hote>#g;s#$MDP#<mdp>#g" > brut/serie-$1.txt
grep -c . brut/serie-$1.txt
