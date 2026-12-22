W=/srv/www/wp-content; mkdir -p $W/uploads/wc-logs $W/uploads/backup $W/uploads/2026 $W/webtoffee_export $W/wpallexport
echo a>$W/uploads/wc-logs/a.log; echo b>$W/uploads/backup/b.zip; echo c>$W/webtoffee_export/c.csv; echo p>$W/wpallexport/e.csv; echo j>$W/uploads/2026/p.jpg; echo '<?php x();'>$W/uploads/2026/s.php; echo CMS>/srv/www/index.html
for p in 8081 8082 8083; do echo "### $p"; for u in uploads/2026/p.jpg uploads/2026/absent.gif uploads/wc-logs/a.log uploads/backup/b.zip uploads/2026/s.php webtoffee_export/c.csv wpallexport/e.csv; do echo "$(curl -s -o /dev/null -w '%{http_code}' http://127.0.0.1:$p/wp-content/$u) $u"; done; done
echo "### journal"; awk '{print $7,$9}' /var/log/nginx/banc.log | sort | uniq -c
