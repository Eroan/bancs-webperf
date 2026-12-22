#!/bin/bash
# WordPress 7.2 jetable : bibliothèque de polices, OMGF, Local Google Fonts. Usage : bash monte.sh
set -u; P=edl-polices; PORT=18473; H=http://localhost:$PORT
docker network create $P-net >/dev/null
docker run -d --name $P-db --network $P-net --tmpfs /var/lib/mysql -e MARIADB_ROOT_PASSWORD=banc -e MARIADB_DATABASE=wp mariadb:11.4 >/dev/null
docker run -d --name $P-wp --network $P-net -p 127.0.0.1:$PORT:80 -v $P-html:/var/www/html -e WORDPRESS_DB_HOST=$P-db -e WORDPRESS_DB_USER=root -e WORDPRESS_DB_PASSWORD=banc -e WORDPRESS_DB_NAME=wp wordpress:7.2-php8.4-apache >/dev/null
for i in $(seq 60); do docker exec $P-db mariadb -uroot -pbanc -e 'select 1' wp >/dev/null 2>&1 && docker exec $P-wp test -f /var/www/html/wp-config.php && break; sleep 1; done
cat > wp.sh <<X
#!/bin/bash
docker run --rm -i --network $P-net --volumes-from $P-wp --user 33:33 -e HOME=/tmp -e WORDPRESS_DB_HOST=$P-db -e WORDPRESS_DB_USER=root -e WORDPRESS_DB_PASSWORD=banc -e WORDPRESS_DB_NAME=wp wordpress:cli wp "\$@"
X
bash wp.sh core install --url=$H --title=banc --admin_user=banc --admin_password=banc --admin_email=banc@example.test --skip-email
bash wp.sh core version; bash wp.sh theme list --fields=name,status,version
