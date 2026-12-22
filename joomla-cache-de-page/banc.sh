#!/bin/bash
# Banc : cache de Joomla (réglages de sortie d'usine, plugin « System - Page Cache », cache de modules, compression).
# Prérequis : Docker, images joomla:6.2.2-php8.4-apache et mariadb:11.8. Aucun accès réel : identifiants tirés au sort.
set -uo pipefail
cd "$(dirname "$0")"; mkdir -p brut; P=edl-cms-frameworks-joomla; IMG=${IMG:-joomla:6.2.2-php8.4-apache}
menage(){ docker rm -f $P-web $P-db >/dev/null 2>&1; docker network rm $P >/dev/null 2>&1; }
menage; trap menage EXIT
MDP=$(openssl rand -hex 12); docker network create $P >/dev/null
docker run -d --name $P-db --network $P -e MARIADB_ROOT_PASSWORD=$MDP -e MARIADB_DATABASE=j --tmpfs /var/lib/mysql mariadb:11.8 >/dev/null
until docker exec $P-db mariadb -uroot -p$MDP -e 'select 1' j >/dev/null 2>&1; do sleep 1; done
docker run -d --name $P-web --network $P -p 127.0.0.1::80 -e JOOMLA_DB_HOST=$P-db -e JOOMLA_DB_USER=root -e JOOMLA_DB_PASSWORD=$MDP -e JOOMLA_DB_NAME=j \
  -e JOOMLA_SITE_NAME=Banc -e JOOMLA_ADMIN_USER=Banc -e JOOMLA_ADMIN_USERNAME=banc -e JOOMLA_ADMIN_PASSWORD=$MDP -e JOOMLA_ADMIN_EMAIL=banc@example.test $IMG >/dev/null
