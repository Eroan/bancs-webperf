<?php
/* mu-plugin du banc : six tâches uniques de 0,7 s d'attente, journalisées avec leur numéro et leur processus. */
define( 'DISABLE_WP_CRON', true );
if ( getenv( 'BANC_VERROU' ) ) { define( 'WP_CRON_LOCK_TIMEOUT', (int) getenv( 'BANC_VERROU' ) ); }
remove_action( 'init', 'wp_schedule_update_checks' );
add_action( 'banc_tache', function ( $n ) { $a = microtime( true ); usleep( 700000 ); file_put_contents( '/var/www/html/taches.log', "$n\t" . getmypid() . "\t$a\t" . microtime( true ) . "\n", FILE_APPEND ); } );
