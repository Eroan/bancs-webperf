#!/bin/bash
# premier affichage de l'accueil de WordPress après un redémarrage de PHP-FPM, quinze fois par réglage
set -eu; source <(sed -n '/^set -eu/p;/^printf/p;/^fpm()/p' /b/dedans.sh); nginx -c /b/nginx.conf
un() { curl -s -o /tmp/p -w '%{http_code}\t%{time_starttransfer}\n' http://127.0.0.1:81/; }
froid() { nom=$1; shift; rm -rf /oc/*; fpm "$@"; un >/dev/null; for i in $(seq 15); do fpm "$@"; printf '%s\t%s\t%s\n' "$nom" première "$(un)"; un >/dev/null; un >/dev/null; printf '%s\t%s\t%s\n' "$nom" quatrième "$(un)"; done; }
froid 'OPcache en mémoire seulement'
froid 'avec cache sur disque' opcache.file_cache=/oc
echo "fichiers du cache : $(find /oc -name '*.bin' | wc -l), $(du -sk /oc | cut -f1) Ko" >&2
froid 'cache sur disque seulement' opcache.file_cache=/oc opcache.file_cache_only=1
froid 'OPcache coupé' opcache.enable=0
echo "fichiers du cache : $(find /oc -name '*.bin' | wc -l), $(du -sk /oc | cut -f1) Ko" >&2
