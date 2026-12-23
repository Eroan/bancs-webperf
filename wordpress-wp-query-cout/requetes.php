<?php
global $wpdb; $dix = array( 'posts_per_page' => 10, 'ignore_sticky_posts' => true ); $sans = $dix + array( 'no_found_rows' => true );
$lit = function ( $q ) { foreach ( $q->posts as $p ) { get_post_meta( $p->ID, '_prix', true ); get_the_terms( $p->ID, 'couleur' ); get_the_title( $p ); } };
$recents = $wpdb->get_col( "SELECT ID FROM $wpdb->posts WHERE post_type='post' AND post_status='publish' ORDER BY post_date DESC LIMIT 50" );
$cas = array(
	'defaut'          => array( $dix ), 'sans-comptage' => array( $sans ), 'ids' => array( $sans + array( 'fields' => 'ids' ) ),
	'usage-defaut'    => array( $sans, $lit ), 'usage-sans-caches' => array( $sans + array( 'update_post_meta_cache' => false, 'update_post_term_cache' => false ), $lit ),
	'sans-caches'     => array( $sans + array( 'update_post_meta_cache' => false, 'update_post_term_cache' => false ) ),
	'page-1000'       => array( array( 'paged' => 1000 ) + $dix ), 'page-1000-sans-comptage' => array( array( 'paged' => 1000 ) + $sans ),
	'hasard'          => array( $sans + array( 'orderby' => 'rand' ) ),
	'meta'            => array( $dix + array( 'meta_query' => array( array( 'key' => '_couleur', 'value' => 'couleur-07' ) ) ) ),
	'taxonomie'       => array( $dix + array( 'tax_query' => array( array( 'taxonomy' => 'couleur', 'field' => 'slug', 'terms' => 'couleur-07' ) ) ) ),
	'meta-absente'    => array( $dix + array( 'meta_query' => array( array( 'key' => '_masque', 'compare' => 'NOT EXISTS' ) ) ) ),
	'tri-meta'        => array( $dix + array( 'meta_key' => '_prix', 'orderby' => 'meta_value_num' ) ),
	'exclusion-50'    => array( $sans + array( 'post__not_in' => $recents ) ),
	'tout'            => array( array( 'posts_per_page' => -1 ) ), 'tout-ids' => array( array( 'posts_per_page' => -1, 'fields' => 'ids' ) ),
);
$noms = array_keys( $cas ); $n = 15; $lent = array( 'tout' );
for ( $p = 0; $p <= $n; $p++ ) { $ordre = array_merge( array_slice( $noms, $p % count( $noms ) ), array_slice( $noms, 0, $p % count( $noms ) ) );
	foreach ( $ordre as $c ) { if ( in_array( $c, $lent, true ) && $p > 5 ) continue; wp_cache_flush(); wp_load_alloptions(); get_taxonomies(); $a = $wpdb->num_queries; $m0 = memory_get_usage(); $t = hrtime( true );
		$q = new WP_Query( $cas[ $c ][0] ); if ( isset( $cas[ $c ][1] ) ) $cas[ $c ][1]( $q ); $ms = ( hrtime( true ) - $t ) / 1e6;
		if ( $p ) echo implode( "\t", array( $c, round( $ms, 3 ), $wpdb->num_queries - $a, count( $q->posts ), $q->found_posts, round( ( memory_get_usage() - $m0 ) / 1048576, 2 ) ) ), "\n"; unset( $q ); } }
