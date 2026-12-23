<?php // lit.php : ce que voit une page ordinaire (autre processus, cache objet en place)
$l = new WP_Query( array( 'posts_per_page' => 5, 'ignore_sticky_posts' => true, 'orderby' => 'ID', 'order' => 'DESC' ) );
echo $l->posts ? $l->posts[0]->post_title : 'aucun', "\t", get_term_by( 'slug', 'import', 'category' )->count, "\t", wp_using_ext_object_cache() ? 'redis' : 'sans';
