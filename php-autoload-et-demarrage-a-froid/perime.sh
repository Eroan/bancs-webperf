#!/bin/bash
# le cache sur disque peut-il resservir un ancien code ? FPM redémarré après modification d'un fichier
set -eu; mkdir -p /oc /w; chmod 777 /oc; ini=/usr/local/etc/php/conf.d/zz.ini
printf 'events {}\nhttp { access_log off; server { listen 80; location / { include /etc/nginx/fastcgi_params; fastcgi_param SCRIPT_FILENAME /w$uri; fastcgi_pass 127.0.0.1:9000; } } }\n' > /tmp/n.conf; nginx -c /tmp/n.conf
fpm() { [ -f /tmp/f.pid ] && { kill -QUIT $(cat /tmp/f.pid) 2>/dev/null || true; while pgrep -x php-fpm >/dev/null; do sleep .05; done; }; php-fpm -D -g /tmp/f.pid >/dev/null 2>&1; }
g() { curl -s "http://127.0.0.1/$1"; echo; }
echo '<?php var_export(opcache_reset());' > /w/r.php
for c in '1|/oc' '0|/oc' '0|'; do v=${c%|*}; d=${c#*|}; rm -rf /oc/*; printf 'opcache.enable=1\nopcache.file_update_protection=0\nopcache.revalidate_freq=0\nopcache.validate_timestamps=%s\nopcache.file_cache=%s\n' $v "$d" > $ini
  echo "<?php echo 'ancien';" > /w/a.php; fpm; g a.php >/dev/null; g a.php >/dev/null; sleep 1.1; echo "<?php echo 'nouveau';" > /w/a.php
  echo "$c|sans rien faire|$(g a.php)"; g r.php >/dev/null; echo "$c|après opcache_reset()|$(g a.php)"; fpm; echo "$c|après redémarrage de PHP-FPM|$(g a.php)"; rm -rf /oc/*; fpm; echo "$c|dossier vidé, puis redémarrage|$(g a.php)"; done
# préchargement d'un fichier dont la classe mère n'existe plus, puis d'une liste qui nomme un fichier supprimé
printf 'opcache.enable=1\nopcache.preload=/w/p.php\nopcache.preload_user=www-data\n' > $ini; kill -QUIT $(cat /tmp/f.pid); sleep .5
echo "<?php opcache_compile_file('/w/fille.php');" > /w/p.php; echo '<?php class Fille extends MereAbsente {}' > /w/fille.php; php-fpm -D -g /tmp/f.pid >/tmp/s 2>&1; echo "prechargement|classe mère absente|code $?"
[ -f /tmp/f.pid ] && kill -QUIT $(cat /tmp/f.pid) 2>/dev/null; sleep .5; set +e; echo "<?php require '/w/supprime.php';" > /w/p.php; php-fpm -D -g /tmp/f.pid >/tmp/s 2>&1; echo "prechargement|fichier de la liste supprimé|code $?"
