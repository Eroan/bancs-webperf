<?php
// Relevé d'une phase : une ligne JSON par objet du banc (indexable en base, adresse WordPress, canonique Yoast).
global $wpdb;
$phase = $args[0];
$ids = get_option( 'banc_ids' );
$objets = [
	[ 'article publié', 'post', $ids['publie'] ],
	[ 'article programmé', 'post', $ids['programme'] ],
	[ 'rubrique', 'term', $ids['rubrique'] ],
	[ 'logement', 'post', $ids['logement'] ],
];
foreach ( $objets as [ $nom, $type, $id ] ) {
	$ligne = $wpdb->get_row( $wpdb->prepare( "SELECT permalink, post_status FROM {$wpdb->prefix}yoast_indexable WHERE object_type = %s AND object_id = %d", $type, $id ), ARRAY_A );
	$wp = $type === 'post' ? get_permalink( $id ) : get_term_link( (int) $id );
	$meta = $type === 'post' ? YoastSEO()->meta->for_post( $id ) : YoastSEO()->meta->for_term( $id );
	echo wp_json_encode( [
		'phase'       => $phase,
		'environnement' => wp_get_environment_type(),
		'objet'       => $nom,
		'statut_wp'   => $type === 'post' ? get_post_status( $id ) : 'terme',
		'indexable'   => $ligne ? $ligne['permalink'] : null,
		'etat_indexable' => $ligne ? $ligne['post_status'] : null,
		'wordpress'   => is_wp_error( $wp ) ? 'WP_Error' : $wp,
		'canonique'   => $meta ? $meta->canonical : null,
	], JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE ) . "\n";
}
