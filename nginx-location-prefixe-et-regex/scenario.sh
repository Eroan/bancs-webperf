W=/srv/www/wp-content; mkdir -p $W/uploads/wc-logs $W/uploads/backup $W/webtoffee_export $W/wpallexport $W/uploads/2026
echo journal > $W/uploads/wc-logs/a.log; echo zip > $W/uploads/backup/b.zip; echo client > $W/webtoffee_export/c.csv; echo pdf > $W/webtoffee_export/d.pdf
echo photo > $W/uploads/2026/p.jpg; echo '<?php secret();' > $W/uploads/2026/s.php
echo "### codes attendus : p.jpg 200 partout (temoin), les autres 403"
n=0; while read -r nom; do p=$((8081+n)); n=$((n+1)); printf '%-28s' "$nom"
 for u in uploads/2026/p.jpg uploads/wc-logs/a.log uploads/backup/b.zip webtoffee_export/c.csv webtoffee_export/d.pdf uploads//wc-logs/a.log uploads/%77c-logs/a.log uploads/2026/s.php; do
 printf ' %s=%s' "${u#uploads/}" "$(curl -s -o /dev/null -w '%{http_code}' --path-as-is http://127.0.0.1:$p/wp-content/$u)"; done; echo; done < /srv/cas.txt
echo "### corps de s.php sous B"; curl -s http://127.0.0.1:8082/wp-content/uploads/2026/s.php
