#!/bin/bash
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq >/dev/null 2>&1; apt-get install -y -qq php8.4-fpm php8.4-opcache libfcgi-bin procps >/dev/null 2>&1
echo "### 1. paquet"; php-fpm8.4 -v | head -1
grep -n 'process_control_timeout' /etc/php/8.4/fpm/php-fpm.conf
grep -E 'ExecReload|ExecStart=|KillMode|Type' /usr/lib/systemd/system/php8.4-fpm.service
mkdir -p /srv /run/php; sed -i 's/^listen = .*/listen = 127.0.0.1:9000/' /etc/php/8.4/fpm/pool.d/www.conf
echo '<?php $s=opcache_get_status(false); echo "scripts=",$s["opcache_statistics"]["num_cached_scripts"]," start=",$s["opcache_statistics"]["start_time"]," hits=",$s["opcache_statistics"]["hits"]," pid=",getmypid();' > /srv/etat.php
echo '<?php $t=microtime(true)+6; while(microtime(true)<$t) usleep(50000); echo "LONGUE TERMINEE";' > /srv/longue.php
echo '<?php echo "a";' > /srv/a.php
req() { SCRIPT_FILENAME=/srv/$1 SCRIPT_NAME=/$1 REQUEST_METHOD=GET cgi-fcgi -bind -connect 127.0.0.1:9000 2>&1 | tr -d '\r' | tail -1; }
essai() { # $1 = nom, $2 = valeur du delai
 pkill -x php-fpm8.4; sleep 1; sed -i "s/^;*process_control_timeout = .*/process_control_timeout = $2/" /etc/php/8.4/fpm/php-fpm.conf
 php-fpm8.4 --nodaemonize --fpm-config /etc/php/8.4/fpm/php-fpm.conf > /tmp/fpm.log 2>&1 & M=$!; sleep 2
 echo "### $1 (process_control_timeout = $2)"
 req a.php >/dev/null; req a.php >/dev/null; echo "avant   : $(req etat.php)"
 echo "temoin sans reload : $(req longue.php)"
 ( D=$(date +%s.%N); R=$(req longue.php); echo "longue pendant reload : [$R] en $(echo "$(date +%s.%N) - $D" | bc 2>/dev/null || true) s" ) & L=$!
 sleep 1.5; kill -USR2 $M; T=$(date +%s); 
 for i in 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20; do E=$(req etat.php); case "$E" in scripts=*) break;; esac; sleep 0.5; done
 echo "apres   : $E (reponse apres $(( $(date +%s) - T )) s)"; wait $L; kill -QUIT $M 2>/dev/null; sleep 1
}
apt-get install -y -qq bc >/dev/null 2>&1
essai "2. defaut du paquet" 0
essai "3. delai pose" 10s
echo "### 4. valeurs lues"; php-fpm8.4 -tt 2>&1 | grep -E "process_control_timeout"
echo "### fin"
