<?php // multiplie.php : recopie les 1 000 commandes 99 fois en SQL ; identifiants décalés, nom et adresse électronique propres à chaque copie, identiques dans la table des adresses et dans l'index `_billing_address_index`
global $wpdb; $w = $wpdb->prefix; $D = 1000000; $wpdb->show_errors(); $wpdb->query( 'SET SESSION foreign_key_checks=0, unique_checks=0' );
$wpdb->query( "CREATE TEMPORARY TABLE n (j INT PRIMARY KEY)" ); $wpdb->query( 'INSERT INTO n VALUES (' . implode( '),(', range( 1, 99 ) ) . ')' );
$copie = function ( $table, $expr, $ou, $sans = array() ) use ( $wpdb ) {
	$col = array_diff( $wpdb->get_col( "SHOW COLUMNS FROM $table" ), $sans );
	$sel = array_map( fn( $c ) => $expr[ $c ] ?? "t.`$c`", $col );
	$r = $wpdb->query( "INSERT INTO $table (`" . implode( '`,`', $col ) . '`) SELECT ' . implode( ',', $sel ) . " FROM $table t, n WHERE $ou" ); echo "$table : $r lignes ajoutées\n"; };
$mail = "REPLACE(t.%s, '@', CONCAT('.', n.j, '@'))"; $types = "'shop_order','shop_order_placehold'";
$ids = "SELECT ID FROM {$w}posts WHERE post_type IN ($types) AND ID < $D";
$wpdb->query( "CREATE TEMPORARY TABLE c (id BIGINT PRIMARY KEY) $ids" );
// l'ordre compte : les tables filles d'abord, tant que la table des commandes ne porte que les originaux
$copie( "{$w}postmeta", array( 'post_id' => "t.post_id + n.j * $D", 'meta_value' => "IF(t.meta_key = '_billing_last_name', CONCAT(t.meta_value, 'c', n.j), IF(t.meta_key IN ('_billing_email','_billing_address_index'), REPLACE(REPLACE(t.meta_value, '@', CONCAT('.', n.j, '@')), 'x', CONCAT('c', n.j, 'x')), t.meta_value))" ), 't.post_id IN (SELECT id FROM c)', array( 'meta_id' ) );
$copie( "{$w}woocommerce_order_itemmeta", array( 'order_item_id' => "t.order_item_id + n.j * $D" ), "t.order_item_id < $D", array( 'meta_id' ) );
$copie( "{$w}woocommerce_order_items", array( 'order_item_id' => "t.order_item_id + n.j * $D", 'order_id' => "t.order_id + n.j * $D" ), "t.order_item_id < $D" );
$copie( "{$w}comments", array( 'comment_post_ID' => "t.comment_post_ID + n.j * $D" ), "t.comment_type = 'order_note' AND t.comment_post_ID < $D", array( 'comment_ID' ) );
$copie( "{$w}wc_order_addresses", array( 'order_id' => "t.order_id + n.j * $D", 'last_name' => "REPLACE(t.last_name, 'Z', CONCAT('c', n.j, 'Z'))", 'email' => sprintf( $mail, 'email' ) ), "t.order_id < $D", array( 'id' ) );
$copie( "{$w}wc_order_operational_data", array( 'order_id' => "t.order_id + n.j * $D" ), "t.order_id < $D", array( 'id' ) );
$copie( "{$w}wc_orders_meta", array( 'order_id' => "t.order_id + n.j * $D", 'meta_value' => "IF(t.meta_key = '_billing_address_index', REPLACE(REPLACE(t.meta_value, '@', CONCAT('.', n.j, '@')), 'Z', CONCAT('c', n.j, 'Z')), t.meta_value)" ), "t.order_id < $D", array( 'id' ) );
$copie( "{$w}wc_orders", array( 'id' => "t.id + n.j * $D", 'billing_email' => sprintf( $mail, 'billing_email' ), 'date_created_gmt' => 't.date_created_gmt - INTERVAL n.j MINUTE' ), "t.id < $D" );
$copie( "{$w}posts", array( 'ID' => "t.ID + n.j * $D", 'post_date' => 't.post_date - INTERVAL n.j MINUTE', 'post_date_gmt' => 't.post_date_gmt - INTERVAL n.j MINUTE' ), "t.post_type IN ($types) AND t.ID < $D" );
