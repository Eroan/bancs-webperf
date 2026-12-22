#!/bin/bash
# Exécuté dans le conteneur Debian 13 : prefork + mod_php, puis event + PHP-FPM, avec 4 places.
L=/var/log/apache2/error.log; mkdir -p /var/www/b /run/php; echo '<?php usleep((int)(1e6*($_GET["s"]??0))); echo PHP_SAPI;' > /var/www/b/i.php; echo ok > /var/www/b/x.txt
rm -f /etc/apache2/sites-enabled/*; echo 'Listen 80' > /etc/apache2/ports.conf; echo 'ServerName localhost' > /etc/apache2/conf-enabled/nom.conf
cp /b/conf/vhost.conf /etc/apache2/sites-enabled/b.conf; apache2 -v | head -1; php-fpm8.4 -D
r() { curl -s -m 12 -o /dev/null -w "%{http_code} en %{time_total} s" "http://127.0.0.1/$1"; }
essai() {
  pkill -x apache2; sleep 1; : > $L; apache2ctl start; sleep 1.5
  echo "MPM : $(apache2ctl -V | grep 'Server MPM') ; PHP : $(curl -s http://127.0.0.1/i.php)"
  echo "témoin, aucune connexion ouverte : $(r x.txt)"
  # 4 navigateurs qui gardent leur connexion ouverte sans rien demander (KeepAliveTimeout 5)
  for i in 1 2 3 4; do (exec 3<>/dev/tcp/127.0.0.1/80; printf 'GET /x.txt HTTP/1.1\r\nHost: b\r\n\r\n' >&3; sleep 8) & done; sleep 1
  curl -s -m 2 'http://127.0.0.1/server-status?auto' | grep -E '^(BusyWorkers|IdleWorkers|ConnsAsyncKeepAlive|Scoreboard)' | paste -sd'|' -
  echo "5e visiteur, 4 connexions keep-alive oisives : $(r x.txt)"; wait
  for i in 1 2 3 4; do r "i.php?s=2" >/dev/null & done; sleep .5
  echo "5e visiteur (fichier statique), 4 scripts PHP de 2 s en cours : $(r x.txt)"; wait; sleep 1
  echo "-- journal"; grep -oE 'AH[0-9]+: .*' $L | grep -vE 'AH00(489|094|292|163|491|493|558)' | sort | uniq -c
}
echo; echo "### 1. prefork + mod_php, MaxRequestWorkers 4"; cp /b/conf/prefork.conf /etc/apache2/mods-available/mpm_prefork.conf; a2dismod -q mpm_event >/dev/null 2>&1; a2enmod -q mpm_prefork php8.4 status >/dev/null 2>&1; essai
echo; echo "### 2. event + proxy_fcgi, MaxRequestWorkers 4"; cp /b/conf/event.conf /etc/apache2/mods-available/mpm_event.conf; a2dismod -q php8.4 mpm_prefork >/dev/null 2>&1; a2enmod -q mpm_event proxy_fcgi status >/dev/null 2>&1; cp /b/conf/fpm.conf /etc/apache2/conf-enabled/fpm.conf; essai
echo; echo "### 3. valeurs du paquet"; cd /tmp; apt-get update -qq; apt-get download -qq apache2 2>/dev/null; dpkg -x apache2_*.deb p; for m in prefork event; do echo "mpm_$m : $(grep -vE '^#|^$|IfModule' p/etc/apache2/mods-available/mpm_$m.conf | tr -s ' \t' ' ' | paste -sd'|' -)"; done; grep -E '^(Timeout|KeepAlive|MaxKeepAlive)' p/etc/apache2/apache2.conf | paste -sd'|' -
