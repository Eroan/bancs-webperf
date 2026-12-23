<?php // Banc seulement : seuil choisi par cookie ou en-tête, requêtes SQL et mémoire écrites en fin de page, aucun courriel.
add_filter( 'pre_wp_mail', '__return_true' );
add_filter( 'woocommerce_ajax_variation_threshold', function () { return 'appel' === ( $_SERVER['HTTP_X_MODE'] ?? '' ) ? 0 : 100000; }, 99 );
add_action( 'shutdown', function () { if ( isset( $_SERVER['HTTP_X_BANC'] ) && empty( $_GET['wc-ajax'] ) ) { printf( "\n<!-- banc %d requetes %d octets -->", $GLOBALS['wpdb']->num_queries, memory_get_peak_usage() ); } }, 9999 );
