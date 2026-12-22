#!/bin/bash
cd "$(dirname "$0")" && . ./commun.sh
# Authentification HTTP sur /wp-admin/ devant PHP-FPM : la location PHP doit être imbriquée, les exceptions en égalité
C=edl-securite-auth; docker network create $C-net >/dev/null; docker volume create $C-v >/dev/null
docker run -d --name $C-fpm --network $C-net -v $C-v:/w php:8.4-fpm-alpine >/dev/null
docker exec $C-fpm sh -c 'mkdir -p /w/wp-admin/css; for f in index wp-login wp-admin/index wp-admin/admin-ajax wp-admin/admin-post; do echo "<?php echo \"PHP $f\";" > /w/$f.php; done; echo "a{}" > /w/wp-admin/css/a.css'
mkdir -p auth; printf 'equipe:%s\n' "$(openssl passwd -apr1 "$MDP")" > auth/acces
printf 'include fastcgi_params; fastcgi_param SCRIPT_FILENAME $document_root$fastcgi_script_name; fastcgi_pass %s-fpm:9000;\n' $C > auth/php.inc
cat > auth/default.conf <<'N'
server { listen 81; root /w; # A. imbriquée, exceptions en égalité (forme publiée)
  location = /wp-admin/admin-ajax.php { include /etc/nginx/conf.d/php.inc; }
  location = /wp-admin/admin-post.php { include /etc/nginx/conf.d/php.inc; }
  location /wp-admin/ { auth_basic "Administration"; auth_basic_user_file /etc/nginx/conf.d/acces; index index.php; location ~ \.php$ { include /etc/nginx/conf.d/php.inc; } }
  location ~ \.php$ { include /etc/nginx/conf.d/php.inc; } }
server { listen 82; root /w; # B. sans location PHP imbriquée
  location /wp-admin/ { auth_basic "Administration"; auth_basic_user_file /etc/nginx/conf.d/acces; index index.php; }
  location ~ \.php$ { include /etc/nginx/conf.d/php.inc; } }
server { listen 83; root /w; # C. exceptions en expression régulière au niveau server
  location ~ ^/wp-admin/(admin-ajax|admin-post)\.php$ { include /etc/nginx/conf.d/php.inc; }
  location /wp-admin/ { auth_basic "Administration"; auth_basic_user_file /etc/nginx/conf.d/acces; index index.php; location ~ \.php$ { include /etc/nginx/conf.d/php.inc; } }
  location ~ \.php$ { include /etc/nginx/conf.d/php.inc; } }
N
docker run -d --name $C-ng --network $C-net -v $C-v:/w:ro -v "$PWD/auth:/etc/nginx/conf.d:ro" nginx:1.31.11 >/dev/null; sleep 2; docker exec $C-ng nginx -t 2>&1 | tail -1
for p in 81 82 83; do echo "== $p : $(grep "listen $p" auth/default.conf | sed 's/.*# //')"; for u in /wp-login.php /wp-admin/index.php /wp-admin/ /wp-admin/admin-ajax.php /wp-admin/admin-post.php /wp-admin/css/a.css; do echo "  $u : sans identité $(docker exec $C-ng curl -s -o /dev/null -w '%{http_code}' http://localhost:$p$u) ; avec $(docker exec $C-ng curl -s -u "equipe:$MDP" http://localhost:$p$u -w ' %{http_code}' | tr '\n' ' ')"; done; done
docker rm -f $C-fpm $C-ng >/dev/null; docker volume rm $C-v >/dev/null; docker network rm $C-net >/dev/null
