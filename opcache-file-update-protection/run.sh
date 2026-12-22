#!/bin/bash
# Rejoue le banc. Prérequis : Docker. Apache + mod_php, un conteneur par réglage.
set -euo pipefail
cd "$(dirname "$0")"; mkdir -p brut; : > brut/protection.tsv; : > brut/sonde.txt
P=edl-obs-opc
menage(){ docker rm -f $P >/dev/null 2>&1 || true; }
trap menage EXIT
demarrer(){ # $1 = réglages ini
  menage
  docker run -d --name $P php:8.4-apache sh -c 'docker-php-ext-install opcache >/dev/null 2>&1; exec apache2-foreground' >/dev/null
  docker exec $P sh -c "until [ -f /usr/local/etc/php/conf.d/docker-php-ext-opcache.ini ]; do sleep 1; done; printf '%b' '$1' > /usr/local/etc/php/conf.d/zz-banc.ini"
  docker cp sonde.php $P:/var/www/html/sonde.php >/dev/null
  docker cp etat.php $P:/var/www/html/etat.php >/dev/null
  docker exec $P touch -d '1 hour ago' /var/www/html/sonde.php /var/www/html/etat.php
  for i in $(seq 1 60); do docker exec $P curl -fs -o /dev/null http://127.0.0.1/etat.php 2>/dev/null && break; sleep 1; done
  docker exec $P apachectl graceful >/dev/null 2>&1; sleep 2
}
lire(){ docker exec $P curl -s "http://127.0.0.1/$1"; }
for prot in 2 0; do
  demarrer "opcache.enable=1\nopcache.file_update_protection=$prot\n"
  # Fichier écrit à l'instant : cinq requêtes dans la foulée, puis cinq après 3 s.
  docker exec $P sh -c "echo '<?php echo 1;' > /var/www/html/neuf.php; for i in 1 2 3 4 5; do curl -s -o /dev/null http://127.0.0.1/neuf.php; done"
  printf '%s\tfichier de moins de 2 s, après 5 requêtes\t%s\n' "$prot" "$(lire 'etat.php?f=neuf.php')" >> brut/protection.tsv
  sleep 3
  docker exec $P sh -c 'for i in 1 2 3 4 5; do curl -s -o /dev/null http://127.0.0.1/neuf.php; done'
  printf '%s\tmême fichier, 3 s plus tard, après 5 autres requêtes\t%s\n' "$prot" "$(lire 'etat.php?f=neuf.php')" >> brut/protection.tsv
  docker exec $P sh -c "echo '<?php echo 2;' > /var/www/html/copie.php; touch -d '1 hour ago' /var/www/html/copie.php; for i in 1 2 3 4 5; do curl -s -o /dev/null http://127.0.0.1/copie.php; done"
  printf '%s\tfichier neuf à date de modification ancienne (rsync -t, archive), après 5 requêtes\t%s\n' "$prot" "$(lire 'etat.php?f=copie.php')" >> brut/protection.tsv
done
for cas in "ordinaire|" "fonctions d'état interdites|disable_functions=opcache_get_status,opcache_get_configuration\n" "OPcache éteint|opcache.enable=0\n"; do
  demarrer "opcache.enable=1\n${cas#*|}"; lire sonde.php >/dev/null; { echo "### ${cas%%|*}"; lire sonde.php; echo; } >> brut/sonde.txt
done
docker exec $P php -r 'echo PHP_VERSION;' > brut/version.txt
python3 synthese.py
