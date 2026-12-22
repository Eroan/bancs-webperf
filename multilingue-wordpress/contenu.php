<?php
/* Contenu du banc : accueil statique, 20 articles, menu. */
$p = '<!-- wp:paragraph --><p>%s</p><!-- /wp:paragraph -->';
$home = wp_insert_post( [ 'post_type' => 'page', 'post_status' => 'publish', 'post_title' => 'Welcome', 'post_name' => 'home', 'post_content' => sprintf( $p, 'Our agency makes websites faster.' ) . sprintf( $p, 'Read our latest articles below.' ) ] );
$about = wp_insert_post( [ 'post_type' => 'page', 'post_status' => 'publish', 'post_title' => 'About', 'post_name' => 'about', 'post_content' => sprintf( $p, 'We work with small companies.' ) ] );
for ( $i = 1; $i <= 20; $i++ ) {
	$c = ''; for ( $j = 1; $j <= 5; $j++ ) $c .= sprintf( $p, "Article $i, paragraph $j: a sentence written for the bench." );
	wp_insert_post( [ 'post_status' => 'publish', 'post_title' => "Article $i", 'post_name' => "article-$i", 'post_content' => $c ] );
}
update_option( 'show_on_front', 'page' ); update_option( 'page_on_front', $home );
$m = wp_create_nav_menu( 'Main' );
foreach ( [ $home, $about ] as $id ) wp_update_nav_menu_item( $m, 0, [ 'menu-item-object' => 'page', 'menu-item-object-id' => $id, 'menu-item-type' => 'post_type', 'menu-item-status' => 'publish' ] );
wp_update_nav_menu_item( $m, 0, [ 'menu-item-title' => 'Contact', 'menu-item-url' => '/contact/', 'menu-item-status' => 'publish' ] );
set_theme_mod( 'nav_menu_locations', [ 'primary' => $m ] );
echo "contenu posé : accueil $home, à propos $about\n";
