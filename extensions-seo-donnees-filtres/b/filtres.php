<?php
// Filtres de chaque extension, actifs seulement quand l'option banc_filtres nomme l'extension testée.
// « :robots » : second passage, filtre robots seul (un noindex retire la canonique et vide le plan de site).
[ $banc_ext, $banc_robots ] = array_pad( explode( ':', (string) get_option( 'banc_filtres' ) ), 2, '' );
if ( ! $banc_ext ) {
	return;
}
$banc_c     = (int) ( explode( ',', (string) get_option( 'banc_ids' ) )[2] ?? 0 );
$banc_titre = fn() => 'Titre par filtre';
$banc_desc  = fn() => 'Description par filtre';
$banc_canon = fn() => 'https://example.org/par-filtre/';
$banc_noeud = function ( $graphe ) {
	$graphe   = (array) $graphe;
	$graphe[] = [ '@type' => 'Thing', '@id' => 'https://example.org/#banc', 'name' => 'Nœud par filtre' ];
	return $graphe;
};
$banc_exclure = fn( $ids ) => array_merge( (array) $ids, [ $banc_c ] );
if ( $banc_robots ) {
	add_filter( 'wpseo_robots_array', fn( $r ) => array_merge( $r, [ 'index' => 'noindex' ] ) );
	add_filter( 'rank_math/frontend/robots', fn( $r ) => array_merge( $r, [ 'index' => 'noindex' ] ) );
	add_filter( 'aioseo_robots_meta', fn( $r ) => array_merge( $r, [ 'noindex' => 'noindex' ] ) );
	add_filter( 'seopress_titles_robots_attrs', fn( $r ) => array_merge( [ 'noindex' ], array_diff( (array) $r, [ 'index', 'index, follow' ] ) ) );
	add_filter( 'the_seo_framework_robots_meta_array', fn( $r ) => array_merge( $r, [ 'noindex' => 'noindex' ] ) );
	return;
}
switch ( $banc_ext ) {
	case 'wordpress-seo':
		add_filter( 'wpseo_title', $banc_titre );
		add_filter( 'wpseo_metadesc', $banc_desc );
		add_filter( 'wpseo_canonical', $banc_canon );
		add_filter( 'wpseo_schema_graph', $banc_noeud );
		add_filter( 'wpseo_exclude_from_sitemap_by_post_ids', $banc_exclure );
		break;
	case 'seo-by-rank-math':
		add_filter( 'rank_math/frontend/title', $banc_titre );
		add_filter( 'rank_math/frontend/description', $banc_desc );
		add_filter( 'rank_math/frontend/canonical', $banc_canon );
		add_filter( 'rank_math/json_ld', $banc_noeud, 99 );
		add_filter( 'rank_math/sitemap/entry', fn( $url, $type, $objet ) => 'post' === $type && (int) $objet->ID === $banc_c ? false : $url, 10, 3 );
		break;
	case 'all-in-one-seo-pack':
		add_filter( 'aioseo_title', $banc_titre );
		add_filter( 'aioseo_description', $banc_desc );
		add_filter( 'aioseo_canonical_url', $banc_canon );
		add_filter( 'aioseo_schema_output', $banc_noeud );
		add_filter( 'aioseo_sitemap_exclude_posts', $banc_exclure );
		break;
	case 'wp-seopress':
		add_filter( 'seopress_titles_title', $banc_titre );
		add_filter( 'seopress_titles_desc', $banc_desc );
		// Ce filtre reçoit et rend la balise entière, pas l'adresse.
		add_filter( 'seopress_titles_canonical', fn() => '<link rel="canonical" href="https://example.org/par-filtre/">' );
		// Le graphe unique est un réglage, éteint par défaut : sans lui, seopress_schemas_graph n'est pas appelé.
		add_filter( 'seopress_schemas_graph_enabled', '__return_true' );
		add_filter( 'seopress_schemas_graph', $banc_noeud );
		add_filter( 'seopress_sitemaps_single_query', function ( $a ) use ( $banc_c ) {
			$a['post__not_in'] = array_merge( $a['post__not_in'] ?? [], [ $banc_c ] );
			return $a;
		} );
		break;
	case 'autodescription':
		add_filter( 'the_seo_framework_title_from_generation', $banc_titre );
		add_filter( 'the_seo_framework_generated_description', $banc_desc );
		add_filter( 'the_seo_framework_meta_render_data', function ( $balises ) {
			if ( isset( $balises['canonical'] ) ) {
				$balises['canonical']['attributes']['href'] = 'https://example.org/par-filtre/';
			}
			return $balises;
		} );
		add_filter( 'the_seo_framework_schema_graph_data', $banc_noeud );
		add_filter( 'the_seo_framework_sitemap_exclude_ids', $banc_exclure );
		break;
}
