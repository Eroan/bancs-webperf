<?php
// php wordpress.php <dossier wp-includes de WordPress 7.2> : passe le bloc dans le filtre publié, avec la vraie API HTML de WordPress.
$w = $argv[1]; $filtres = [];
function add_filter( $n, $f ) { global $filtres; $filtres[ $n ] = $f; }
function wp_unique_id( $p = '' ) { static $i = 0; return $p . ++$i; }
function __( $t ) { return $t; } function _doing_it_wrong( $f, $m ) { fwrite( STDERR, "$f : $m\n" ); exit( 1 ); }
function esc_attr( $t ) { return htmlspecialchars( $t, ENT_QUOTES, 'UTF-8', false ); } function wp_kses_uri_attributes() { return []; }
require "$w/compat-utf8.php"; require "$w/utf8.php";
foreach ( [ 'attribute-token', 'span', 'text-replacement', 'decoder', 'tag-processor' ] as $c ) require "$w/html-api/class-wp-html-$c.php";
require __DIR__ . '/pages/wp-titre-tableau.php'; $f = $filtres['render_block_core/table']; $bloc = file_get_contents( __DIR__ . '/pages/wp-bloc-tableau.html' );
$sans = str_replace( '<figcaption class="wp-element-caption">Prix de livraison</figcaption>', '', $bloc );
$rendu = $f( $bloc );
$ok = $f( $sans ) === $sans && $f( $rendu ) === $rendu && str_contains( $rendu, 'aria-labelledby="titre-tableau-1"' ) && str_contains( $rendu, 'id="titre-tableau-1"' );
file_put_contents( __DIR__ . '/pages/wp-rendu.html', $rendu ); echo $rendu, $ok ? "filtre conforme\n" : "ÉCHEC\n"; exit( $ok ? 0 : 1 );
