<?php
// Mu-plugin du banc : applique un réglage Heartbeat selon le fichier wp-content/cas.txt
$cas = trim( (string) @file_get_contents( WP_CONTENT_DIR . '/cas.txt' ) );
if ( 'interval' === $cas ) {
	add_filter( 'heartbeat_settings', function ( $s ) { $s['interval'] = 60; return $s; } );
} elseif ( 'minimal' === $cas ) {
	add_filter( 'heartbeat_settings', function ( $s ) { $s['minimalInterval'] = 60; return $s; } );
} elseif ( 'retire' === $cas ) {
	add_action( 'init', function () { wp_deregister_script( 'heartbeat' ); }, 1 );
}
