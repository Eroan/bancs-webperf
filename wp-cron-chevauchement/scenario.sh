#!/bin/sh
# scenario.sh <tours> : deux déclenchements à 1 s d'écart (2,2 s quand le verrou est ramené à 1 s), dans le même conteneur ; une ligne par exécution de tâche
cd /var/www/html; W="php /wp.phar --path=/var/www/html"
f() { php /var/www/html/wp-cron.php >/dev/null 2>&1; }
w() { $W cron event run --due-now >> /tmp/wp.txt 2>&1; }
z() { php /wp3.phar --path=/var/www/html cron event run --due-now >> /tmp/wp.txt 2>&1; }
v() { flock -n /tmp/banc.lock $W cron event run --due-now >> /tmp/wp.txt 2>&1; }
y() { flock -n /tmp/banc.lock php /wp3.phar --path=/var/www/html cron event run --due-now >> /tmp/wp.txt 2>&1; }
for t in $(seq 1 "$1"); do for cas in "WP-CLI 2 seul:w:" "wp-cron.php deux fois:f:f" "WP-CLI 2 deux fois:w:w" "WP-CLI 3 deux fois:z:z" "WP-CLI 2 puis wp-cron.php:w:f" "wp-cron.php puis WP-CLI 2:f:w" "WP-CLI 3 puis wp-cron.php:z:f" "wp-cron.php puis WP-CLI 3:f:z" "WP-CLI 2 deux fois avec flock:v:v" "wp-cron.php deux fois, verrou expiré:f:f" "WP-CLI 3 deux fois, verrou expiré:z:z" "WP-CLI 3 deux fois avec flock, verrou expiré:y:y"; do
  nom=${cas%%:*}; r=${cas#*:}; a=${r%%:*}; b=${r#*:}
  unset BANC_VERROU; p=1; case $nom in *expiré) export BANC_VERROU=1; p=2.2;; esac
  $W eval-file /b/prepare.php; $a & sleep $p; [ -z "$b" ] || $b & wait
  awk -v c="$nom" -v t="$t" 'NF {print c "\t" t "\t" $0}' taches.log
done; done
