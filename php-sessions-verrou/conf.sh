#!/bin/bash
# $1 : hôte Redis
rm -f /usr/local/etc/php-fpm.d/*.conf; mkdir -p /tmp/sess; chmod 777 /tmp/sess
pool() { printf '[%s]\nuser=www-data\ngroup=www-data\nlisten=127.0.0.1:%s\npm=static\npm.max_children=5\n%s\n' "$1" "$2" "$3" > /usr/local/etc/php-fpm.d/$1.conf; printf 'server { listen %s; root /www; location ~ \\.php$ { include fastcgi_params; fastcgi_param SCRIPT_FILENAME $document_root$fastcgi_script_name; fastcgi_pass 127.0.0.1:%s; } }\n' "$4" "$2" >> /etc/nginx/conf.d/banc.conf; }
: > /etc/nginx/conf.d/banc.conf; rm -f /etc/nginx/sites-enabled/default
pool fichiers 9001 'php_value[session.save_path]=/tmp/sess' 8081
pool redis 9002 "php_value[session.save_handler]=redis
php_value[session.save_path]=tcp://$1:6379" 8082
pool redisv 9003 "php_value[session.save_handler]=redis
php_value[session.save_path]=tcp://$1:6379
php_admin_value[redis.session.locking_enabled]=1" 8083
printf '[global]\nerror_log=/tmp/fpm.log\n' > /usr/local/etc/php-fpm.d/00-global.conf
printf 'log_errors=1\ndisplay_errors=0\n' > /usr/local/etc/php/conf.d/zz.ini
php-fpm -D; nginx
