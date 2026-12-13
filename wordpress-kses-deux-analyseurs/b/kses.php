<?php
// Lancé par wp eval-file : wp_kses() avec la liste $allowedposttags sur chaque entrée, analyseur par défaut puis
// ancien analyseur forcé par le filtre wp_kses_force_legacy_parser. Sortie : une ligne JSON.
global $allowedposttags;
$entrees = array(
	'témoin : paragraphe autorisé'            => '<p>Bonjour</p>',
	'témoin : balise script non autorisée'    => 'Clic <script>alert(1)</script>!',
	'entités numériques de crochets'          => '<p>&#91;sitemap&#93;</p>',
	'esperluette nue suivie de sect'          => '<code>/?preview=true&section=a</code>',
	'noscript entre deux paragraphes'         => '<p>A</p><noscript><img src="x.png"></noscript><p>B</p>',
	'chevrons nus dans le texte'              => 'moins de <500 € et >5 ans',
	'SVG en ligne, non autorisé'              => '<p>A</p><svg width="10" height="10"><circle r="4"/></svg><p>B</p>',
	'commentaires de blocs'                   => "<!-- wp:paragraph {\"align\":\"center\"} -->\n<p class=\"has-text-align-center\">A</p>\n<!-- /wp:paragraph -->",
	'balises en capitales, attribut sans guillemets, barre finale' => "<P CLASS=a>A<BR/></P>",
	'entrée tronquée'                         => '<p>A</p><butto',
	'commentaire HTML malformé'               => '<p>A</p><!--> B --><p>C</p>',
	'style non autorisé'                      => '<p>A</p><style>p{color:red}</style><p>B</p>',
);
$filtre_initial = apply_filters( 'wp_kses_force_legacy_parser', false ); // lu avant toute intervention du banc
$mesures = array();
foreach ( array( 'analyseur par défaut' => false, 'wp_kses_force_legacy_parser' => true ) as $nom => $force ) {
	if ( $force ) {
		add_filter( 'wp_kses_force_legacy_parser', '__return_true' );
	}
	foreach ( $entrees as $lib => $html ) {
		$mesures[] = array( 'analyseur' => $nom, 'cas' => $lib, 'entree' => $html, 'sortie' => wp_kses( $html, $allowedposttags ) );
	}
}
echo 'JSON ', wp_json_encode( array(
	'wordpress' => $GLOBALS['wp_version'], 'php' => PHP_VERSION, 'base' => $GLOBALS['wpdb']->get_var( 'select version()' ),
	'filtre_par_defaut' => $filtre_initial,
	'fonction_nouvelle' => function_exists( 'wp_sanitize_html_kses' ),
	'mesures' => $mesures ), JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES ), "\n";
