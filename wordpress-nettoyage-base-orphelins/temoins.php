<?php
list( $p, $c ) = get_option( 'banc_temoins' );
echo get_post_status( $p ), ' | ', get_post_meta( $p, 'temoin', true ), ' | ', wp_get_comment_status( $c ), ' | ', get_comment_meta( $c, 'temoin', true ), ' | ', get_transient( 'temoin' ), "\n";
