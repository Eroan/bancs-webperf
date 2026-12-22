<?php
/* Banc : nombre de requêtes SQL et durée de génération en commentaire de pied de page. */
add_action( 'wp_footer', function () {
	global $wpdb;
	printf( '<!-- banc sql=%d ms=%.1f -->', $wpdb->num_queries, 1000 * ( microtime( true ) - $_SERVER['REQUEST_TIME_FLOAT'] ) );
}, PHP_INT_MAX );
