<?php
global $wpdb; $N = 20000; $lorem = str_repeat( 'Le banc mesure des requêtes sur un contenu ordinaire de longueur constante. ', 40 );
$wpdb->query( 'SET autocommit=0' ); $couleurs = array_map( fn( $i ) => sprintf( 'couleur-%02d', $i ), range( 0, 19 ) ); $tt = array();
foreach ( $couleurs as $c ) { $t = wp_insert_term( $c, 'couleur' ); $tt[] = $t['term_taxonomy_id']; }
$base = (int) $wpdb->get_var( "SELECT MAX(ID) FROM $wpdb->posts" ) + 1; $d0 = strtotime( '2020-01-01' );
for ( $lot = 0; $lot < $N; $lot += 500 ) { $p = $m = $r = array();
	for ( $i = $lot; $i < $lot + 500; $i++ ) { $id = $base + $i; $d = gmdate( 'Y-m-d H:i:s', $d0 + $i * 7200 );
		$p[] = "($id,1,'$d','$d','$lorem','Article $i','','publish','closed','closed','','article-$i','','','$d','$d','',0,'http://banc/?p=$id',0,'post','',0)";
		$m[] = "($id,'_couleur','{$couleurs[ $i % 20 ]}')"; $m[] = "($id,'_prix','" . ( $i * 7919 % 1000 ) . "')"; for ( $k = 0; $k < 8; $k++ ) $m[] = "($id,'_champ_$k','valeur $k de $i')";
		$r[] = "($id,{$tt[ $i % 20 ]},0)"; }
	$wpdb->query( "INSERT INTO $wpdb->posts (ID,post_author,post_date,post_date_gmt,post_content,post_title,post_excerpt,post_status,comment_status,ping_status,post_password,post_name,to_ping,pinged,post_modified,post_modified_gmt,post_content_filtered,post_parent,guid,menu_order,post_type,post_mime_type,comment_count) VALUES " . implode( ',', $p ) );
	$wpdb->query( "INSERT INTO $wpdb->postmeta (post_id,meta_key,meta_value) VALUES " . implode( ',', $m ) ); $wpdb->query( "INSERT INTO $wpdb->term_relationships VALUES " . implode( ',', $r ) ); }
$wpdb->query( 'COMMIT' ); $wpdb->query( 'SET autocommit=1' ); wp_update_term_count_now( $tt, 'couleur' ); $wpdb->query( "ANALYZE TABLE $wpdb->posts, $wpdb->postmeta, $wpdb->term_relationships, $wpdb->term_taxonomy" ); wp_cache_flush();
echo "articles ", $wpdb->get_var( "SELECT COUNT(*) FROM $wpdb->posts WHERE post_type='post' AND post_status='publish' AND ID >= $base" ), " métadonnées ", $wpdb->get_var( "SELECT COUNT(*) FROM $wpdb->postmeta WHERE post_id >= $base" ), " relations ", $wpdb->get_var( "SELECT COUNT(*) FROM $wpdb->term_relationships WHERE object_id >= $base" ), "\n";
