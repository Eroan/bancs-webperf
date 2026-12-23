<?php /* wp eval-file prepare.php : six tâches en retard, verrou retiré */
_set_cron_array( array() ); delete_transient( 'doing_cron' ); @unlink( '/var/www/html/taches.log' );
for ( $i = 0; $i < 6; $i++ ) { wp_schedule_single_event( time() - 60, 'banc_tache', array( $i ) ); }
