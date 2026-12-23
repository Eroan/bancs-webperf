<?php // Banc seulement : nombre de requêtes SQL en en-tête de fin de page, aucun courriel.
add_filter( 'pre_wp_mail', '__return_true' );
add_action( 'shutdown', function () { if ( isset( $_SERVER['HTTP_X_BANC'] ) ) { printf( "\n<!-- banc %d requetes -->", $GLOBALS['wpdb']->num_queries ); } }, 9999 );
