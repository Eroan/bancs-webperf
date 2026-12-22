#!/bin/bash
mkdir -p /tmp/w; cd /tmp/w
wp() { php -d memory_limit=1G /usr/local/bin/wp "$@"; }
i=0; until mariadb -hbanrech-db -uroot -pbanc --skip-ssl -e 'select 1' >/dev/null 2>&1; do i=$((i+1)); [ $i -lt 60 ] || exit 1; sleep 1; done
wp core download --version=7.2 --quiet; wp config create --dbname=wp --dbuser=root --dbpass=banc --dbhost=banrech-db --skip-check --quiet
wp core install --url=http://b.test --title=B --admin_user=a --admin_password=banc --admin_email=a@exemple.test --skip-email --quiet
echo "version_wp=$(wp core version)"
wp plugin install relevanssi --quiet; echo "version_relevanssi=$(wp plugin get relevanssi --field=version)"
wp eval-file /b/banc.php
