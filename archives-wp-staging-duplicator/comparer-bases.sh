#!/bin/bash
# comparer-bases.sh <base source> <base restaurée> : par table, lignes et empreinte du contenu trié par clé.
T=$(mktemp -d); nb=0; M="docker exec archwp-db"
for t in $($M mariadb -uroot -pbanc -N -e "select table_name from information_schema.tables where table_schema='$1' order by 1"); do
  nb=$((nb+1)); ex=$($M mariadb -uroot -pbanc -N -e "select count(*) from information_schema.tables where table_schema='$2' and table_name='$t'")
  [ "$ex" = 1 ] || { echo "ABSENTE $t"; continue; }
  a=$($M mariadb-dump -uroot -pbanc --no-create-info --skip-comments --skip-extended-insert --order-by-primary --hex-blob "$1" "$t" | grep '^INSERT' | LC_ALL=C sort)
  b=$($M mariadb-dump -uroot -pbanc --no-create-info --skip-comments --skip-extended-insert --order-by-primary --hex-blob "$2" "$t" | grep '^INSERT' | LC_ALL=C sort)
  na=$(printf '%s' "$a" | grep -c .); printf '%s\n' "$a" > "$T/a"; printf '%s\n' "$b" > "$T/b"; nc=$(LC_ALL=C comm -12 "$T/a" "$T/b" | grep -c .); nr=$(printf '%s' "$b" | grep -c .)
  echo "$([ "$na" = "$nc" ] && [ "$na" = "$nr" ] && echo IDENTIQUE || echo ÉCART) $t source $na restaurée $nr communes $nc"
done; echo "tables $nb"
