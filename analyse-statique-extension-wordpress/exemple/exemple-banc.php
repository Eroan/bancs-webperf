<?php
/**
 * Plugin Name:       Exemple banc
 * Description:       Extension écrite avec un défaut par fonction, pour comparer les outils d'analyse.
 * Version:           1.0.0
 * Requires at least: 6.5
 * Requires PHP:      8.1
 * License:           GPL-2.0-or-later
 * Text Domain:       exemple-banc
 *
 * @package Exemple_Banc
 */

defined( 'ABSPATH' ) || exit;

/** Défaut 1 : valeur de l'adresse affichée sans échappement. */
function exemple_banc_affiche() {
	echo '<p>' . wp_unslash( $_GET['nom'] ?? '' ) . '</p>';
}
add_action( 'wp_footer', 'exemple_banc_affiche' );

/** Défaut 2 : requête SQL construite par concaténation. */
function exemple_banc_requete( string $cle ): array {
	global $wpdb;
	return $wpdb->get_results( "SELECT post_id FROM {$wpdb->postmeta} WHERE meta_key = '" . $cle . "'" );
}

/** Défaut 3 : écriture d'un réglage sans jeton (nonce) ni droit vérifié. */
function exemple_banc_enregistre() {
	if ( isset( $_POST['exemple_banc_couleur'] ) ) {
		update_option( 'exemple_banc_couleur', sanitize_text_field( wp_unslash( $_POST['exemple_banc_couleur'] ) ) );
	}
}
add_action( 'admin_init', 'exemple_banc_enregistre' );

/** Défaut 4 : fonction qui n'existe pas. */
function exemple_banc_titre( int $id ): string {
	return exemple_banc_titre_du_contenu( $id );
}

/** Défaut 5 : retour possible null ou WP_Error jamais testé. */
function exemple_banc_auteur( int $id ): string {
	return get_post( $id )->post_author;
}

/** Défaut 6 : fonction de PHP 8.4 alors que l'en-tête annonce PHP 8.1. */
function exemple_banc_plancher( float $n ): float {
	return bcfloor( (string) $n ) + 0.0;
}

/** Défaut 7 : texte traduisible avec un mauvais domaine. */
function exemple_banc_libelle(): string {
	return __( 'Enregistrer', 'autre-domaine' );
}
