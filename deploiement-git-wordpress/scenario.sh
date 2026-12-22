#!/bin/bash
export HOME=/tmp GIT_CONFIG_COUNT=3 GIT_CONFIG_KEY_0=user.name GIT_CONFIG_VALUE_0=banc GIT_CONFIG_KEY_1=user.email GIT_CONFIG_VALUE_1=b@exemple.test GIT_CONFIG_KEY_2=init.defaultBranch GIT_CONFIG_VALUE_2=main
wp() { php -d memory_limit=512M /usr/local/bin/wp "$@"; }
S=/tmp/source; mkdir -p $S; cd $S; wp core download --version=7.2 --quiet
C=wp-content; mkdir -p $C/uploads/2026 $C/languages $C/mu-plugins $C/themes/theme-enfant $C/plugins/extension-maison $C/plugins/extension-payante
echo m > $C/uploads/2026/photo.jpg; echo t > $C/languages/fr_FR.mo; echo '<?php // cache' > $C/object-cache.php; echo '<?php // secrets' > wp-config.php; echo '/* Theme Name: Enfant */' > $C/themes/theme-enfant/style.css
echo '<?php // v1' > $C/plugins/extension-maison/extension-maison.php; echo '<?php // payante' > $C/plugins/extension-payante/p.php; echo '<?php // maison' > $C/mu-plugins/maison-reglages.php; echo '<?php // autre' > $C/mu-plugins/hebergeur.php; echo S=1 > .env
cp /b/gitignore.txt .gitignore; git init -q; git add -A; git commit -qm 1; git clone -q --bare . /tmp/origine.git
echo "version_git=$(git --version | cut -d' ' -f3)"; echo "suivis=$(git ls-files | tr '\n' ' ')"
P="$C/uploads/2026/photo.jpg $C/plugins/extension-payante/p.php $C/languages/fr_FR.mo $C/object-cache.php wp-config.php .env wp-includes/version.php"
prod() { rm -rf /tmp/prod; cp -a $S /tmp/prod; [ "$1" = git ] && (cd /tmp/prod; git remote add origin /tmp/origine.git; git fetch -q; git branch -q -u origin/main) || rm -rf /tmp/prod/.git; }
manque() { for f in $P; do [ -e /tmp/prod/$f ] || printf '%s ' "$f"; done; echo; }
rm -rf /tmp/depot; git clone -q /tmp/origine.git /tmp/depot
prod nu; echo "temoin_manque=[$(manque)]"; rsync -a --delete --exclude .git /tmp/depot/ /tmp/prod/; echo "rsync_delete_racine_efface=$(manque)"
prod nu; touch /tmp/prod/$C/themes/theme-enfant/vieux.css; for d in themes/theme-enfant plugins/extension-maison; do rsync -a --delete /tmp/depot/$C/$d/ /tmp/prod/$C/$d/; done; echo "rsync_delete_dossiers_efface=[$(manque)] vieux.css $([ -e /tmp/prod/$C/themes/theme-enfant/vieux.css ] && echo present || echo efface)"
prod git; (cd /tmp/prod; git clean -fdq); echo "git_clean_fd_efface=[$(manque)]"
prod git; (cd /tmp/prod; git clean -fdxq); echo "git_clean_fdx_efface=$(manque)"
F=$C/plugins/extension-maison/extension-maison.php; (cd /tmp/depot; echo '<?php // v2 depot' > $F; git commit -qam 2; git push -q)
prod git; echo '<?php // v3 modifiee sur le serveur' > /tmp/prod/$F; (cd /tmp/prod; git pull -q >/tmp/s 2>&1; echo "pull_code=$?"); echo "pull_message=$(head -1 /tmp/s)"; echo "pull_fichier=$(cat /tmp/prod/$F)"
(cd /tmp/prod; git fetch -q; git reset -q --hard origin/main; echo "reset_code=$?"); echo "reset_fichier=$(cat /tmp/prod/$F)"; echo "reset_efface=[$(manque)]"
cat > /tmp/v.php <<'PHPF'
<?php require ABSPATH.'wp-admin/includes/class-wp-upgrader.php'; $u=new WP_Automatic_Updater; echo $u->is_vcs_checkout(ABSPATH)?'dépôt détecté, mises à jour automatiques coupées':'aucun dépôt';
PHPF
i=0; until mariadb -hbancgit-db -uroot -pbanc --skip-ssl -e 'select 1' >/dev/null 2>&1; do i=$((i+1)); [ $i -lt 60 ] || exit 1; sleep 1; done
cd $S; rm wp-config.php; wp config create --dbname=wp --dbuser=root --dbpass=banc --dbhost=bancgit-db --quiet --skip-check; rm $C/object-cache.php; wp core install --url=http://b.test --title=B --admin_user=a --admin_password=banc --admin_email=a@exemple.test --skip-email --quiet
echo "vcs_avec_git=$(wp eval-file /tmp/v.php)"; php -S 127.0.0.1:8099 -t $S >/dev/null 2>&1 & sleep 1; echo "git_config_servi=$(curl -s -o /dev/null -w '%{http_code}' http://127.0.0.1:8099/.git/config)"
mv .git /tmp/git-ailleurs; echo "vcs_sans_git=$(wp eval-file /tmp/v.php)"; echo FIN=1
