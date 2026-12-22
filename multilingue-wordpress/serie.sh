#!/bin/bash
# bash serie.sh temoin|polylang|translatepress-multilingual|gtranslate : base remise à l'état initial, configuration, mesures dans brut/<ext>.jsonl
set -u; cd "$(dirname "$0")"; S=$1; O=http://127.0.0.1:${PORT:-8392}; J=brut/$S.jsonl; w() { bash run.sh wp "$@" 2>/dev/null; }
TAB='global $wpdb; foreach($wpdb->get_results("SELECT table_name t, table_rows r FROM information_schema.tables WHERE table_schema=DATABASE()") as $x) echo $x->t."=".$wpdb->get_var("SELECT COUNT(*) FROM `$x->t`")." ";'
bash run.sh remise; w rewrite flush
if [ $S = temoin ]; then echo "{\"ext\":\"$S\",\"wordpress\":\"$(w core version)\",\"tables\":\"$(w eval "$TAB")\"}" > $J; node mesure.mjs $O $S accueil=/ article=/article-1/ >> $J; exit; fi
A=$(w eval "$TAB"); w plugin install $S --activate | tail -1; V=$(w plugin get $S --field=version); bash run.sh wp eval-file /b/configurer.php $S; w rewrite flush
case $S in
polylang) P="accueil=/ article=/article-1/ accueil-fr=/fr/ article-fr=/fr/article-1-fr/";;
translatepress-multilingual) P="accueil=/ article=/article-1/ accueil-fr=/fr/ article-fr=/fr/article-1/"
  # coût de la toute première visite en français, avant et après l'enregistrement des chaînes
  curl -s $O/fr/article-2/ | grep -oE 'banc sql=[^>]*' | sed 's/^/première visite : /' | tee brut/$S-premiere.txt
  curl -s $O/fr/article-2/ | grep -oE 'banc sql=[^>]*' | sed 's/^/deuxième visite : /' | tee -a brut/$S-premiere.txt
  for u in / /article-1/; do curl -s -o /dev/null $O/fr$u; done; bash run.sh wp eval-file /b/configurer.php trp-traduire;;
gtranslate) P="accueil=/ article=/article-1/";;
esac
echo "{\"ext\":\"$S\",\"version\":\"$V\",\"wordpress\":\"$(w core version)\",\"tables_avant\":\"$A\",\"tables\":\"$(w eval "$TAB")\"}" > $J
node mesure.mjs $O $S $P >> $J
w plugin deactivate $S >/dev/null; w plugin delete $S >/dev/null
