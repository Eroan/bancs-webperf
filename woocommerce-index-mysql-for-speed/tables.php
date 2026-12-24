<?php /* wp eval-file tables.php <etat> <phase> : index, tailles et plan de trois requêtes */
[ $etat, $ph ] = $args; global $wpdb;
foreach ( array( 'posts', 'postmeta', 'options' ) as $t ) {
	$wpdb->query( "ANALYZE TABLE {$wpdb->$t}" ); $o = array();
	foreach ( $wpdb->get_results( "SHOW INDEX FROM {$wpdb->$t}" ) as $k ) { $o[ $k->Key_name ][] = $k->Column_name . ( $k->Sub_part ? "({$k->Sub_part})" : '' ); }
	foreach ( $o as $n => $c ) { echo "index\t$etat\t$ph\t$t\t$n\t", implode( ', ', $c ), "\n"; }
	$r = $wpdb->get_row( $wpdb->prepare( 'SELECT data_length d, index_length i FROM information_schema.tables WHERE table_schema = DATABASE() AND table_name = %s', $wpdb->$t ) );
	printf( "taille\t%s\t%d\t%s\t%.1f\t%.1f\n", $etat, $ph, $t, $r->d / 1048576, $r->i / 1048576 );
}
$b = "SELECT p.ID FROM {$wpdb->posts} p JOIN {$wpdb->postmeta} m ON m.post_id = p.ID WHERE p.post_type = 'annonce' AND p.post_status = 'publish' AND m.meta_key = ";
foreach ( array( 'valeur rare' => $b . "'_ref' AND m.meta_value = 'ref-00042' ORDER BY p.post_date DESC LIMIT 12", 'date à venir' => $b . "'date_fin' AND m.meta_value >= '" . gmdate( 'Ymd' ) . "' ORDER BY m.meta_value LIMIT 12", 'champs de contenus' => "SELECT post_id, meta_key, meta_value FROM {$wpdb->postmeta} WHERE post_id IN (9000001,9000002,9000003,9000004)" ) as $n => $q ) {
	foreach ( $wpdb->get_results( "EXPLAIN $q" ) as $l ) { echo "plan\t$etat\t$ph\t$n\t{$l->table}\t{$l->type}\t{$l->key}\t{$l->rows}\t{$l->Extra}\n"; }
}
