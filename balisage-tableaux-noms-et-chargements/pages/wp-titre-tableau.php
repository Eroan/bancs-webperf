<?php
// Bloc Tableau : relie la légende au tableau, dont elle devient le nom.
add_filter( 'render_block_core/table', function ( $html ) {
	$balises = new WP_HTML_Tag_Processor( $html );
	if ( ! $balises->next_tag( 'table' ) || $balises->get_attribute( 'aria-labelledby' ) ) {
		return $html;
	}
	$balises->set_bookmark( 'tableau' );
	if ( ! $balises->next_tag( 'figcaption' ) ) {
		return $html;
	}
	$id = $balises->get_attribute( 'id' ) ?: wp_unique_id( 'titre-tableau-' );
	$balises->set_attribute( 'id', $id );
	$balises->seek( 'tableau' );
	$balises->set_attribute( 'aria-labelledby', $id );
	return $balises->get_updated_html();
} );
