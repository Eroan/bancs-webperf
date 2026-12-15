<?php
// Variante « cible » : reconstruit chaque indexable dont l'adresse diffère de celle de WordPress.
use Yoast\WP\SEO\Builders\Indexable_Builder;
use Yoast\WP\SEO\Repositories\Indexable_Repository;
$repo    = YoastSEO()->classes->get( Indexable_Repository::class );
$builder = YoastSEO()->classes->get( Indexable_Builder::class );
$n = 0;
foreach ( $repo->query()->where_in( 'object_type', [ 'post', 'term' ] )->find_many() as $i ) {
	$wp = $i->object_type === 'post' ? get_permalink( $i->object_id ) : get_term_link( (int) $i->object_id );
	if ( is_string( $wp ) && $wp !== $i->permalink ) {
		$builder->build_for_id_and_type( $i->object_id, $i->object_type, $i );
		echo "reconstruit {$i->object_type} {$i->object_id}\n";
		$n++;
	}
}
echo "RÉPARATION : $n indexable(s) reconstruit(s)\n";
