<?php /* mu-plugin du banc : pic de mémoire de la requête en fin de page, état d'OPcache sur demande */
if ( isset( $_GET['etat'] ) ) { $s = opcache_get_status( false ); header( 'Content-Type: application/json' ); echo json_encode( $s ); exit; }
register_shutdown_function( function () { echo '<!--mem:', memory_get_peak_usage(), ':', count( get_included_files() ), '-->'; } );
