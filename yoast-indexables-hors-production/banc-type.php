<?php
// Mu-plugin du banc : type de contenu dont le slug de réécriture est lu dans une option.
add_action( 'init', function () {
	register_post_type( 'banc_logement', [
		'public'  => true,
		'label'   => 'Logements',
		'rewrite' => [ 'slug' => get_option( 'banc_slug_type', 'ancien-type' ) ],
	] );
} );
