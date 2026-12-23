<?php // Banc seulement : table des attributs et cache des comptes choisis par en-tête, durées SQL écrites en fin de page.
add_filter( 'pre_wp_mail', '__return_true' );
add_filter( 'pre_option_woocommerce_attribute_lookup_enabled', function ( $v ) { return isset( $_SERVER['HTTP_X_TABLE'] ) ? $_SERVER['HTTP_X_TABLE'] : $v; } );
if ( isset( $_SERVER['HTTP_X_SANS_COMPTES'] ) ) { add_filter( 'woocommerce_layered_nav_count_maybe_cache', '__return_false', 99 ); }
if ( isset( $_SERVER['HTTP_X_SANS_WIDGETS'] ) ) { add_filter( 'sidebars_widgets', '__return_empty_array', 99 ); }
if ( isset( $_SERVER['HTTP_X_FRAIS'] ) ) { add_action( 'init', function () { wp_cache_set_last_changed( 'posts' ); }, 99 ); } // comme après l'enregistrement d'un produit
add_action( 'shutdown', function () { if ( ! isset( $_SERVER['HTTP_X_BANC'] ) ) { return; } $q = $GLOBALS['wpdb']->queries; usort( $q, fn( $a, $b ) => $b[1] <=> $a[1] ); $s = preg_replace( '/\s+/', ' ', $q[0][0] ?? '' );
	printf( "\n<!-- banc %d requetes %.2f sql %.2f pire %s fin -->", count( $q ), array_sum( array_column( $q, 1 ) ) * 1000, ( $q[0][1] ?? 0 ) * 1000, base64_encode( substr( $s, 0, 1500 ) ) ); }, 9999 );