U=http://$(docker port $P-web 80/tcp | head -1)
for i in $(seq 90); do [ "$(curl -s -o /dev/null -w '%{http_code}' $U/)" = 200 ] && break; sleep 2; done
sql(){ docker exec $P-db mariadb -uroot -p$MDP -N -B j -e "$1"; }
X=$(sql "select table_name from information_schema.tables where table_schema='j' and table_name regexp '^[a-z0-9]+_extensions$'" | sed 's/extensions$//')
cli(){ docker exec -u www-data $P-web php cli/joomla.php --no-interaction "$@"; }
e(){ curl -s -o /dev/null -D - "$@" | tr -d '\r' | grep -i -E '^(HTTP|cache-control|expires|etag|last-modified|set-cookie|pragma|content-encoding|vary|x-)' | sed -E 's/(set-cookie: )[^=]+=[^;]+/\1<session>=<valeur>/I;s/^(date).*//I'; }
med(){ for i in $(seq 21); do curl -s -o /dev/null -w '%{time_starttransfer}\n' "$1"; done | sort -n | sed -n 11p; }
fic(){ docker exec $P-web sh -c 'find . -type f -path "*cache/page/*" -name "*.php" | wc -l'; }
vide(){ cli cache:clean >/dev/null 2>&1; docker exec $P-web sh -c 'rm -rf cache/page cache/com_* cache/mod_* administrator/cache/page'; }
{
echo "### versions"; cli --version | head -1; docker exec $P-web php -r 'echo PHP_VERSION,"\n";'
echo "### liste des commandes"; cli list --no-ansi | sed -n '/Available commands/,$p' | cut -c1-120
echo "### réglages de sortie d'usine"
for k in caching cachetime cache_handler gzip session_handler lifetime debug sef sef_rewrite; do echo "$k = $(docker exec $P-web php -r "require 'configuration.php'; \$c=new JConfig; var_export(\$c->$k ?? null);")"; done
sql "select concat(folder,'/',element,' enabled=',enabled) from ${X}extensions where type='plugin' and element in ('cache','httpheaders','sef','lazyload','basic','token') "
echo "### T0 : accueil sans cache, deux lectures"; e $U/; echo --; e $U/
sql "update ${X}extensions set enabled=1 where folder='api-authentication' and element='basic'"
for i in 1 2 3 4 5 6; do curl -s -o /dev/null -w "article $i : %{http_code}\n" -u banc:$MDP -H 'Content-Type: application/json' -X POST $U/api/index.php/v1/content/articles -d "{\"title\":\"Titre d origine $i\",\"alias\":\"a$i\",\"articletext\":\"<p>Texte $i</p>\",\"catid\":2,\"language\":\"*\",\"state\":1,\"featured\":1}"; done
ID=$(sql "select min(id) from ${X}content"); A="$U/index.php?option=com_content&view=article&id=$ID"
echo "témoin article : $(curl -s "$A" | grep -c "Titre d origine 1")  accueil : $(curl -s $U/ | grep -c "Titre d origine")"
echo "### T1 : TTFB médian de 21 lectures (s)"; echo "sans cache : accueil $(med $U/) article $(med "$A")"
cli config:set caching=1 >/dev/null; curl -s $U/ >/dev/null; echo "cache de modules et vues, mode 1 : accueil $(med $U/) article $(med "$A")"
cli config:set caching=2 >/dev/null; curl -s $U/ >/dev/null; echo "cache progressif, mode 2 : accueil $(med $U/) article $(med "$A")"
cli config:set caching=0 >/dev/null; vide
sql "update ${X}extensions set enabled=1 where folder='system' and element='cache'"
curl -s $U/ >/dev/null; curl -s "$A" >/dev/null; echo "plugin Page Cache, caching=0 : accueil $(med $U/) article $(med "$A") fichiers $(fic)"
echo "### T2 : en-têtes de la page servie par le plugin (2e lecture), puis revalidation"; e "$A"
E=$(curl -s -o /dev/null -D - "$A" | tr -d '\r' | sed -n 's/^etag: //Ip'); echo "ETag = $E"
echo "browsercache=0, If-None-Match : $(curl -s -o /dev/null -w '%{http_code}' -H "If-None-Match: $E" "$A")"
sql "update ${X}extensions set params='{\"browsercache\":\"1\"}' where folder='system' and element='cache'"
echo "browsercache=1, If-None-Match tel que reçu : $(curl -s -o /dev/null -w '%{http_code}' -H "If-None-Match: $E" "$A")"
echo "browsercache=1, If-None-Match sans guillemets : $(curl -s -o /dev/null -w '%{http_code}' -H "If-None-Match: $(echo $E | tr -d '"')" "$A")"
sql "update ${X}extensions set params='{}' where folder='system' and element='cache'"
docker exec $P-web sh -c "find . -type d -path \"*cache/page\""; echo "### T3 : paramètres d'URL"; vide; for q in "" "?utm_source=a" "?utm_source=b" "?gclid=1"; do curl -s "$U/$q" >/dev/null; echo "après /$q : $(fic) fichier(s)"; done
echo "### T4 : article modifié par l'API"; vide; curl -s "$A" >/dev/null
curl -s -o /dev/null -w "PATCH %{http_code}\n" -u banc:$MDP -H 'Content-Type: application/json' -X PATCH $U/api/index.php/v1/content/articles/$ID -d '{"title":"Titre modifie","catid":2}'
echo "en base : $(sql "select title from ${X}content where id=$ID")"
echo "page servie, nouveau titre : $(curl -s "$A" | grep -c 'Titre modifie') ; ancien titre : $(curl -s "$A" | grep -c 'Titre d origine 1')"
echo "même page, autre URL (?x=1) : nouveau titre $(curl -s "$A&x=1" | grep -c 'Titre modifie')"
echo "cache:clean expired : "; cli cache:clean expired | tail -3; echo "nouveau titre $(curl -s "$A" | grep -c 'Titre modifie')"
echo "cache:clean : "; cli cache:clean | tail -3; echo "nouveau titre $(curl -s "$A" | grep -c 'Titre modifie')"
echo "### T5 : durée de vie (cachetime=1 minute)"; cli config:set cachetime=1 >/dev/null; vide; curl -s "$A" >/dev/null; sql "update ${X}content set title='Titre apres expiration' where id=$ID"
echo "à 0 s : $(curl -s "$A" | grep -c 'Titre apres expiration')"; sleep 66; echo "à 66 s : $(curl -s "$A" | grep -c 'Titre apres expiration')"
echo "### T6 : compression"; echo "gzip=0 : "; e -H 'Accept-Encoding: gzip' "$A"; cli config:set gzip=true >/dev/null; vide; curl -s "$A" >/dev/null; echo "gzip=true : "; e -H 'Accept-Encoding: gzip' "$A"
echo "### T7 : ressources de l'accueil (thème Cassiopeia)"; curl -s $U/ > brut/accueil.html; wc -c < brut/accueil.html
grep -oE '(href|src)="[^"]+\.(css|js)[^"]*"' brut/accueil.html | sed -E 's/^(href|src)="//;s/"$//' | sort -u | while read r; do echo "$r brut=$(curl -s "$U$r" | wc -c | tr -d ' ') gz=$(curl -s "$U$r" | gzip -6 | wc -c | tr -d ' ')"; done
R=$(grep -oE 'href="[^"]+template[^"]*\.css[^"]*"' brut/accueil.html | head -1 | sed -E 's/href="//;s/"$//')
echo "fichier statique sans .htaccess :"; e "$U$R"; docker exec $P-web sh -c 'cp htaccess.txt .htaccess; ls /etc/apache2/mods-enabled | tr "\n" " "'; echo; echo "avec htaccess.txt livré :"; e "$U$R"
echo "### T8 : image principale d'un article"; vide; docker exec $P-web php -r '$i=imagecreatetruecolor(800,600);imagejpeg($i,"images/essai.jpg");'
curl -s -o /dev/null -w "image attachée %{http_code}\n" -u banc:$MDP -H 'Content-Type: application/json' -X PATCH $U/api/index.php/v1/content/articles/$ID -d '{"title":"Avec image","catid":2,"images":{"image_intro":"images/essai.jpg#joomlaImage://local-images/essai.jpg?width=800&height=600","image_fulltext":"images/essai.jpg#joomlaImage://local-images/essai.jpg?width=800&height=600"}}'
vide; echo "article : $(curl -s "$A" | grep -oE '<img [^>]*essai[^>]*>')"; echo "accueil : $(curl -s $U/ | grep -oE '<img [^>]*essai[^>]*>' | head -1)"
docker exec $P-web sh -c 'D=templates/cassiopeia/html/layouts/joomla/content; mkdir -p $D; sed "s/    .class.    => \$imageClass,/    \"class\" => \$imageClass, \"loading\" => \"eager\", \"fetchpriority\" => \"high\",/" layouts/joomla/content/full_image.php > $D/full_image.php; diff layouts/joomla/content/full_image.php $D/full_image.php'
vide; echo "avec surcharge : $(curl -s "$A" | grep -oE '<img [^>]*essai[^>]*>')"
echo "### FIN"
} 2>&1 | tee brut/serie.txt
