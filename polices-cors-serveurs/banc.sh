#!/bin/bash
cd "$(dirname "$0")"; f=$(ls www/*.woff2 | head -1); n=$(basename $f); cp $f www/simple/; echo x > www/page.html
docker run -d --name edl-polices-httpd -p 127.0.0.1:18474:80 -v "$PWD/www:/usr/local/apache2/htdocs:ro" httpd:2.4.71 sh -c "sed -i 's/AllowOverride None/AllowOverride All/' conf/httpd.conf; exec httpd-foreground" >/dev/null
docker run -d --name edl-polices-nginx -p 127.0.0.1:18475:80 -v "$PWD/www:/www:ro" -v "$PWD/nginx.conf:/etc/nginx/conf.d/default.conf:ro" nginx:1.31.9 >/dev/null
sleep 3
for p in 18474 18475; do for u in $n simple/$n page.html; do for o in https://www.exemple.com https://pirate.example -; do
 echo "== $p $u Origin:$o"; curl -sI -H "Origin: $o" http://localhost:$p/$u | grep -iE '^(HTTP|access-control|vary|x-heritage|content-type)' | tr -d '\r' | paste -sd'|' -
done; done
et=$(curl -sI http://localhost:$p/simple/$n | grep -i '^etag' | cut -d' ' -f2- | tr -d '\r'); echo "304 :"; curl -sI -H "If-None-Match: $et" -H 'Origin: https://www.exemple.com' http://localhost:$p/simple/$n | grep -iE '^(HTTP|access)'
done
docker exec edl-polices-httpd httpd -v | head -1; docker exec edl-polices-nginx nginx -v
docker rm -f edl-polices-httpd edl-polices-nginx >/dev/null
# OpenLiteSpeed : .htaccess, puis contexte de la configuration
docker run -d --name edl-polices-ols -p 127.0.0.1:18476:80 litespeedtech/openlitespeed:1.9.6-lsphp84 >/dev/null; sleep 8
V=/var/www/vhosts/localhost/html; docker exec edl-polices-ols mkdir -p $V/simple; docker cp www/$n edl-polices-ols:$V/simple/$n; docker cp www/simple/.htaccess edl-polices-ols:$V/simple/.htaccess; docker cp www/simple/.htaccess edl-polices-ols:$V/.htaccess
docker exec edl-polices-ols sh -c 'cat /usr/local/lsws/conf/templates/docker.conf | head -70; /usr/local/lsws/bin/lswsctrl restart'; sleep 4
t(){ echo "== OLS $1"; curl -sI -H 'Origin: https://www.exemple.com' http://localhost:18476/simple/$n | tr -d '\r' | paste -sd'|' -; }
t htaccess
docker exec edl-polices-ols sh -c 'perl -0pi -e "s#(virtualHostConfig\s*\{)#\$1\n  context exp:^.*\\\\.(woff2|woff|ttf|otf)\\\$ {\n    location \\\$DOC_ROOT/\\\$0\n    allowBrowse 1\n    extraHeaders Access-Control-Allow-Origin: *\n  }\n#" /usr/local/lsws/conf/templates/docker.conf; grep -A8 "context exp" /usr/local/lsws/conf/templates/docker.conf; /usr/local/lsws/bin/lswsctrl restart'; sleep 4
t contexte; docker exec edl-polices-ols tail -5 /usr/local/lsws/logs/error.log
docker rm -f edl-polices-ols >/dev/null
