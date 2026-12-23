#!/bin/bash
# exécuté dans le conteneur : cas de l'autoload, puis premier affichage de WordPress après un redémarrage de PHP
set -eu; ini=/usr/local/etc/php/conf.d/zz-banc.ini; mkdir -p /oc; chmod 777 /oc
printf '[www]\npm = static\npm.max_children = 1\n' > /usr/local/etc/php-fpm.d/zz-banc.conf
fpm() { [ -f /tmp/fpm.pid ] && { kill -QUIT "$(cat /tmp/fpm.pid)" 2>/dev/null || true; while pgrep -x php-fpm >/dev/null; do sleep 0.05; done; }; printf '%s\n' "opcache.enable=1" "opcache.memory_consumption=256" "opcache.max_accelerated_files=20000" "opcache.file_update_protection=0" "$@" > $ini; php-fpm -D -g /tmp/fpm.pid >/dev/null 2>&1; }
curl_() { curl -s "http://127.0.0.1:$1/"; }
php /b/genere.php; nginx -c /b/nginx.conf
dump() { (cd /app; COMPOSER_ALLOW_SUPERUSER=1 php /composer dump-autoload -q $1 2>/dev/null); }
cas() { for i in $(seq 30); do curl_ 80 >/dev/null; done; for i in $(seq 150); do printf '%s\t%s\n' "$1" "$(curl_ 80)"; done; }
for mode in 'PSR-4, réglage par défaut|' 'table de classes (-o)|-o' 'table seule (-a)|-a'; do dump "${mode#*|}"; for v in 1 0; do fpm opcache.validate_timestamps=$v opcache.revalidate_freq=0; cas "${mode%|*}	contrôle des dates : $v"; done; done
fpm opcache.validate_timestamps=1 opcache.revalidate_freq=2; cas "table seule (-a)	contrôle des dates : toutes les 2 s"
fpm opcache.validate_timestamps=0 opcache.preload=/app/prechargement.php opcache.preload_user=www-data; cas "table seule (-a), préchargement	contrôle des dates : 0"
fpm opcache.enable=0; cas "table seule (-a), OPcache coupé	sans objet"
