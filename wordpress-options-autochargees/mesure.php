<?php
/* mu-plugin de mesure du banc : relance un chargement à froid des options autochargées et publie les témoins. */
add_action( 'init', function () {
	if ( defined( 'WP_CLI' ) ) { return; }
	wp_cache_delete( 'alloptions', 'options' );
	$t = hrtime( true );
	$o = wp_load_alloptions();
	$ms = ( hrtime( true ) - $t ) / 1e6;
	$n = 0;
	foreach ( $o as $v ) { $n += strlen( $v ); }
	$GLOBALS['banc'] = array( round( $ms, 3 ), count( $o ), $n );
}, 0 );
add_action( 'template_redirect', function () { ob_start(); }, 0 );
add_action( 'shutdown', function () {
	if ( empty( $GLOBALS['banc'] ) || headers_sent() ) { return; }
	header( 'X-Banc: ' . implode( ';', $GLOBALS['banc'] ) . ';' . memory_get_peak_usage() );
}, 0 );
