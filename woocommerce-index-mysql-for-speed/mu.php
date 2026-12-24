<?php // Banc seulement : connexion par en-tête, durée SQL en fin de page, aucun courriel, type de contenu « annonce ».
add_filter( 'pre_wp_mail', '__return_true' );
if ( isset( $_SERVER['HTTP_X_BANC'] ) ) {
	function auth_redirect() { if ( ! (int) $_SERVER['HTTP_X_BANC'] ) { status_header( 403 ); exit; } }
	add_filter( 'determine_current_user', fn( $u ) => (int) $_SERVER['HTTP_X_BANC'] ?: $u, 99 );
	add_action( 'shutdown', function () { $q = $GLOBALS['wpdb']->queries ?: array(); printf( "\n<!-- banc %d requetes %.2f sql -->", count( $q ), array_sum( array_column( $q, 1 ) ) * 1000 ); }, 9999 );
}
add_action( 'init', function () { register_post_type( 'annonce', array( 'public' => true, 'label' => 'Annonces' ) ); } );
