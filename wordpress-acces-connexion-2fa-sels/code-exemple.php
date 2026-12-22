<?php
/* Plugin Name: Banc formulaire interne */
defined( 'ABSPATH' ) || exit;

add_action( 'admin_post_exemple_enregistrer', function () {
	// 1. Droit : ce compte peut-il faire cette action ?
	if ( ! current_user_can( 'edit_others_posts' ) ) {
		wp_die( 'Action non autorisée.', '', array( 'response' => 403 ) );
	}
	// 2. Intention : la demande vient-elle bien du formulaire du site ?
	check_admin_referer( 'exemple_enregistrer' );

	// 3. Entrée : retirer les barres ajoutées par WordPress, puis nettoyer selon le type attendu.
	$titre = sanitize_text_field( wp_unslash( $_POST['titre'] ?? '' ) );
	$id    = absint( $_POST['id'] ?? 0 );

	// 4. Base : valeurs passées à prepare(), marqueurs sans guillemets, %i pour un nom de table ou de colonne.
	global $wpdb;
	$ligne = $wpdb->get_row( $wpdb->prepare( 'SELECT ID, post_title FROM %i WHERE ID = %d OR post_title = %s', $wpdb->posts, $id, $titre ) );

	// 5. Fichier : types autorisés en liste blanche, contrôle et nom confiés à WordPress.
	if ( ! empty( $_FILES['piece']['name'] ) ) {
		require_once ABSPATH . 'wp-admin/includes/file.php';
		$fichier = wp_handle_upload( $_FILES['piece'], array(
			'test_form' => false,
			'mimes'     => array( 'pdf' => 'application/pdf', 'jpg|jpeg' => 'image/jpeg', 'png' => 'image/png' ),
		) );
		if ( isset( $fichier['error'] ) ) {
			wp_die( esc_html( $fichier['error'] ), '', array( 'response' => 400 ) );
		}
	}

	// 6. Sortie : échapper au moment d'afficher, selon l'endroit.
	printf( '<p>%s</p>', esc_html( $titre ) );
	exit;
} );
