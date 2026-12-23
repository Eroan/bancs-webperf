<?php // volumes.php : lignes comptées et tailles après ANALYZE
global $wpdb; $w = $wpdb->prefix; $T = array( 'posts', 'postmeta', 'comments', 'woocommerce_order_items', 'woocommerce_order_itemmeta', 'wc_orders', 'wc_order_addresses', 'wc_order_operational_data', 'wc_orders_meta' );
foreach ( $T as $t ) { $wpdb->query( "ANALYZE TABLE $w$t" ); $l = $wpdb->get_row( "SHOW TABLE STATUS LIKE '$w$t'" ); printf( "%s\t%s\t%s\t%d\t%.1f\n", $args[0], $args[1], $t, $wpdb->get_var( "SELECT COUNT(*) FROM $w$t" ), ( $l->Data_length + $l->Index_length ) / 1048576 ); }
wp_cache_flush(); $wpdb->query( "DELETE FROM {$w}options WHERE option_name LIKE '_transient%'" );
