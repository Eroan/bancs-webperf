<?php /* wp eval-file ecrivain.php : cinq écritures de boutique par seconde jusqu'à l'apparition de /tmp/stop ; imprime le nombre de tours */
global $wpdb; $ids = $wpdb->get_col( "SELECT ID FROM {$wpdb->posts} WHERE post_type = 'product' AND ID < 100000 LIMIT 200" ); $n = 0; @unlink( '/tmp/stop' );
foreach ( array_slice( $ids, 0, 20 ) as $id ) { $p = wc_get_product( $id ); if ( $p && $p->is_type( 'simple' ) ) { $p->set_manage_stock( true ); $p->set_stock_quantity( 100000 ); $p->save(); $S[] = $id; } }
echo "pret\n"; $fin = time() + 600;
while ( ! file_exists( '/tmp/stop' ) && time() < $fin ) { clearstatcache(); $t = microtime( true );
	wc_update_product_stock( $S[ $n % count( $S ) ], 1, 'decrease' ); set_transient( 'banc_' . ( $n % 50 ), $n, 3600 );
	$wpdb->replace( $wpdb->prefix . 'woocommerce_sessions', array( 'session_key' => 'banc' . ( $n % 50 ), 'session_value' => serialize( array( 'n' => $n ) ), 'session_expiry' => time() + 3600 ) );
	$n++; if ( 0 === $n % 50 ) wp_cache_flush(); usleep( max( 0, (int) ( ( .2 - ( microtime( true ) - $t ) ) * 1e6 ) ) ); }
echo "tours $n\n";
