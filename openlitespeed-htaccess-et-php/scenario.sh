#!/bin/bash
# Exécuté dans le conteneur OpenLiteSpeed officiel. Vérifie ce que le .htaccess commande, quand il est relu, et ce que fait un redémarrage doux.
R=/usr/local/lsws; H=/var/www/vhosts/localhost/html; U=http://127.0.0.1; cat $R/VERSION; echo
mkdir -p $H/{img,secret,wp-content/uploads,sous}; cp /b/www/*.php $H/; for f in img/a.png secret/note.txt wp-content/uploads/x.jpg sous/s.txt cible.txt cible2.txt; do echo "$f" > $H/$f; done; echo '<?php echo "PHP execute";' > $H/wp-content/uploads/x.php; echo '{"a":1}' > $H/secret.json; rm -f $H/.htaccess; chown -R nobody:nogroup $H 2>/dev/null
c() { curl -s -m 8 -o /tmp/o -D /tmp/h -w '%{http_code}' "$U$1"; }
doux() { $R/bin/lswsctrl restart >/dev/null 2>&1; sleep 3; }
v() { printf '%-58s attendu %-14s obtenu %s\n' "$1" "$2" "$3"; }
echo; echo "### 1. reconnaître le serveur"; c /index.php >/dev/null; grep -iE '^(server|x-powered)' /tmp/h; cat /tmp/o
echo; echo "### 2. .htaccess posé puis modifié sans redémarrage"
v "/regle sans .htaccess" 404 "$(c /regle)"
printf 'RewriteEngine On\nRewriteRule ^regle$ /cible.txt [L]\n' > $H/.htaccess; sleep 2; v "/regle, .htaccess créé, pas de redémarrage" "?" "$(c /regle)"; doux; v "/regle, après redémarrage doux" 200 "$(c /regle) $(cat /tmp/o)"
rep() { for i in $(seq 40); do curl -s "$U/regle"; done | sort | uniq -c | tr -s ' ' | paste -sd'|' -; }
echo "avant modification, 40 requêtes : $(rep)"
printf 'RewriteEngine On\nRewriteRule ^regle$ /cible2.txt [L]\n' > $H/.htaccess; sleep 2; echo "2 s après modification, sans redémarrage : $(rep)"; sleep 10; echo "12 s après : $(rep)"; doux; echo "après redémarrage doux : $(rep)"
printf 'RewriteEngine On\nRewriteRule ^interdit$ - [F]\n' > $H/sous/.htaccess; v "/sous/interdit, .htaccess de sous-dossier ajouté à chaud" "?" "$(c /sous/interdit)"; doux; v "/sous/interdit, après redémarrage" 403 "$(c /sous/interdit)"
echo; echo "### 3. directives autres que mod_rewrite"
cat > $H/.htaccess <<'H'
RewriteEngine On
RewriteBase /
RewriteRule ^base$ cible.txt [L]
RewriteRule ^wp-content/uploads/.+\.(?:php[0-9]?|phtml|phar)$ - [F,L,NC]
Redirect 301 /ancien /cible.txt
ErrorDocument 404 /cible.txt
<IfModule mod_headers.c>
Header set X-Essai oui
</IfModule>
<IfModule mod_expires.c>
ExpiresActive On
ExpiresByType image/png "access plus 1 year"
</IfModule>
<FilesMatch "\.json$">
Require all denied
</FilesMatch>
<Files "note.txt">
Order allow,deny
Deny from all
</Files>
php_value upload_max_filesize 99M
Options -Indexes
H
echo '<?php echo ini_get("upload_max_filesize");' > $H/ini.php; echo 'Require all denied' > $H/secret/.htaccess; doux
v "RewriteBase + cible relative" "?" "$(c /base)"; v "RewriteRule [F] sur uploads/x.php" 403 "$(c /wp-content/uploads/x.php)"; v "témoin uploads/x.jpg" 200 "$(c /wp-content/uploads/x.jpg)"
v "Redirect 301 (mod_alias)" "?" "$(c /ancien)"; v "ErrorDocument 404" "?" "$(c /absent) $(head -c 40 /tmp/o | tr -d '\n')"
c /cible.txt >/dev/null; v "Header set X-Essai (mod_headers)" "?" "$(grep -i x-essai /tmp/h | tr -d '\r' || true)"; c /img/a.png >/dev/null; v "ExpiresByType image/png 1 an" "?" "$(grep -iE 'cache-control|expires' /tmp/h | tr -d '\r' | paste -sd'|' -)"
v "FilesMatch .json Require all denied" "?" "$(c /secret.json)"; v "Files note.txt Deny from all" "?" "$(c /secret/note.txt)"; c /ini.php >/dev/null; v "php_value upload_max_filesize 99M" "?" "$(cat /tmp/o)"; v "témoin : fichier .htaccess lui-même" "403 ou 404" "$(c /.htaccess)"
grep -iE 'htaccess|unknown|invalid|not supported' $R/logs/error.log | sed 's/^[^]]*\] *//' | sort | uniq -c | sort -rn | head -8 | cut -c1-220
echo; echo "### 4. lsphp et OPcache"; c /opcache.php >/dev/null; cat /tmp/o; c /opcache.php >/dev/null; cat /tmp/o; ps -eo user,pid,ppid,args | grep -E 'lsphp|litespeed|openlitespeed' | grep -v grep
c "/lent.php?s=6" > /tmp/code & sleep 1.5; $R/bin/lswsctrl restart >/dev/null 2>&1; sleep 1; curl -s -m 5 $U/opcache.php; wait %1; echo "requête PHP de 6 s, redémarrage doux à 1,5 s : HTTP $(cat /tmp/code)"
curl -s $U/opcache.php
echo "-- détacher les PHP : touch de /usr/local/lsws/admin/tmp/.lsphp_restart.txt"; mkdir -p $R/admin/tmp; touch $R/admin/tmp/.lsphp_restart.txt; sleep 6; curl -s $U/opcache.php; sleep 1; curl -s $U/opcache.php
echo; echo "### 5. plus de scripts lents que de places"; grep -nE 'maxConns|LSAPI|instances|backlog' $R/conf/httpd_config.conf | head
sed -i -E 's/^([[:space:]]*maxConns[[:space:]]+).*/\12/; s/(LSAPI_CHILDREN=)[0-9]+/\12/' $R/conf/httpd_config.conf; $R/bin/lswsctrl stop >/dev/null 2>&1; sleep 2; pkill lsphp; $R/bin/lswsctrl start >/dev/null 2>&1; sleep 3; grep -nE 'maxConns|LSAPI' $R/conf/httpd_config.conf | head -4
for i in 1 2 3 4; do curl -s -o /dev/null -w "requête $i : %{http_code} en %{time_total} s\n" "$U/lent.php?s=1" & done; wait
