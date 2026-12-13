<?php
// Lancé par wp eval-file : état des révisions par article, en JSON sur une ligne. Argument : nom de l'étape.
global $wpdb;
$etat = array();
foreach ( get_option( 'banc_articles' ) as $id ) {
	$restantes = array_map( 'intval', $wpdb->get_col( $wpdb->prepare( "SELECT ID FROM $wpdb->posts WHERE post_type = 'revision' AND post_parent = %d ORDER BY ID DESC", $id ) ) );
	$etat[] = array( 'article' => (int) $id, 'revisions' => count( $restantes ), 'ids' => $restantes, 'contenu_publie' => get_post_field( 'post_content', $id ) );
}
wp_cache_delete( 'banc_crochet_suppression', 'options' );
echo 'JSON ', wp_json_encode( array(
	'etape' => $args[0], 'wordpress' => $GLOBALS['wp_version'], 'php' => PHP_VERSION, 'base' => $wpdb->get_var( 'select version()' ),
	'etat' => $etat,
	'crochet_wp_delete_post_revision' => (int) $wpdb->get_var( "SELECT option_value FROM $wpdb->options WHERE option_name = 'banc_crochet_suppression'" ),
	'metas_orphelines' => (int) $wpdb->get_var( "SELECT COUNT(*) FROM $wpdb->postmeta pm LEFT JOIN $wpdb->posts p ON p.ID = pm.post_id WHERE p.ID IS NULL" ),
), JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES ), "\n";
