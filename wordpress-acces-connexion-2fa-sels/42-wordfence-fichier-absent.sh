#!/bin/bash
cd "$(dirname "$0")" && . ./commun.sh
# Fichier wordfence-waf.php absent, bloc .htaccess resté : la panne attend la relecture d'OPcache ; puis réparation
P=edl-securite; U=http://localhost:8971
page(){ curl -s -o /tmp/edl-b -w '%{http_code}' $U/; echo " $(wc -c < /tmp/edl-b | tr -d ' ') octets, $(grep -c '</html>' /tmp/edl-b) </html>"; }
docker exec -i $P-wp sh -c 'echo "<?php" > wordfence-waf.php; cat >> .htaccess' < waf.htaccess; sleep 3; echo "bloc et fichier en place : $(page)"
docker exec $P-wp rm wordfence-waf.php; for i in 0 1 2 3 4 5; do echo "fichier retiré, +${i}s : $(page)"; sleep 1; done; docker logs --since 6s $P-wp 2>&1 | grep -oE "PHP Fatal error.*" | cut -c1-170 | tail -1
docker exec $P-wp sh -c 'echo "<?php" > wordfence-waf.php'; sleep 1; echo "fichier vide recréé : $(page)"
docker exec $P-wp sh -c 'sed -i "/# Wordfence WAF/,/# END Wordfence WAF/d" .htaccess; rm wordfence-waf.php'; sleep 3; echo "bloc puis fichier retirés : $(page)"
