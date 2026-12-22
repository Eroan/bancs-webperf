<?php
/* Banc : dégradations commandées par options, jamais en production. */
add_filter( 'nonce_life', fn( $v ) => (int) get_option( 'banc_nonce_life', 0 ) ?: $v );
add_filter( 'pre_wp_mail', function () {
	update_option( 'banc_mails', 1 + (int) get_option( 'banc_mails', 0 ), false );
	return get_option( 'banc_mail', 'ok' ) !== 'refus';
} );
add_action( 'muplugins_loaded', function () {
	$b = get_option( 'banc_bloque', '' );
	$u = $_SERVER['REQUEST_URI'] ?? '';
	if ( ( 'rest' === $b && ( str_contains( $u, '/wp-json/' ) || isset( $_GET['rest_route'] ) ) ) || ( 'ajax' === $b && str_contains( $u, 'admin-ajax.php' ) ) ) {
		http_response_code( 403 );
		exit( 'bloque' );
	}
}, 1 );
