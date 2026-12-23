#!/bin/bash
# run.sh <étiquette de l'image> <port> : boutique jetable, module installé, cinq états de surcharge dans le thème actif. Voir PROTOCOLE.md.
set -u
T=$(mktemp -d); export T; cd "$(dirname "$0")"; TAG="$1"; PORT="$2"; P="psrel-${TAG//./-}"; W="$P-web"
nettoie() { docker rm -f -v "$P-web" "$P-db" >/dev/null 2>&1; docker network rm "$P-net" >/dev/null 2>&1; }; nettoie
docker network create "$P-net" >/dev/null
docker run -d --name "$P-db" --network "$P-net" -e MARIADB_ROOT_PASSWORD=banc -e MARIADB_DATABASE=prestashop mariadb:11.4 >/dev/null
docker run -d --name "$W" --network "$P-net" -p "127.0.0.1:$PORT:80" -e DB_SERVER="$P-db" -e DB_USER=root -e DB_PASSWD=banc -e DB_NAME=prestashop -e PS_INSTALL_AUTO=1 -e PS_DEV_MODE=0 \
  -e PS_DOMAIN="localhost:$PORT" -e PS_FOLDER_ADMIN=admin-dev -e PS_FOLDER_INSTALL=install-banc -e PS_LANGUAGE=fr -e PS_COUNTRY=FR -e ADMIN_MAIL=banc@example.test -e ADMIN_PASSWD=banc-local-2026 "prestashop/prestashop:$TAG" >/dev/null
i=0; until [ "$(curl -sL -o /dev/null -w '%{http_code}' "http://localhost:$PORT/")" = 200 ]; do i=$((i+1)); [ $i -lt 60 ] && [ "$(docker inspect -f "{{.State.Running}}" "$W")" = true ] || { echo "ÉCHEC : boutique non prête"; docker logs --tail 20 "$W"; nettoie; exit 1; }; sleep 5; done
S() { docker exec "$P-db" mariadb -uroot -pbanc -N prestashop -e "$1"; }
docker cp -q bancrel "$W":/var/www/html/modules/; docker exec "$W" chown -R www-data:www-data /var/www/html/modules/bancrel
docker exec -u www-data "$W" php bin/console prestashop:module install bancrel 2>&1 | tail -3
S "UPDATE ps_configuration SET value='2' WHERE name='PS_SMARTY_FORCE_COMPILE'; UPDATE ps_configuration SET value='0' WHERE name='PS_SMARTY_CACHE';"
TH=$(S "SELECT theme_name FROM ps_shop LIMIT 1"); D="themes/$TH/modules/bancrel/views/templates/hook"
pose() { docker exec -u www-data "$W" sh -c "mkdir -p $D/_partials; printf '%s' '$2' > $D/$1"; }
etat() { docker exec "$W" sh -c 'rm -rf var/cache/*/smarty/compile/* var/cache/*/smarty/cache/*'; sleep 3; curl -sL -o "$T/page.html" -w "ÉTAT $1 : HTTP %{http_code}\n" "http://localhost:$PORT/"; python3 -c 'import html,re;t=html.unescape(open(__import__("os").environ["T"]+"/page.html",encoding="utf-8").read());print(*re.findall(r"\[\[BANC .*?\]\]",t,re.S) or ["AUCUN RENDU"],sep="\n")'; docker exec "$W" sh -c "rm -rf themes/$TH/modules/bancrel"; }
{ echo "# PrestaShop $(docker exec "$W" php -r 'define("_PS_ROOT_DIR_","/var/www/html"); require "/var/www/html/vendor/autoload.php"; echo \PrestaShop\PrestaShop\Core\Version::VERSION, " ; Smarty ", \Smarty::SMARTY_VERSION, " ; PHP ", PHP_VERSION;' 2>/dev/null) ; thème $TH"
  etat "aucune surcharge"
  pose _partials/partiel.tpl "partiel du THEME"; etat "partiel seul"
  pose relatif.tpl 'principal du THEME, {include file="./_partials/partiel.tpl"}'; pose prefixe.tpl 'principal du THEME, {include file="module:bancrel/views/templates/hook/_partials/partiel.tpl"}'; etat "principal seul"
  pose relatif.tpl 'principal du THEME, {include file="./_partials/partiel.tpl"}'; pose prefixe.tpl 'principal du THEME, {include file="module:bancrel/views/templates/hook/_partials/partiel.tpl"}'; pose _partials/partiel.tpl "partiel du THEME"; etat "principal et partiel"
  etat "aucune surcharge, contrôle final"; } > "brut/$TAG.txt" 2>&1
cat "brut/$TAG.txt"; nettoie
