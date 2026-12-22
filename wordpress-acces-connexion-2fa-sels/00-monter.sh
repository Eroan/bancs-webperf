#!/bin/bash
cd "$(dirname "$0")" && . ./commun.sh
P=edl-securite
docker network create $P-net >/dev/null
docker run -d --name $P-db --network $P-net --tmpfs /var/lib/mysql -e MARIADB_ROOT_PASSWORD=$MDP -e MARIADB_DATABASE=wp mariadb:11.4 >/dev/null
docker run -d --name $P-wp --network $P-net -p 127.0.0.1:8971:80 -e WORDPRESS_DB_HOST=$P-db -e WORDPRESS_DB_USER=root -e WORDPRESS_DB_PASSWORD=$MDP -e WORDPRESS_DB_NAME=wp wordpress:7.2-php8.4-apache >/dev/null
for i in $(seq 60); do docker exec $P-db mariadb -uroot -p"$MDP" -e 'select 1' wp >/dev/null 2>&1 && docker exec $P-wp test -f wp-config.php && break; sleep 1; done
docker run --rm --entrypoint cat wordpress:cli /usr/local/bin/wp > /tmp/edl-sec-wp.phar; docker cp /tmp/edl-sec-wp.phar $P-wp:/usr/local/bin/wp; rm /tmp/edl-sec-wp.phar; docker exec $P-wp chmod 755 /usr/local/bin/wp
W="docker exec -u www-data -e HOME=/tmp $P-wp wp"
$W core install --url=http://localhost:8971 --title=Banc --admin_user=banc-admin --admin_password=$MDP --admin_email=a@example.test --skip-email
$W core version; $W --version
$W plugin install two-factor --version=0.17.0 2>&1 | tail -2
$W plugin install wp-2fa --version=4.4.0 2>&1 | tail -1
$W plugin install limit-login-attempts-reloaded --version=3.4.13 2>&1 | tail -1
$W plugin install wordfence --version=9.2.1 2>&1 | tail -1
