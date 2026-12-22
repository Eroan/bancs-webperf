<?php
// Données à retirer, et témoins à garder.
global $wpdb;
$p = wp_insert_post( array( 'post_title' => 'Temoin', 'post_status' => 'publish' ) );
update_post_meta( $p, 'temoin', 'garde' );
$c = wp_insert_comment( array( 'comment_post_ID' => $p, 'comment_content' => 'temoin', 'comment_approved' => 1 ) );
update_comment_meta( $c, 'temoin', 'garde' );
set_transient( 'temoin', 'garde', DAY_IN_SECONDS );
for ( $i = 1; $i <= 7; $i++ ) {
	$wpdb->insert( $wpdb->postmeta, array( 'post_id' => 900000 + $i, 'meta_key' => 'orphelin', 'meta_value' => 'x' ) );
	$wpdb->insert( $wpdb->commentmeta, array( 'comment_id' => 900000 + $i, 'meta_key' => 'orphelin', 'meta_value' => 'x' ) );
	set_transient( "perime_$i", 'x', 60 );
	update_option( "_transient_timeout_perime_$i", time() - 3600 );
	set_site_transient( "perime_$i", 'x', 60 );
	update_option( "_site_transient_timeout_perime_$i", time() - 3600 );
}
for ( $i = 1; $i <= 3; $i++ ) {
	wp_trash_post( wp_insert_post( array( 'post_title' => "Corbeille $i", 'post_status' => 'publish' ) ) );
	wp_insert_comment( array( 'comment_post_ID' => $p, 'comment_content' => 'spam', 'comment_approved' => 'spam' ) );
}
update_option( 'banc_temoins', array( $p, $c ) );
