<?php
// Lancé par wp eval-file : code court factice, puis wp_kses_post() et do_shortcode() sur chaque forme de crochet,
// avec l'analyseur par défaut puis avec le filtre wp_kses_force_legacy_parser. Sortie : une ligne JSON.
add_shortcode( 'sitemap', fn() => 'EXECUTE' );
$formes = array(
	'crochets nus (témoin : exécuté)'              => '<code>[sitemap]</code>',
	'entité &#91;'                                  => '<code>&#91;sitemap&#93;</code>',
	'entité &#091;'                                 => '<code>&#091;sitemap&#093;</code>',
	'entité &lbrack;'                               => '<code>&lbrack;sitemap&rbrack;</code>',
	'crochets doublés'                              => '<code>[[sitemap]]</code>',
	'crochet ouvrant dans une balise (témoin : cité)' => '<code><span>[</span>sitemap]</code>',
	'crochets doublés, code court non enregistré'   => '<code>[[inconnu]]</code>',
);
$mesures = array();
foreach ( array( 'analyseur par défaut' => false, 'wp_kses_force_legacy_parser' => true ) as $nom => $force ) {
	if ( $force ) {
		add_filter( 'wp_kses_force_legacy_parser', '__return_true' );
	}
	foreach ( $formes as $lib => $html ) {
		$stocke    = wp_kses_post( $html );
		$rendu     = do_shortcode( $stocke );
		$mesures[] = array( 'analyseur' => $nom, 'forme' => $lib, 'entree' => $html, 'stocke' => $stocke, 'rendu' => $rendu, 'execute' => str_contains( $rendu, 'EXECUTE' ) );
	}
}
$priorites = array();
foreach ( array( 'the_content', 'widget_text_content', 'widget_block_content' ) as $h ) {
	$priorites[ $h ] = has_filter( $h, 'do_shortcode' );
}
echo 'JSON ', wp_json_encode( array( 'wordpress' => $GLOBALS['wp_version'], 'php' => PHP_VERSION, 'base' => $GLOBALS['wpdb']->get_var( 'select version()' ), 'priorites' => $priorites, 'mesures' => $mesures ), JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES ), "\n";
