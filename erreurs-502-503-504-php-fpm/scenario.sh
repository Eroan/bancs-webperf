#!/bin/bash
# Exécuté dans le conteneur : un cas = un pool, une requête par serveur web, les journaux.
S=/run/php/b.sock; NL=/var/log/nginx/error.log; AL=/var/log/apache2/error.log; FL=/var/log/fpm.log; POOL=/etc/php/8.4/fpm/pool.d/www.conf
mkdir -p /var/www/b /run/php; cp /b/www/* /var/www/b/; rm -f /etc/nginx/sites-enabled/*; echo > /etc/apache2/ports.conf
a2dismod -q php8.4 mpm_prefork >/dev/null 2>&1; a2enmod -q mpm_event proxy_fcgi >/dev/null; rm -f /etc/apache2/sites-enabled/*
echo 'ServerName localhost' > /etc/apache2/conf-enabled/nom.conf
sed -i "s#^error_log.*#error_log = $FL#" /etc/php/8.4/fpm/php-fpm.conf
echo "$(nginx -v 2>&1) ; $(apache2 -v | head -1) ; $(php-fpm8.4 -v | head -1)"

pool() { # pool "<lignes propres au cas>"
  pkill -x php-fpm8.4; sleep .5; : > $FL
  { echo '[www]'; echo 'user = www-data'; echo 'group = www-data'; echo 'listen.owner = www-data'; echo 'listen.group = www-data'
    echo 'pm = static'; echo 'php_admin_flag[log_errors] = on'; echo "$1"; } > $POOL
  php-fpm8.4 -D -y /etc/php/8.4/fpm/php-fpm.conf; sleep .7
}
web() { # web <amont nginx> <amont apache>
  sed "s#__AMONT__#$1#" /b/conf/nginx.conf > /etc/nginx/sites-enabled/b; sed "s#__AMONT__#$2#" /b/conf/apache.conf > /etc/apache2/sites-enabled/b.conf
  pkill -x nginx; pkill -x apache2; sleep .7; nginx; apache2ctl start; sleep .7
}
vide() { : > $NL; : > $AL; }
req() { curl -s -o /dev/null -w "$1 : %{http_code} en %{time_total} s\n" "http://127.0.0.1:$2/?cas=$3"; }
logs() { sleep .3; echo '-- journal nginx';  grep -vE 'notice|signal process' $NL | sort -u | cut -c1-420
         echo '-- journal Apache'; grep -vE 'AH00(489|094|292|491)|AH00558' $AL | cut -c1-330
         echo '-- journal PHP-FPM'; grep -vE 'NOTICE: (fpm is|ready|using|configuration)' $FL | cut -c1-260; }
cas() { echo; echo "### $1"; vide; req nginx 80 "$2"; req Apache 8080 "$2"; logs; }

SOCK="unix:$S"; ASOCK="unix:$S|fcgi://localhost"
pool "listen = $S
pm.max_children = 4"; web "$SOCK" "$ASOCK"
cas "1. témoin" ""
cas "2. script de 5 s, délai du serveur web 3 s" "lent"
cas "3. worker tué par SIGKILL" "tue"
cas "4. 12 Ko d'en-têtes de réponse" "entetes"
cas "5. mémoire épuisée" "memoire"
cas "6. max_execution_time" "cpu"

pool "listen = $S
pm.max_children = 4
request_terminate_timeout = 2s"
cas "7. request_terminate_timeout = 2s, script de 5 s" "lent"

pool "listen = $S
pm.max_children = 2"
echo; echo "### 8. pm.max_children = 2, 4 requêtes simultanées de 1 s"; vide
for i in 1 2 3 4; do req "nginx n°$i" 80 "lent&s=1" & done; wait; logs
echo "-- même charge en pm = dynamic"
sed -i 's/^pm = static/pm = dynamic\npm.start_servers = 1\npm.min_spare_servers = 1\npm.max_spare_servers = 1/' $POOL; pkill -x php-fpm8.4; sleep .5; : > $FL; php-fpm8.4 -D -y /etc/php/8.4/fpm/php-fpm.conf; sleep .7
for i in 1 2 3 4 5 6; do req "nginx n°$i" 80 "lent&s=2" & done; wait; logs

echo "-- même charge en pm = ondemand"
sed -i 's/^pm = dynamic/pm = ondemand/; /^pm.start_servers\|^pm.m.*_spare/d' $POOL; pkill -x php-fpm8.4; sleep .5; : > $FL; php-fpm8.4 -D -y /etc/php/8.4/fpm/php-fpm.conf; sleep .7
for i in 1 2 3 4 5 6; do req "nginx n°$i" 80 "lent&s=2" & done; wait; logs

pool "listen = $S
pm.max_children = 2
pm.status_path = /etat-fpm
request_slowlog_timeout = 1s
slowlog = /var/log/fpm-lent.log"
echo; echo "### 8 bis. page de statut pendant 5 requêtes de 3 s pour 2 workers, et journal lent"; vide
etat() { SCRIPT_NAME=/etat-fpm SCRIPT_FILENAME=/etat-fpm REQUEST_METHOD=GET QUERY_STRING= timeout 12 cgi-fcgi -bind -connect $S | grep -E '^(process manager|listen queue|max listen queue|active processes|total processes|max children reached|slow requests)' | tr -s ' ' | paste -sd'|' -; }
for i in 1 2 3 4 5; do curl -s -o /dev/null "http://127.0.0.1/?cas=lent&s=2.5" & done; sleep .5; echo "demandée pendant la charge : $(etat)"; wait; echo "au repos : $(etat)"; echo "journal lent : $(grep -c script_filename /var/log/fpm-lent.log 2>/dev/null) entrée(s)"; head -6 /var/log/fpm-lent.log; grep -i trace $FL | sort | uniq -c | cut -c1-200 | head -3

echo; echo "### 8 ter. mesurer la file : socket Unix et TCP, page de statut dans le pool ou à part (pm.status_listen)"; apt-get update -qq; apt-get install -y -qq iproute2 >/dev/null 2>&1
lit() { SCRIPT_NAME=/etat-fpm SCRIPT_FILENAME=/etat-fpm REQUEST_METHOD=GET QUERY_STRING= timeout 12 cgi-fcgi -bind -connect $1 | grep -E '^(listen queue|max listen queue|active processes|total processes|max children reached)' | tr -s ' ' | paste -sd'|' -; }
for ec in $S 127.0.0.1:9000; do pool "listen = $ec
pm.max_children = 2
pm.status_path = /etat-fpm
pm.status_listen = 127.0.0.1:9001"
echo "-- listen = $ec, 6 requêtes de 2 s pour 2 workers, lu à 1 s"
for i in 1 2 3 4 5 6; do SCRIPT_NAME=/index.php SCRIPT_FILENAME=/var/www/b/index.php REQUEST_METHOD=GET QUERY_STRING='cas=lent&s=2' cgi-fcgi -bind -connect $ec >/dev/null 2>&1 & done; sleep 1.2
echo "pm.status_listen : $(lit 127.0.0.1:9001)"; echo "ss : $(ss -lxnt | grep -E 'b.sock|:9000' | tr -s ' ')"; wait; done

pool "listen = $S
listen.backlog = 1
pm.max_children = 1"
echo; echo "### 9. file pleine : listen.backlog = 1, un worker, 8 requêtes simultanées de 1 s"; vide
for i in 1 2 3 4 5 6 7 8; do req "nginx n°$i" 80 "lent&s=1" & done; wait; logs; vide
for i in 1 2 3 4 5 6 7 8; do req "Apache n°$i" 8080 "lent&s=1" & done; wait; logs

pool "listen = $S
pm.max_children = 2"; chown root:root $S; chmod 600 $S
cas "10. socket sans droit pour le serveur web" ""

pkill -x php-fpm8.4; sleep .5; rm -f $S
cas "11. socket absent (PHP-FPM arrêté)" ""

web "127.0.0.1:9000" "fcgi://127.0.0.1:9000"
cas "12. port TCP fermé (PHP-FPM arrêté)" ""

pool "listen = $S
pm.max_children = 2"; web "$SOCK" "$ASOCK"; rm -f /var/www/b/index.php
sed -i 's#root /var/www/b;#root /var/www/absent;#' /etc/nginx/sites-enabled/b; nginx -s reload; sleep .5; vide
echo; echo "### 13. chemin du script absent"; curl -s -w " : %{http_code}\n" http://127.0.0.1/index.php; logs
