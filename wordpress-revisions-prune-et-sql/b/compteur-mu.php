<?php
// mu-plugin du banc : compte les passages par le crochet wp_delete_post_revision, et pose une méta sur chaque
// révision créée pour que leur suppression en SQL laisse des métas orphelines à nettoyer.
add_action( 'wp_delete_post_revision', function () {
	update_option( 'banc_crochet_suppression', (int) get_option( 'banc_crochet_suppression', 0 ) + 1, false );
} );
add_action( '_wp_put_post_revision', function ( $revision_id ) {
	add_metadata( 'post', $revision_id, '_banc_meta', '1' );
} );
