#!/bin/bash
# Banc : MD5() retiré de MySQL 9.6. Montée sur place d'un dossier de données 8.4 vers 9.7, cas par cas.
# Aucun temps mesuré : pas de garde de repos. Conteneurs et volumes préfixés, retirés en fin de cas.
set -u
B="$(cd "$(dirname "$0")" && pwd)"; P=banc-md5-
AVANT=${AVANT:-mysql:8.4}; APRES=${APRES:-mysql:9.7}; MARIA=${MARIA:-mariadb:lts}
rm -rf "$B/brut"; mkdir -p "$B/brut"

menage() {
  for n in $(docker ps -aq --filter "name=^$P"); do docker rm -f "$n" >/dev/null; done
  for v in $(docker volume ls -q --filter "name=^$P"); do docker volume rm "$v" >/dev/null; done
}
trap menage EXIT; menage

demarre() { # nom image volume → 0 si prêt, 1 si arrêté ou muet en 90 s
  docker run -d --name "$P$1" -v "$P$3:/var/lib/mysql" -e MYSQL_ALLOW_EMPTY_PASSWORD=1 "$2" >/dev/null
  i=0
  while [ $i -lt 90 ]; do
    [ "$(docker inspect -f '{{.State.Running}}' "$P$1")" = true ] || return 1
    docker exec "$P$1" mysql -h127.0.0.1 -uroot -N -e 'select 1' >/dev/null 2>&1 && return 0
    i=$((i+1)); sleep 1
  done
  return 1
}
q() { # conteneur, étiquette, requête : une ligne « étiquette | OK ou ERREUR | sortie »
  s=$(docker exec -i "$P$1" mysql -h127.0.0.1 -uroot -N banc 2>&1 <<<"$3"); c=$?
  s=$(echo "$s" | tr '\n\t' '  ' | cut -c1-220)
  if [ $c = 0 ]; then echo "$2 | OK | $s"; else echo "$2 | ERREUR | $s"; fi
}

prepare() { # cas : dossier de données 8.4 arrêté proprement
  demarre "v84-$1" "$AVANT" "$1" || { echo "préparation en échec"; exit 1; }
  docker exec "$P""v84-$1" mysql -h127.0.0.1 -uroot -e 'create database banc'
  docker exec -i "$P""v84-$1" mysql -h127.0.0.1 -uroot banc < "$B/cas/$1.sql" || exit 1
  q "v84-$1" "temoin 8.4 : select md5('a')" "select version(), md5('a')"
  q "v84-$1" "detection avant montee" "$(cat "$B/detection.sql")"
  docker stop -t 60 "$P""v84-$1" >/dev/null; docker rm "$P""v84-$1" >/dev/null
}

requetes() { # conteneur, cas, suffixe
  n=0
  while IFS= read -r l; do [ -n "$l" ] && q "$1" "$3 : $l" "$l"; done < "$B/cas/$2.requetes"
}

for cas in requetes colonne-generee index-fonctionnel contrainte-check valeur-par-defaut corrige-avant; do
  {
    echo "# cas $cas"
    prepare "$cas"
    if demarre "v97-$cas" "$APRES" "$cas"; then
      echo "demarrage apres montee | OK | $(docker exec "$P""v97-$cas" mysql -h127.0.0.1 -uroot -N -e 'select version()' 2>/dev/null)"
      requetes "v97-$cas" "$cas" "sans composant"
      q "v97-$cas" "installation du composant" "install component 'file://component_classic_hashing'"
      requetes "v97-$cas" "$cas" "avec composant"
      docker restart -t 60 "$P""v97-$cas" >/dev/null; i=0
      until docker exec "$P""v97-$cas" mysql -h127.0.0.1 -uroot -N -e 'select 1' >/dev/null 2>&1 || [ $i -ge 60 ]; do i=$((i+1)); sleep 1; done
      q "v97-$cas" "apres redemarrage : select md5('a')" "select md5('a'), sha1('a')"
      docker rm -f "$P""v97-$cas" >/dev/null
    else
      echo "demarrage apres montee | ERREUR | $(docker logs "$P""v97-$cas" 2>&1 | grep '\[ERROR\]' | sed 's/^[^[]*//' | tail -3 | tr '\n' ' ' | cut -c1-420)"
      docker rm -f "$P""v97-$cas" >/dev/null
      if demarre "retour-$cas" "$AVANT" "$cas"; then q "retour-$cas" "retour en 8.4 sur les memes donnees" "select version(), count(*) from t"
      else echo "retour en 8.4 sur les memes donnees | ERREUR | $(docker logs "$P""retour-$cas" 2>&1 | grep '\[ERROR\]' | sed 's/^[^[]*//' | tail -2 | tr '\n' ' ' | cut -c1-300)"; fi
      docker rm -f "$P""retour-$cas" >/dev/null
    fi
    docker volume rm "$P$cas" >/dev/null
  } > "$B/brut/$cas.txt" 2>&1
  tail -1 "$B/brut/$cas.txt" | cut -c1-120
done

{ # import d'un export 8.4 à colonne générée dans un 9.7 neuf, puis témoin MariaDB
  echo "# cas import-et-mariadb"
  demarre src "$AVANT" src; docker exec "$P"src mysql -h127.0.0.1 -uroot -e 'create database banc'
  docker exec -i "$P"src mysql -h127.0.0.1 -uroot banc < "$B/cas/colonne-generee.sql"
  docker exec "$P"src mysqldump -h127.0.0.1 -uroot banc > "$B/brut/export.sql" 2>/dev/null
  demarre neuf "$APRES" neuf; docker exec "$P"neuf mysql -h127.0.0.1 -uroot -e 'create database banc'
  for c in sans avec; do
    [ $c = avec ] && docker exec "$P"neuf mysql -h127.0.0.1 -uroot -e "install component 'file://component_classic_hashing'"
    s=$(docker exec -i "$P"neuf mysql -h127.0.0.1 -uroot banc < "$B/brut/export.sql" 2>&1); r=$?
    if [ $r = 0 ]; then echo "import de l'export 8.4, $c composant | OK | $s"; else echo "import de l'export 8.4, $c composant | ERREUR | $(echo "$s" | tail -1)"; fi
  done
  docker run -d --name "$P"maria -e MARIADB_ALLOW_EMPTY_ROOT_PASSWORD=1 "$MARIA" >/dev/null; i=0
  until docker exec "$P"maria mariadb -h127.0.0.1 -uroot -N -e 'select 1' >/dev/null 2>&1 || [ $i -ge 60 ]; do i=$((i+1)); sleep 1; done
  echo "temoin MariaDB : select md5('a') | OK | $(docker exec "$P"maria mariadb -h127.0.0.1 -uroot -N -e "select version(), md5('a')" 2>&1)"
} > "$B/brut/import-et-mariadb.txt" 2>&1
rm -f "$B/brut/export.sql"
python3 "$B/synthese.py"
