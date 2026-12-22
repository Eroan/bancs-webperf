<?php
// Exécuté par wp eval-file : parcours de statuts d'une commande, un cas par ligne.
function commande( $statut = 'pending' ) {
	$o = wc_create_order( array( 'status' => $statut ) );
	$o->add_product( wc_get_product( (int) get_option( 'banc_produit' ) ), 1 );
	$o->set_billing_first_name( 'Essai' );
	$o->set_billing_email( 'cliente@exemple.test' );
	$o->calculate_totals();
	$o->save();
	return $o;
}
$cas = $args[0];
switch ( $cas ) {
	case 'attente':            commande( 'pending' ); break;
	case 'attente-vers-cours': commande()->update_status( 'processing' ); break;
	case 'attente-vers-pause': commande()->update_status( 'on-hold' ); break;
	case 'creee-en-cours':     commande( 'processing' ); break;
	case 'pause-vers-cours':
		$o = commande(); $o->update_status( 'on-hold' ); do_action( 'banc_vider' ); $o->update_status( 'processing' ); break;
	case 'cours-vers-terminee':
		$o = commande(); $o->update_status( 'processing' ); do_action( 'banc_vider' ); $o->update_status( 'completed' ); break;
	case 'cours-vers-pause':
		$o = commande(); $o->update_status( 'processing' ); do_action( 'banc_vider' ); $o->update_status( 'on-hold' ); break;
}
echo $cas, ' : fait', PHP_EOL;
