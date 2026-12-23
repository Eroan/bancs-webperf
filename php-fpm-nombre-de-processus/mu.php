<?php
/* mu-plugin du banc. ?attente=N : la page attend N ms (service extérieur) avant de se calculer. */
if ( isset( $_GET['attente'] ) ) { usleep( 1000 * (int) $_GET['attente'] ); }
if ( trim( (string) @file_get_contents( '/var/www/html/mode.txt' ) ) !== 'visite' && ! defined( 'DISABLE_WP_CRON' ) ) { define( 'DISABLE_WP_CRON', true ); }
/* Tâche planifiée du banc : 1 s de calcul, journalisée avec le processus et le SAPI qui l'exécutent. */
add_action( 'banc_tache', function ( $n ) {
	$t0 = microtime( true ); $c = getrusage(); $d = $c['ru_utime.tv_sec'] * 1e6 + $c['ru_utime.tv_usec'];
	do { for ( $i = 0; $i < 20000; $i++ ) { $x = md5( $i ); } $c = getrusage(); } while ( $c['ru_utime.tv_sec'] * 1e6 + $c['ru_utime.tv_usec'] - $d < 1e6 );
	file_put_contents( '/var/www/html/taches.log', $n . "\t" . PHP_SAPI . "\t" . getmypid() . "\t" . $t0 . "\t" . microtime( true ) . "\n", FILE_APPEND );
} );
/* Événements du cœur retirés : ils appelleraient wordpress.org pendant la mesure. */
remove_action( 'init', 'wp_schedule_update_checks' );
add_action( 'init', function () {
	if ( isset( $_GET['prepare'] ) ) {
		_set_cron_array( array() ); delete_transient( 'doing_cron' ); @unlink( '/var/www/html/taches.log' );
		for ( $i = 0; $i < (int) $_GET['prepare']; $i++ ) { wp_schedule_single_event( time() - 60, 'banc_tache', array( $i ) ); }
		exit( 'prêt' );
	}
	if ( isset( $_GET['etat'] ) ) { exit( (string) @file_get_contents( '/var/www/html/taches.log' ) ); }
}, 0 );
