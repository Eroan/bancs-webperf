<?php
/* mu-plugin de mesure : requêtes SQL visant la table des redirections de Rank Math, leur durée, mémoire de pointe. */
add_action( 'template_redirect', function () { ob_start(); }, 0 );
add_action( 'shutdown', function () {
	global $wpdb;
	if ( headers_sent() || defined( 'WP_CLI' ) ) { return; }
	$n = 0; $s = 0;
	foreach ( (array) $wpdb->queries as $q ) {
		if ( preg_match( '/^\s*SELECT.*rank_math_redirections(?!_cache)/is', $q[0] ) ) { $n++; $s += $q[1]; }
	}
	header( 'X-Banc: ' . $n . ';' . round( $s * 1000, 2 ) . ';' . memory_get_peak_usage() );
}, 0 );
