<?php
// wp-content/mu-plugins/icone-svg.php : ajoute /icon.svg, retire la balise de tuile Windows
add_filter( 'site_icon_meta_tags', function ( $tags ) {
	$tags   = array_filter( $tags, fn( $t ) => ! str_contains( $t, 'msapplication-TileImage' ) );
	$tags[] = '<link rel="icon" href="/icon.svg" type="image/svg+xml" sizes="any">';
	return $tags;
} );
