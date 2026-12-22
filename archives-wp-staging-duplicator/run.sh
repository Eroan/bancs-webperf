#!/bin/bash
# Banc archives-wp-staging-duplicator : bash run.sh. Conteneurs au préfixe archwp-, retirés à la fin.
set -uo pipefail
cd "$(dirname "$0")"; W=$(mktemp -d); D=$(date -u +%Y-%m-%dT%H-%M); R="brut/serie-$D.txt"
menage() { docker rm -f archwp-web archwp-db >/dev/null 2>&1; docker network rm archwp-net >/dev/null 2>&1; rm -rf "$W"; }
trap menage EXIT; menage; mkdir -p "$W" brut
wp() { docker exec -i -u www-data -e HOME=/tmp -w /var/www/html archwp-web php -d memory_limit=1024M /usr/local/bin/wp "$@"; }
sql() { docker exec -i archwp-db mariadb -uroot -pbanc "$@"; }
{
docker network create archwp-net >/dev/null
docker run -d --name archwp-db --network archwp-net --tmpfs /var/lib/mysql -e MARIADB_ROOT_PASSWORD=banc mariadb:11.4 >/dev/null
docker run -d --name archwp-web --network archwp-net wordpress:7.2-php8.4-apache >/dev/null
i=0; until docker exec archwp-db mariadb -uroot -pbanc -h127.0.0.1 -e 'select 1' >/dev/null 2>&1; do i=$((i+1)); [ $i -lt 60 ] || { echo "ÉCHEC base"; exit 1; }; sleep 1; done
docker exec archwp-web sh -c 'curl -sfo /usr/local/bin/wp https://raw.githubusercontent.com/wp-cli/builds/gh-pages/phar/wp-cli.phar && chmod +x /usr/local/bin/wp'
sql -e 'create database banc character set utf8mb4'
wp config create --dbname=banc --dbuser=root --dbpass=banc --dbhost=archwp-db --skip-check --force --quiet
wp core install --url=http://archwp-web --title=Banc --admin_user=banc --admin_password=banc --admin_email=banc@exemple.test --skip-email --quiet
for e in wp-staging:4.25.0 duplicator:5.3.1; do   # installation parfois en échec au premier essai : trois au plus
  for k in 1 2 3; do
    m=$(wp plugin install "${e%:*}" --version="${e#*:}" --activate 2>&1 < /dev/null); v=$(wp plugin get "${e%:*}" --field=version 2>/dev/null < /dev/null | tail -1)
    [ "$v" = "${e#*:}" ] && break; echo "essai $k, $e, version lue « $v » : $(printf '%s' "$m" | grep -v mysqldump | tail -2 | tr '\n' ' ')"; sleep 3
  done
  [ "$v" = "${e#*:}" ] || { echo "ÉCHEC installation $e"; exit 1; }
done
echo "TÉMOIN : WordPress $(wp core version), WP Staging $(wp plugin get wp-staging --field=version), Duplicator $(wp plugin get duplicator --field=version), $(sql -N -e 'select version()')"
for f in remplir.php sauver-wpstg.sh sauver-daf.php; do docker cp "$f" archwp-web:/tmp/ >/dev/null; done
wp eval-file /tmp/remplir.php
echo "### 1. sauvegardes"; docker exec archwp-web bash /tmp/sauver-wpstg.sh | tail -2 | sed 's/.*\(backups\/\)/\1/'; wp --user=1 eval-file /tmp/sauver-daf.php | tail -1
docker exec archwp-web sh -c 'cat /var/www/html/wp-content/uploads/wp-staging/backups/*.wpstg' > "$W/s.wpstg"; docker exec archwp-web sh -c 'cat /var/www/html/wp-content/duplicator-backups/*.daf' > "$W/a.daf"
docker exec archwp-web sh -c 'cd /var/www/html && find . -type f -print0 | xargs -0 sha256sum' | sed 's#  \./#  #' > "$W/source.sha"
echo "### 2. extraction WP Staging"; python3 -I code/extraire-wpstg.py "$W/s.wpstg" "$W/w" 2>&1; echo "code $?"; python3 comparer.py "$W/source.sha" "$W/w"
echo "### 3. extraction Duplicator"; python3 -I code/extraire-daf.py "$W/a.daf" "$W/d" 2>&1; echo "code $?"; python3 comparer.py "$W/source.sha" "$W/d"
O=$(ls -d "$W"/d/dup-installer/dup_descriptors_*)
echo "constantes DB_ vides dans orig_files/source_site_wpconfig : $(grep -cE "define\( *'DB_(NAME|USER|PASSWORD|HOST)', *'' *\)" "$O/orig_files/source_site_wpconfig") sur 4"
echo "### 4. SQL WP Staging"; python3 -I code/convertir-sql-wpstg.py "$W"/w/wp-content/uploads/wp-staging/cache/*.sql "$W/w.sql" wp_ 2>&1; echo "code $?"
sql -e 'create database banc_w character set utf8mb4'; sql banc_w < "$W/w.sql"; echo "import $?"; bash comparer-bases.sh banc banc_w
echo "options absentes hors transients : $(sql -N -e "select a.option_name from banc.wp_options a left join banc_w.wp_options b using(option_name) where b.option_name is null and a.option_name not like '\_transient\_%' and a.option_name not like '\_site\_transient\_%'" | tr '\n' ' ')"
echo "### 5. SQL Duplicator"; python3 -I code/assembler-sql-duplicator.py "$O" "$W/d.sql" 2>&1; echo "code $?"
sql -e 'create database banc_d character set utf8mb4'; sql banc_d < "$W/d.sql"; echo "import $?"; bash comparer-bases.sh banc banc_d
echo "### 6. archives abîmées (code 1 attendu)"; mkdir "$W/x"; python3 abimer.py "$W/s.wpstg" "$W/x"; python3 abimer.py "$W/a.daf" "$W/x"
for f in "$W"/x/*; do case "$f" in *.wpstg) s=extraire-wpstg.py ;; *) s=extraire-daf.py ;; esac
  m=$(python3 -I code/$s "$f" "$W/sortie/a/b" 2>&1); c=$?; echo "$(basename "$f") : code $c ; $(printf '%s' "$m" | grep -v '^entrées\|^DupArchive\|^Traceback\|^  ' | head -1 | cut -c1-110)"; rm -rf "$W/sortie/a"; done
echo "fichiers écrits hors du dossier : $(find "$W/sortie" -type f 2>/dev/null | wc -l | tr -d ' ')"
sed 's/{WPSTG_FINAL_PREFIX}/{WPSTG_NOUVEAU}/' "$W"/w/wp-content/uploads/wp-staging/cache/*.sql > "$W/m.sql"; python3 -I code/convertir-sql-wpstg.py "$W/m.sql" "$W/m2.sql" wp_ >/dev/null 2>&1; echo "marqueur SQL inconnu : code $?"
echo "### 7. restauration jusqu'à une page servie"
docker cp "$W/w" archwp-web:/tmp/site-w >/dev/null; docker cp "$W/d" archwp-web:/tmp/site-d >/dev/null
docker cp restaurer.sh archwp-web:/tmp/ >/dev/null; docker exec archwp-web bash /tmp/restaurer.sh
echo "### 8. dernier cas"
T=$(ls "$O"/db_dumps/wp_banc-h*); gunzip -c "$T" | LC_ALL=C grep -av '^("5"' | gzip > "$W/t.gz"; mv "$W/t.gz" "$T"; python3 -I code/assembler-sql-duplicator.py "$O" "$W/n.sql" 2>/dev/null; echo "ligne SQL perdue : code $?"
echo "FIN"
} > "$R" 2>&1
grep -q '^FIN$' "$R" || { echo "ÉCHEC : $R incomplet"; tail -5 "$R"; exit 1; }
echo "$R"
