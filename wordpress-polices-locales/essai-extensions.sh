H=http://localhost:18473
bash wp.sh theme activate twentytwentyone --quiet
docker exec edl-polices-wp sh -c 'cat > wp-content/mu-plugins/gf.php <<"X"
<?php
add_action("wp_enqueue_scripts",function(){
 wp_enqueue_style("gf2","https://fonts.googleapis.com/css2?family=Inter:wght@400;700&display=swap",array(),null);
 wp_enqueue_style("gf1","https://fonts.googleapis.com/css?family=Poppins:400,600",array(),null);
});
add_action("wp_head",function(){ echo "<link rel=\"preconnect\" href=\"https://fonts.gstatic.com\" crossorigin>\n<style>@import url(\"https://fonts.googleapis.com/css2?family=Lora&display=swap\");</style>\n"; });
X
chown 33:33 wp-content/mu-plugins/gf.php'
etat(){ curl -s $H/ > /dev/null; sleep 4; curl -s $H/ > $1.html; echo "-- $1 : restes Google"; grep -oE '(https?:)?//fonts\.(googleapis|gstatic)\.com[^"'"'"' )]*' $1.html | sort | uniq -c; echo "-- feuilles locales"; grep -oE "href=['\"][^'\"]*(omgf|/fonts/)[^'\"]*" $1.html; }
etat sans-extension
bash wp.sh plugin install host-webfonts-local --activate 2>&1 | tail -1; etat omgf
docker exec edl-polices-wp sh -c 'cd wp-content/uploads; find omgf -type f -exec ls -l {} \; | awk "{print \$5,\$9}"; for f in $(find omgf -name "*.css"); do echo "## $f"; head -c 900 $f; done'
bash wp.sh plugin list --fields=name,version,status; bash wp.sh plugin deactivate host-webfonts-local --quiet
bash wp.sh plugin install local-google-fonts --activate 2>&1 | tail -1; etat local-google-fonts-defaut
bash wp.sh option get local_google_fonts --format=json; bash wp.sh option update local_google_fonts '{"auto_load":"1"}' --format=json --quiet; etat local-google-fonts-auto
docker exec edl-polices-wp sh -c 'cd wp-content/uploads; ls; find fonts -type f -exec ls -l {} \; | awk "{print \$5,\$9}" | head -40'
bash wp.sh plugin list --fields=name,version,status
echo "== wp_preload_resources"
docker exec edl-polices-wp sh -c 'cat > wp-content/mu-plugins/pre.php <<"X"
<?php
add_filter( "wp_preload_resources", function ( $ressources ) {
	$ressources[] = array(
		"href"        => get_theme_file_uri( "fonts/inter-variable.woff2" ),
		"as"          => "font",
		"type"        => "font/woff2",
		"crossorigin" => "anonymous",
	);
	return $ressources;
} );
X'
curl -s http://localhost:18473/ | grep -n "preload\|rel=.stylesheet" | cut -c1-230 | head -6
