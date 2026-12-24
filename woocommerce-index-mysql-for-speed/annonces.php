<?php /* wp eval-file : 20 000 annonces à dix champs personnalisés, écrites en SQL */
global $wpdb; mt_srand( 9 ); $D = 9000000; $j = time();
for ( $l = 0; $l < 20; $l++ ) {
	$p = $m = array();
	for ( $i = $l * 1000 + 1; $i <= ( $l + 1 ) * 1000; $i++ ) {
		$id = $D + $i; $d = gmdate( 'Y-m-d H:i:s', $j - $i * 600 );
		$p[] = "($id,1,'$d','$d','Texte de l annonce $i','Annonce $i','','publish','closed','closed','annonce-$i','$d','$d','annonce','','','','')";
		$champs = array( '_ref' => sprintf( 'ref-%05d', $i ), 'prix' => mt_rand( 50, 9000 ) * 100, 'surface' => mt_rand( 9, 300 ), 'ville' => 'ville-' . mt_rand( 1, 200 ), 'date_fin' => gmdate( 'Ymd', $j + mt_rand( -300, 60 ) * 86400 ), 'pieces' => mt_rand( 1, 8 ), 'vendu' => mt_rand( 0, 9 ) ? 0 : 1, 'adresse' => "$i rue du Banc", 'contact' => 'contact-' . mt_rand( 1, 50 ), '_edit_last' => 1 );
		foreach ( $champs as $k => $v ) { $m[] = "($id,'$k','$v')"; }
	}
	$wpdb->query( "INSERT INTO {$wpdb->posts} (ID,post_author,post_date,post_date_gmt,post_content,post_title,post_excerpt,post_status,comment_status,ping_status,post_name,post_modified,post_modified_gmt,post_type,to_ping,pinged,post_content_filtered,guid) VALUES " . implode( ',', $p ) );
	if ( $wpdb->last_error ) { exit( $wpdb->last_error ); }
	$wpdb->query( "INSERT INTO {$wpdb->postmeta} (post_id,meta_key,meta_value) VALUES " . implode( ',', $m ) );
	if ( $wpdb->last_error ) { exit( $wpdb->last_error ); }
}
$wpdb->query( "ANALYZE TABLE {$wpdb->posts}, {$wpdb->postmeta}" );
foreach ( array( 'annonces' => "{$wpdb->posts} WHERE post_type='annonce'", 'produits' => "{$wpdb->posts} WHERE post_type='product'", 'contenus' => $wpdb->posts, 'champs' => $wpdb->postmeta ) as $k => $q ) { echo $k, ' ', $wpdb->get_var( "SELECT COUNT(*) FROM $q" ), "\n"; }
