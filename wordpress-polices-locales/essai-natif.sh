H=http://localhost:18473
docker exec edl-polices-wp sh -c 'mkdir -p wp-content/mu-plugins; echo "<?php add_filter(\"wp_is_application_passwords_available\",\"__return_true\");" > wp-content/mu-plugins/banc.php; chown -R 33:33 wp-content/mu-plugins'
bash wp.sh post list --post_type=wp_font_family --format=ids | xargs -n1 bash wp.sh post delete --force 2>/dev/null
M=$(bash wp.sh user application-password create banc banc$RANDOM --porcelain)
for t in twentytwentyfive twentytwentyone; do
 echo "== $t"; bash wp.sh theme activate $t --quiet
 python3 natif.py $H "$M" $1 $t
 curl -s $H/ > $t.html; grep -n 'font-face{font-family:Inter' $t.html | cut -c1-260; grep -c 'as=.font' $t.html
done
docker exec edl-polices-wp sh -c 'ls -la wp-content/uploads/fonts'
