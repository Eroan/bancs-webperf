<?php // Banc seulement : connexion par en-tête, nombre de requêtes SQL en fin de page (sans SAVEQUERIES, qui coûte), aucun courriel.
add_filter( 'pre_wp_mail', '__return_true' );
if ( isset( $_SERVER['HTTP_X_BANC'] ) ) {
	function auth_redirect() { if ( ! (int) $_SERVER['HTTP_X_BANC'] ) { status_header( 403 ); exit; } }
	add_filter( 'determine_current_user', fn( $u ) => (int) $_SERVER['HTTP_X_BANC'] ?: $u, 99 );
	add_action( 'shutdown', function () { printf( "\n<!-- banc %d requetes %.2f mo cache %d -->", get_num_queries(), memory_get_peak_usage() / 1048576, (int) wp_using_ext_object_cache() ); }, 9999 );
}
