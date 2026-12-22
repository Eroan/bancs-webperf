#!/bin/bash
# Exécuté dans le conteneur Debian 13 : une limite dépassée à la fois.
NL=/var/log/nginx/error.log; AL=/var/log/apache2/error.log; P=/etc/php/8.4/fpm/pool.d/www.conf; cp $P /tmp/p
mkdir -p /var/www/b /run/php; cp /b/www/* /var/www/b/; rm -f /etc/nginx/sites-enabled/* /etc/apache2/sites-enabled/*; echo 'Listen 8080' > /etc/apache2/ports.conf; echo 'ServerName localhost' > /etc/apache2/conf-enabled/nom.conf
a2dismod -q php8.4 mpm_prefork >/dev/null 2>&1; a2enmod -q mpm_event proxy_fcgi >/dev/null 2>&1; sed -i 's#^error_log.*#error_log = /var/log/fpm.log#' /etc/php/8.4/fpm/php-fpm.conf
echo "php.ini de production : $(grep -hE '^;?(upload_max_filesize|post_max_size|max_file_uploads|max_input_vars|max_input_time|memory_limit) ' /etc/php/8.4/fpm/php.ini | paste -sd'|' -)"
for t in 1 3 12; do head -c $((t*1048576)) /dev/zero > /tmp/${t}m; done
cas() { # titre ; client_max_body_size ; lignes de pool ; ligne Apache ; arguments curl
  echo; echo "### $1"; { cat /tmp/p; echo 'php_admin_flag[log_errors] = on'; echo "catch_workers_output = yes"; printf '%b\n' "$3"; } > $P
  sed "s#__TAILLE__#$2#" /b/conf/nginx.conf > /etc/nginx/sites-enabled/b; sed "s@__LIMITE__@$4@" /b/conf/apache.conf > /etc/apache2/sites-enabled/b.conf
  pkill -x php-fpm8.4; pkill -x nginx; pkill -x apache2; sleep .7; : > /var/log/fpm.log; : > $NL; : > $AL; php-fpm8.4 -D; nginx; apache2ctl start; sleep 1; shift 4
  echo "nginx  : $(curl -s -m 10 -w ' [%{http_code}]' "$@" http://127.0.0.1/envoi.php | tr '\n' ' ' | sed 's/<[^>]*>//g' | tr -s ' ' | cut -c1-200)"
  echo "Apache : $(curl -s -m 10 -w ' [%{http_code}]' "$@" http://127.0.0.1:8080/envoi.php | tr '\n' ' ' | sed 's/<[^>]*>//g' | tr -s ' ' | cut -c1-260)"
  grep -hoE '(client intended.*bytes|PHP message: .*Unknown on line 0|AH[0-9]+: .*)' $NL $AL | grep -vE 'AH00(489|094|292)' | sort -u | cut -c1-260
}
F() { echo "-F a=1 -F b=2 -F f=@/tmp/$1"; }; H='php_admin_value[upload_max_filesize] = 64M\nphp_admin_value[post_max_size] = 64M'
cas "1. témoin : 1 Mo, limites larges" 64m "$H" "" $(F 1m)
cas "2. 3 Mo, limite du serveur web à 2 Mo" 2m "$H" "LimitRequestBody 2097152" $(F 3m)
cas "3. 3 Mo, upload_max_filesize 2M" 64m 'php_admin_value[upload_max_filesize] = 2M\nphp_admin_value[post_max_size] = 64M' "" $(F 3m)
cas "4. 12 Mo, post_max_size 8M" 64m 'php_admin_value[upload_max_filesize] = 64M\nphp_admin_value[post_max_size] = 8M' "" $(F 12m)
cas "5. 1 500 champs, max_input_vars par défaut (1000)" 64m "$H" "" --data "$(for i in $(seq 1500); do printf 'c%s=1&' $i; done | sed 's/&$//')"
cas "6. php.ini de production, 3 Mo, nginx sans client_max_body_size" 1m "" "" $(F 3m)
echo; echo "### 7. Apache : LimitRequestBody 2097152, 3 Mo, selon le contexte et le gestionnaire"
a() { sed "s@__LIMITE__@@; s@Require all granted@Require all granted\n$1@" /b/conf/apache.conf > /etc/apache2/sites-enabled/b.conf; [ -n "$2" ] && sed -i "s@DocumentRoot.*@&\n$2@" /etc/apache2/sites-enabled/b.conf; pkill -x apache2; sleep .7; : > $AL; apache2ctl start; sleep 1; }
e() { curl -s -m 10 -o /tmp/r -w '%{http_code}' -F a=1 -F b=2 -F f=@/tmp/3m "http://127.0.0.1:8080/$1"; echo " $(tr '\n' ' ' < /tmp/r | sed 's/<[^>]*>//g' | cut -c1-90)"; }
a "" "LimitRequestBody 2097152"; echo "VirtualHost, PHP-FPM : $(e envoi.php)"; a "LimitRequestBody 2097152" ""; echo "Directory, PHP-FPM   : $(e envoi.php)"; grep -oE 'AH[0-9]+: .*' $AL | grep -vE 'AH00(489|094|292)' | sort -u | cut -c1-200
printf 'LimitRequestBody 2097152\n' > /var/www/b/.htaccess; a "AllowOverride All" ""; echo ".htaccess, PHP-FPM   : $(e envoi.php)"; rm /var/www/b/.htaccess
pkill -x apache2; sleep .5; a2dismod -q mpm_event proxy_fcgi >/dev/null 2>&1; a2enmod -q mpm_prefork php8.4 >/dev/null 2>&1; sed 's@__LIMITE__@LimitRequestBody 2097152@; /FilesMatch/,/\/FilesMatch/d' /b/conf/apache.conf > /etc/apache2/sites-enabled/b.conf; : > $AL; apache2ctl start; sleep 1; echo "VirtualHost, mod_php : $(e envoi.php)"; grep -oE 'AH[0-9]+: .*' $AL | grep -vE 'AH00(489|094|292|163)' | sort -u | cut -c1-200
