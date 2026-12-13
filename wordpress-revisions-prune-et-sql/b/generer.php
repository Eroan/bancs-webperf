<?php
// Lancé par wp eval-file : crée 3 articles et 12 modifications de contenu chacun, donc des révisions, toutes dans
// la même seconde ou presque (le tri par date seule ne suffit pas à départager). Imprime le compte par article.
$ids = array();
for ( $a = 1; $a <= 3; $a++ ) {
	$id = wp_insert_post( array( 'post_title' => "Article $a", 'post_content' => "version 0 de l'article $a", 'post_status' => 'publish' ) );
	for ( $v = 1; $v <= 12; $v++ ) {
		wp_update_post( array( 'ID' => $id, 'post_content' => "version $v de l'article $a" ) );
	}
	$ids[] = $id;
}
update_option( 'banc_articles', $ids, false );
update_option( 'banc_crochet_suppression', 0, false );
