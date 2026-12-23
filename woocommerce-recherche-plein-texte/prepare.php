<?php // prepare.php : 1 000 commandes par l'API de WooCommerce, dates sur trois ans, 200 clients
mt_srand( 4 ); $noms = array( 'Martin', 'Bernard', 'Petit', 'Robert', 'Richard', 'Durand', 'Moreau', 'Simon', 'Laurent', 'Garnier' ); $ids = array();
for ( $i = 0; $i < 20; $i++ ) { $p = new WC_Product_Simple(); $p->set_name( "Produit $i" ); $p->set_regular_price( (string) ( 10 + $i ) ); $ids[] = $p->save(); }
$clients = array(); for ( $i = 0; $i < 200; $i++ ) { $clients[] = wp_insert_user( array( 'user_login' => "client$i", 'user_pass' => 'banc', 'user_email' => "client$i@example.test", 'role' => 'customer' ) ); }
$etats = array( 'completed', 'completed', 'completed', 'completed', 'completed', 'completed', 'completed', 'completed', 'processing', 'cancelled' );
for ( $i = 0; $i < 1000; $i++ ) {
	$c = mt_rand( 0, 199 ); $o = wc_create_order( array( 'customer_id' => $clients[ $c ] ) );
	$o->add_product( wc_get_product( $ids[ mt_rand( 0, 19 ) ] ), 1 ); $o->add_product( wc_get_product( $ids[ mt_rand( 0, 19 ) ] ), 2 );
	$o->set_billing_first_name( 'Prenom' . $c ); $o->set_billing_last_name( $noms[ $i % 10 ] . 'Z' . $c ); $o->set_billing_email( "client$c@example.test" ); $o->set_billing_address_1( "$i rue du Banc" ); $o->set_billing_city( 'Lyon' ); $o->set_billing_postcode( '69001' ); $o->set_billing_country( 'FR' ); $o->set_billing_phone( sprintf( '04%08d', 11111 * ( $i + 1 ) ) );
	$o->set_payment_method( 'bacs' ); $o->calculate_totals(); $o->set_date_created( time() - mt_rand( 0, 3 * YEAR_IN_SECONDS ) ); $o->set_status( $etats[ $i % 10 ] ); $o->save();
}
echo 'HPOS : ', get_option( 'woocommerce_custom_orders_table_enabled' ), ' ; synchronisation : ', get_option( 'woocommerce_custom_orders_table_data_sync_enabled' ), "\n";
