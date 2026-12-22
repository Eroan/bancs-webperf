<?php
/* Plugin Name: 2FA obligatoire pour les comptes à privilèges (Two Factor) */
defined( 'ABSPATH' ) || exit;

add_filter( 'two_factor_enabled_providers_for_user', function ( $providers, $user_id ) {
	// Aucune méthode choisie et droits d'administration : le code par courriel devient obligatoire.
	if ( empty( $providers ) && class_exists( 'Two_Factor_Email' ) && user_can( $user_id, 'manage_options' ) ) {
		$providers = array( 'Two_Factor_Email' );
	}
	return $providers;
}, 10, 2 );
