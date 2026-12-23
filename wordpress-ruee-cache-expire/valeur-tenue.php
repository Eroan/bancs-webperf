<?php
/**
 * Rend une valeur coûteuse gardée en option. Périmée, elle est rendue quand même,
 * et une seule requête la recalcule, après l'envoi de sa réponse.
 */
function awp_valeur_tenue( string $cle, int $duree, callable $calcul ) {
	global $wpdb;
	$fraiche = static fn( $g ) => is_array( $g ) && isset( $g['jusqu_a'] ) && $g['jusqu_a'] > time();
	$garde   = get_option( $cle );
	if ( $fraiche( $garde ) ) {
		return $garde['valeur'];
	}
	$connue = is_array( $garde ) && isset( $garde['jusqu_a'] );
	$verrou = md5( DB_NAME . $wpdb->prefix . $cle );
	// Valeur ancienne : ne pas attendre le verrou. Aucune valeur : attendre 10 s au plus.
	$pris = (int) $wpdb->get_var( $wpdb->prepare( 'SELECT GET_LOCK(%s, %d)', $verrou, $connue ? 0 : 10 ) );
	if ( $connue && ! $pris ) {
		return $garde['valeur'];
	}
	$recalcul = static function () use ( $wpdb, $cle, $duree, $calcul, $verrou, $fraiche ) {
		// Une autre requête a pu finir entre la lecture et le verrou : relire en base.
		$g = maybe_unserialize( $wpdb->get_var( $wpdb->prepare( "SELECT option_value FROM $wpdb->options WHERE option_name = %s", $cle ) ) );
		if ( ! $fraiche( $g ) ) {
			$valeur = $calcul();
			$g      = array( 'jusqu_a' => time() + $duree, 'valeur' => $valeur );
			update_option( $cle, $g, false );
		}
		$wpdb->query( $wpdb->prepare( 'SELECT RELEASE_LOCK(%s)', $verrou ) );
		return $g['valeur'];
	};
	if ( ! $connue ) {
		return $recalcul();
	}
	add_action( 'shutdown', static function () use ( $recalcul ) {
		if ( function_exists( 'fastcgi_finish_request' ) ) {
			fastcgi_finish_request();
		}
		$recalcul();
	}, 1000 );
	return $garde['valeur'];
}
