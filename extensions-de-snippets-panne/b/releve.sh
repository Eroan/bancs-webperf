# Relevé des extraits actifs sans charger l'extension : sh releve.sh <extension>
wp() { php -d memory_limit=768M /usr/local/bin/wp --allow-root "$@"; }
case $1 in
  insert-headers-and-footers) wp db query "SELECT ID, post_status, post_title FROM $(wp db prefix)posts WHERE post_type = 'wpcode'" --skip-ssl;;
  code-snippets) wp db query "SELECT id, active, scope, name FROM $(wp db prefix)snippets" --skip-ssl;;
  easy-code-manager) grep -l '^\* @status: published' wp-content/fluent-snippet-storage/*.php;;
esac
