#!/bin/bash
# Mesure : bash run.sh ; puis essais fonctionnels : bash essai.sh. Résultats dans brut/, synthèse par synthese.py
. "$(dirname "$0")/base.sh"
wp config set RANK_MATH_REGISTRATION_SKIP true --raw >/dev/null; wp rewrite flush >/dev/null 2>&1
wp eval '\RankMath\Installer::create_tables( get_option( "rank_math_modules" ) );'
sleep 4  # opcache relit wp-config.php au bout de 2 s

# 1. Redirections actives : coût sur une page qui n'est pas redirigée
: > brut/mesures.csv
for t in A B; do
  L="0 500 5000"; [ $t = B ] && L="5000 500 0"
  for n in $L; do wp eval-file /b/charge.php "$n"; docker exec ${P}web bash /mesure.sh "$t;$n" 40 >> brut/mesures.csv; done
done
grep -q ';5000;200;[0-9.]*;[1-9]' brut/mesures.csv || { echo "témoin en échec : aucune requête sur la table des redirections"; exit 1; }
{
  echo '$ redirection d'"'"'une adresse à paramètre'; wp eval-file /b/charge.php 500
  docker exec ${P}web curl -s -o /dev/null -D - 'http://localhost/ancienne-adresse-7/?utm_source=x' | grep -iE '^(HTTP|location|x-redirect-by)'
} | tr -d '\r' | tee brut/redirection.txt

# 2. Journal 404 : limite par défaut, au fil d'adresses toutes différentes
{
  echo "limite : $(wp eval 'echo \RankMath\Helper::get_settings( "general.404_monitor_limit" );') ; mode : $(wp eval 'echo \RankMath\Helper::get_settings( "general.404_monitor_mode" );')"
  sql 'TRUNCATE wp_rank_math_404_logs'
  for n in $(seq 1 250); do
    docker exec ${P}web curl -s -o /dev/null "http://localhost/fantome-$n/"
    case $n in 1|99|100|101|102|200|201|250) echo "$n adresses 404 demandées : $(sql 'SELECT COUNT(*) FROM wp_rank_math_404_logs') lignes au journal";; esac
  done
} | tee brut/journal404.txt

python3 synthese.py
