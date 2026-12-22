#!/bin/bash
cd "$(dirname "$0")" && . ./commun.sh
# .user.ini relu avec retard par PHP-FPM : que se passe-t-il quand la ligne auto_prepend_file ET le fichier visé partent ensemble ?
C=edl-securite-fpm1
docker run -d --name $C php:8.4-fpm-alpine sh -c 'printf "user_ini.cache_ttl=20\n" > /usr/local/etc/php/conf.d/zz.ini; sed -i "s,^pm = .*,pm = static,;s,^pm.max_children = .*,pm.max_children = 1," /usr/local/etc/php-fpm.d/www.conf; exec php-fpm' >/dev/null
docker exec $C apk add -q fcgi; docker exec $C sh -c 'cd /var/www/html; echo "<?php echo defined(\"PRE\")?\"prepend \":\"sans prepend \";" > index.php; echo "<?php define(\"PRE\",1);" > wordfence-waf.php; printf "; Wordfence WAF\nauto_prepend_file = \x27/var/www/html/wordfence-waf.php\x27\n; END Wordfence WAF\n" > .user.ini; php -v | head -1; php -n -r "echo \"valeur par défaut user_ini.cache_ttl : \".ini_get(\"user_ini.cache_ttl\").\"\n\";"; php-fpm -n -i 2>/dev/null | grep user_ini'
q(){ docker exec $C sh -c 'SCRIPT_FILENAME=/var/www/html/index.php SCRIPT_NAME=/index.php DOCUMENT_ROOT=/var/www/html REQUEST_METHOD=GET cgi-fcgi -bind -connect 127.0.0.1:9000 2>&1' | grep -oE "^Status: [0-9]+|sans prepend|prepend |Failed opening required" | tr '\n' ' '; }
sleep 1; echo "avant : $(q)"
docker exec $C sh -c 'rm /var/www/html/.user.ini /var/www/html/wordfence-waf.php'; for i in 0 5 10 15 20 25; do echo "suppression des deux, +${i}s : $(q)"; sleep 5; done
docker exec $C sh -c 'cd /var/www/html; echo "<?php define(\"PRE\",1);" > wordfence-waf.php; printf "auto_prepend_file = \x27/var/www/html/wordfence-waf.php\x27\n" > .user.ini'; sleep 21; q >/dev/null; echo "remis : $(q)"
docker exec $C rm /var/www/html/.user.ini; echo "ligne retirée seule, tout de suite : $(q)"; sleep 21; echo "ligne retirée seule, délai passé : $(q)"; docker exec $C rm /var/www/html/wordfence-waf.php; echo "puis fichier supprimé : $(q)"
docker rm -f $C >/dev/null
