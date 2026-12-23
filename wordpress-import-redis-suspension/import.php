<?php // import.php <mode> <n> : n articles, trois métas et une catégorie chacun
[ $mode, $n ] = $args; $n = (int) $n; global $wpdb; add_filter( 'pre_wp_mail', '__return_true' );
$cat = (int) get_term_by( 'slug', 'import', 'category' )->term_id; $texte = str_repeat( 'Texte importé pour le banc. ', 60 );
$t = microtime( true ); $q = $wpdb->num_queries;
if ( in_array( $mode, array( 'ajouts', 'ajouts+comptes', 'tout' ), true ) ) { wp_suspend_cache_addition( true ); }
if ( in_array( $mode, array( 'comptes', 'ajouts+comptes', 'tout', 'sans-redis' ), true ) ) { wp_defer_term_counting( true ); }
if ( 'tout' === $mode ) { wp_suspend_cache_invalidation( true ); }
for ( $i = 0; $i < $n; $i++ ) {
	$id = wp_insert_post( array( 'post_title' => "Import $mode $i", 'post_content' => $texte, 'post_status' => 'publish', 'post_category' => array( $cat ) ) );
	foreach ( array( 'ref', 'prix', 'stock' ) as $k ) { update_post_meta( $id, "_banc_$k", "$k-$i" ); }
}
wp_defer_term_counting( false ); wp_suspend_cache_addition( false ); if ( 'tout' === $mode ) { wp_suspend_cache_invalidation( false ); }
printf( "%.2f\t%d\t%.1f", microtime( true ) - $t, $wpdb->num_queries - $q, memory_get_peak_usage() / 1048576 );
