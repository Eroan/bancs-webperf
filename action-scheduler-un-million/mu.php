<?php // Banc seulement : administrateur par en-tête, requêtes et temps SQL en fin de page, part des tables d'Action Scheduler
add_filter( 'pre_wp_mail', '__return_true' );
add_filter( 'determine_current_user', function ( $u ) { return isset( $_SERVER['HTTP_X_ADMIN'] ) ? 1 : $u; }, 99 );
if ( isset( $_SERVER['HTTP_X_ADMIN'] ) && ! function_exists( 'auth_redirect' ) ) { function auth_redirect() {} }
add_filter( 'action_scheduler_queue_runner_concurrent_batches', '__return_zero' );
add_action( 'shutdown', function () { if ( ! isset( $_SERVER['HTTP_X_BANC'] ) ) { return; } $q = $GLOBALS['wpdb']->queries; $a = array_filter( $q, fn( $x ) => str_contains( $x[0], 'actionscheduler_' ) );
	printf( "\n<!-- banc %d %.2f %d %.2f fin -->", count( $q ), array_sum( array_column( $q, 1 ) ) * 1000, count( $a ), array_sum( array_column( $a, 1 ) ) * 1000 ); }, 9999 );
