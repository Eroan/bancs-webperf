#!/bin/bash
# Exécuté dans le conteneur Debian 13 : installer, profiler une requête par PHP-FPM, lire le fichier produit.
export DEBIAN_FRONTEND=noninteractive; mkdir -p /var/www/b /run/php /var/tmp/profils; chown www-data /var/tmp/profils; cp /b/www/* /var/www/b/; cp /b/conf/excimer.php /var/www/excimer.php
rm -f /etc/nginx/sites-enabled/*; cat > /etc/nginx/sites-enabled/b <<'N'
server { listen 80 default_server; root /var/www/b; index index.php; location / { try_files $uri /index.php?$args; } location ~ \.php$ { include fastcgi_params; fastcgi_param SCRIPT_FILENAME $document_root$fastcgi_script_name; fastcgi_pass unix:/run/php/php8.4-fpm.sock; } }
N
nginx; P=/etc/php/8.4/fpm/pool.d/www.conf; cp $P /tmp/p; fpm() { pkill -x php-fpm8.4; sleep .7; { cat /tmp/p; printf '%b\n' "$1"; } > $P; php-fpm8.4 -D; sleep .7; }
r() { curl -s -o /tmp/o -D /tmp/h -w "%{http_code} en %{time_total} s" "$@"; }
apt-get update -qq; echo "### 1. paquets Debian 13"; apt-get install -y -qq php8.4-excimer php8.4-xdebug >/dev/null 2>&1; dpkg-query -W -f '${Package} ${Version}\n' php8.4-excimer php8.4-xdebug; phpdismod xdebug
echo; echo "### 2. Excimer"; fpm 'php_admin_value[auto_prepend_file] = /var/www/excimer.php'; echo "sans cookie : $(r http://127.0.0.1/), profils : $(ls /var/tmp/profils | wc -l)"; echo "cookie faux : $(r -b profil=x http://127.0.0.1/), profils : $(ls /var/tmp/profils | wc -l)"; echo "avec cookie : $(r -b profil=CLE_A_CHANGER http://127.0.0.1/), profils : $(ls /var/tmp/profils | wc -l)"
python3 - <<'Y'
import json,glob
f=glob.glob('/var/tmp/profils/*')[0]; d=json.load(open(f)); n=[x['name'] for x in d['shared']['frames']]; p=d['profiles'][0]; c={}
for s,w in zip(p['samples'],p['weights']): c[n[s[-1]]]=c.get(n[s[-1]],0)+w
t=sum(c.values()); print('fonction en haut de pile, part du profil :',', '.join(f"{k} {100*v/t:.0f} %" for k,v in sorted(c.items(),key=lambda x:-x[1])[:4]))
Y
echo; echo "### 3. Xdebug en profil, sur déclencheur"; phpenmod xdebug; fpm 'php_admin_value[xdebug.mode] = profile\nphp_admin_value[xdebug.start_with_request] = trigger\nphp_admin_value[xdebug.trigger_value] = CLE_A_CHANGER\nphp_admin_value[xdebug.output_dir] = /var/tmp/profils'
echo "réglages dans le pool (php_admin_value), cookie XDEBUG_TRIGGER : $(r -b XDEBUG_TRIGGER=CLE_A_CHANGER http://127.0.0.1/), fichiers : $(ls /var/tmp/profils | grep -c cachegrind)"
printf 'zend_extension=xdebug.so\nxdebug.mode=profile\nxdebug.start_with_request=trigger\nxdebug.trigger_value=CLE_A_CHANGER\nxdebug.output_dir=/var/tmp/profils\n' > /etc/php/8.4/mods-available/xdebug.ini; fpm ''; echo "-- réglages dans mods-available/xdebug.ini"
echo "sans déclencheur : $(r http://127.0.0.1/), fichiers : $(ls /var/tmp/profils | grep -c cachegrind)"; echo "avec cookie XDEBUG_PROFILE : $(r -b XDEBUG_PROFILE=CLE_A_CHANGER http://127.0.0.1/), fichiers : $(ls /var/tmp/profils | grep -c cachegrind)"; echo "avec cookie XDEBUG_TRIGGER : $(r -b XDEBUG_TRIGGER=CLE_A_CHANGER http://127.0.0.1/), fichiers : $(ls /var/tmp/profils | grep -c cachegrind)"; echo "cookie faux : $(r -b XDEBUG_TRIGGER=x http://127.0.0.1/), fichiers : $(ls /var/tmp/profils | grep -c cachegrind)"; grep -i xdebug /tmp/h; ls -s /var/tmp/profils | grep cachegrind; phpdismod xdebug
echo; echo "### 4. SPX compilé"; apt-get install -y -qq php8.4-dev zlib1g-dev git make gcc >/dev/null 2>&1; cd /tmp; git clone -q -c advice.detachedHead=false --depth 1 -b v0.4.22 https://github.com/NoiseByNorthwest/php-spx.git; cd php-spx; { phpize && ./configure && make -j4 && make install; } >/tmp/spx.log 2>&1; tail -1 /tmp/spx.log
printf 'extension=spx.so\nspx.http_enabled=1\nspx.http_key=CLE_A_CHANGER\nspx.http_ip_whitelist=127.0.0.1\nspx.data_dir=/var/tmp/profils/spx\n' > /etc/php/8.4/mods-available/spx.ini; phpenmod spx; php -r 'echo "spx ", phpversion("spx"), PHP_EOL;'; fpm ''
echo "sans cookie : $(r http://127.0.0.1/), rapports : $(ls /var/tmp/profils/spx 2>/dev/null | grep -c json)"; echo "avec cookie : $(r -b 'SPX_ENABLED=1; SPX_KEY=CLE_A_CHANGER; SPX_REPORT=full' http://127.0.0.1/), rapports : $(ls /var/tmp/profils/spx 2>/dev/null | grep -c json)"; echo "interface : $(r 'http://127.0.0.1/?SPX_KEY=CLE_A_CHANGER&SPX_UI_URI=/') ; $(grep -o '<title>[^<]*' /tmp/o)"; echo "interface, clé fausse : $(r 'http://127.0.0.1/?SPX_KEY=x&SPX_UI_URI=/') ; $(head -c 60 /tmp/o)"
cd /var/www/b; SPX_ENABLED=1 php index.php 2>&1 | grep -vE '^$' | head -20
