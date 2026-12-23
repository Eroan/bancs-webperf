<?php /* témoins du banc : réglages lus dans la requête, scripts en cache */
add_filter( 'pre_http_request', fn() => new WP_Error( 'banc' ) ); define( 'DISABLE_WP_CRON', true );
if ( isset( $_GET['etat'] ) ) { $s = opcache_get_status( false ); exit( json_encode( array( 'validate' => ini_get( 'opcache.validate_timestamps' ), 'freq' => ini_get( 'opcache.revalidate_freq' ), 'scripts' => $s['opcache_statistics']['num_cached_scripts'], 'hits' => $s['opcache_statistics']['hits'], 'misses' => $s['opcache_statistics']['misses'] ) ) ); }
