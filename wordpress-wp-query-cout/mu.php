<?php
add_action( 'init', function () { register_taxonomy( 'couleur', 'post', array( 'public' => true ) ); } );
add_action( 'wp_footer', function () { echo '<!-- requetes=' . get_num_queries() . ' -->'; }, 9999 );
