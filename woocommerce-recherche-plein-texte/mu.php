<?php // Banc seulement : connexion par en-tête, durée et requêtes SQL écrites en fin de page, aucun courriel.
add_filter( 'pre_wp_mail', '__return_true' );
function auth_redirect() { if ( ! isset( $_SERVER['HTTP_X_BANC'] ) ) { status_header( 403 ); exit; } }
add_filter( 'determine_current_user', function ( $u ) { return isset( $_SERVER['HTTP_X_BANC'] ) ? (int) $_SERVER['HTTP_X_BANC'] : $u; }, 99 );
add_action( 'shutdown', function () { if ( isset( $_SERVER['HTTP_X_BANC'] ) ) { printf( "\n<!-- banc %.1f ms %d requetes -->", ( microtime( true ) - $_SERVER['REQUEST_TIME_FLOAT'] ) * 1000, $GLOBALS['wpdb']->num_queries ); } }, 9999 );
add_action( 'init', function () {
	if ( empty( $_GET['cree'] ) || ! isset( $_SERVER['HTTP_X_BANC'] ) ) { return; }
	$p = wc_get_products( array( 'limit' => 2 ) ); $a = microtime( true ); $q = $GLOBALS['wpdb']->num_queries;
	$o = wc_create_order( array( 'customer_id' => 5 ) ); foreach ( $p as $x ) { $o->add_product( $x, 1 ); }
	$o->set_billing_email( 'nouveau@example.test' ); $o->set_billing_first_name( 'Nora' ); $o->set_billing_last_name( 'Nouvelle' ); $o->calculate_totals(); $o->set_status( 'processing' ); $o->save();
	printf( '<!-- banc %.1f ms %d requetes -->', ( microtime( true ) - $a ) * 1000, $GLOBALS['wpdb']->num_queries - $q ); exit;
}, 99 );
