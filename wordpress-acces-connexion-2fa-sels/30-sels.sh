#!/bin/bash
cd "$(dirname "$0")" && . ./commun.sh
P=edl-securite; W="docker exec -u www-data -e HOME=/tmp $P-wp wp"; U=http://localhost:8971
log(){ rm -f $1; curl -s -o /dev/null -c $1 $U/wp-login.php; curl -s -o /dev/null -b $1 -c $1 -d "log=$2&pwd=$3&testcookie=1" $U/wp-login.php; }
adm(){ curl -s -o /dev/null -w '%{http_code}' -b $1 $U/wp-admin/profile.php; }
S=$(mktemp); T=$(mktemp); log $S adm2 $MDP; log $T edit2 $MDP
AP=$($W user application-password create adm2 sel --porcelain)
echo "avant : adm2 $(adm $S), edit2 $(adm $T), jetons adm2 : $($W user session list adm2 --format=count), application $(curl -s -o /dev/null -w '%{http_code}' -u "adm2:$AP" "$U/?rest_route=/wp/v2/users/me")"
docker exec $P-wp sh -c 'grep -cE "AUTH_KEY|SALT|_KEY" wp-config.php; grep -E "AUTH_KEY" wp-config.php | head -2 | sed -E "s/[0-9a-f]{20,}/<valeur>/g"; md5sum wp-config.php'
echo "-- shuffle-salts"; $W config shuffle-salts; docker exec $P-wp sh -c 'md5sum wp-config.php; php -l wp-config.php | head -1; grep -c "getenv_docker(.WORDPRESS_AUTH_KEY" wp-config.php'
echo "après sels : adm2 $(adm $S), edit2 $(adm $T), jetons adm2 : $($W user session list adm2 --format=count), application $(curl -s -o /dev/null -w '%{http_code}' -u "adm2:$AP" "$U/?rest_route=/wp/v2/users/me")"
log $S adm2 $MDP; log $T edit2 $MDP; echo "reconnexion : $(adm $S) $(adm $T)"
echo "-- fermer toutes les sessions"; for id in $($W user list --field=ID); do $W user session destroy $id --all; done
echo "après fermeture : $(adm $S) $(adm $T) ; jetons restants : $($W db query "SELECT COUNT(*) FROM wp_usermeta WHERE meta_key='session_tokens'" --skip-column-names 2>&1 | tail -1) ; application $(curl -s -o /dev/null -w '%{http_code}' -u "adm2:$AP" "$U/?rest_route=/wp/v2/users/me")"
echo "-- mots de passe d'application"; $W user application-password list adm2 --fields=uuid,name --format=count; $W user application-password delete adm2 --all; echo "application $(curl -s -o /dev/null -w '%{http_code}' -u "adm2:$AP" "$U/?rest_route=/wp/v2/users/me")"
log $S adm2 $MDP; echo "-- changer le mot de passe seul ; session avant $(adm $S)"; $W user reset-password adm2 --skip-email; echo "session après : $(adm $S), jetons : $($W user session list adm2 --format=count)"
echo "-- lien de réinitialisation demandé avant le changement de sels"; K=$($W eval 'echo get_password_reset_key(get_user_by("login","edit2"));'); $W config shuffle-salts >/dev/null; $W eval 'echo is_wp_error(check_password_reset_key(getenv("K"),"edit2"))?"refusé":"accepté","\n";' ; docker exec -u www-data -e HOME=/tmp -e K=$K $P-wp wp eval 'echo is_wp_error(check_password_reset_key(getenv("K"),"edit2"))?"refusé":"accepté","\n";'
