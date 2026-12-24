<?php /* wp eval-file mesure.php <etat> <phase> <tours> : pages par HTTP et requêtes par l'API, ordre tiré au sort, premier tour jeté */
[ $etat, $phase, $n ] = $args; global $wpdb; $c = curl_init(); mt_srand( 100 + (int) ( ( $phase - 1 ) / 2 ) ); // mêmes valeurs cherchées dans les deux états d'une paire de phases
$http = function ( $u, $adm ) use ( $c ) {
	curl_setopt_array( $c, array( CURLOPT_URL => 'http://127.0.0.1' . $u, CURLOPT_HTTPHEADER => array( 'Host: banc', "X-Banc: $adm" ), CURLOPT_RETURNTRANSFER => true, CURLOPT_TIMEOUT => 120 ) );
	$b = curl_exec( $c ); preg_match( '/banc (\d+) requetes ([\d.]+) sql/', $b, $m );
	return array( curl_getinfo( $c, CURLINFO_TOTAL_TIME ) * 1000, $m[2] ?? -1, curl_getinfo( $c, CURLINFO_RESPONSE_CODE ) . '/' . preg_match_all( '/<li class="[^"]*\bproduct\b|<tr id="post-\d+/', $b ) ); };
$sql = function ( $f ) use ( $wpdb ) {
	wp_cache_flush(); get_option( 'home' ); $wpdb->queries = array(); $a = microtime( true ); $r = $f();
	return array( ( microtime( true ) - $a ) * 1000, array_sum( array_column( $wpdb->queries, 1 ) ) * 1000, $r ); };
$q = fn( $x ) => $sql( function () use ( $x ) { $w = new WP_Query( $x + array( 'post_type' => 'annonce', 'posts_per_page' => 12, 'cache_results' => false ) ); return $w->post_count . '/' . $w->found_posts; } );
$auj = gmdate( 'Ymd' );
$O = array(
	'page : boutique' => fn() => $http( '/?post_type=product', 0 ),
	'page : boutique triée par prix' => fn() => $http( '/?post_type=product&orderby=price', 0 ),
	'page : fiche produit' => fn() => $http( '/?product=produit-7', 0 ),
	'administration : liste des produits' => fn() => $http( '/wp-admin/edit.php?post_type=product', 1 ),
	'administration : recherche d’un produit' => fn() => $http( '/wp-admin/edit.php?post_type=product&s=SKU7', 1 ),
	'champ égal à une valeur rare' => fn() => $q( array( 'meta_key' => '_ref', 'meta_value' => sprintf( 'ref-%05d', mt_rand( 1, 20000 ) ) ) ),
	'champ égal à une valeur sur 200' => fn() => $q( array( 'meta_key' => 'ville', 'meta_value' => 'ville-' . mt_rand( 1, 200 ) ) ),
	'date à venir, tri par cette date' => fn() => $q( array( 'meta_key' => 'date_fin', 'orderby' => 'meta_value', 'order' => 'ASC', 'meta_query' => array( array( 'key' => 'date_fin', 'value' => $auj, 'compare' => '>=' ) ) ) ),
	'nombre entre deux bornes (NUMERIC)' => fn() => $q( array( 'meta_query' => array( array( 'key' => 'prix', 'value' => array( 100000, 120000 ), 'compare' => 'BETWEEN', 'type' => 'NUMERIC' ) ) ) ),
	'trois champs à la fois' => fn() => $q( array( 'meta_query' => array( array( 'key' => 'ville', 'value' => 'ville-' . mt_rand( 1, 200 ) ), array( 'key' => 'pieces', 'value' => 3 ), array( 'key' => 'vendu', 'value' => 0 ) ) ) ),
	'champs de 100 contenus' => fn() => $sql( function () { $d = 9000000 + mt_rand( 1, 19000 ); return count( update_meta_cache( 'post', range( $d, $d + 99 ) ) ) . '/100'; } ),
	'écriture : 200 champs modifiés' => fn() => $sql( function () use ( $phase ) { static $tour = 0; $tour++; $d = 9000000 + mt_rand( 1, 19000 ); $k = 0; for ( $i = 0; $i < 200; $i++ ) { $k += (bool) update_post_meta( $d + $i, 'contact', "contact-$phase-$tour-$i" ); } return "$k/200"; } ),
	'écriture : 20 contenus à dix champs' => fn() => $sql( function () { $k = 0; for ( $i = 0; $i < 20; $i++ ) { $x = array(); for ( $f = 1; $f <= 10; $f++ ) { $x[ "champ_$f" ] = mt_rand( 1, 1000000 ); } $id = wp_insert_post( array( 'post_type' => 'annonce', 'post_status' => 'draft', 'post_title' => "neuf $i", 'meta_input' => $x ) ); $k += $id > 0; wp_delete_post( $id, true ); } return "$k/20"; } ),
);
for ( $t = -1; $t < (int) $n; $t++ ) { $k = array_keys( $O ); shuffle( $k ); foreach ( $k as $x ) { [ $ms, $s, $r ] = $O[ $x ](); if ( $t >= 0 ) { printf( "%s\t%d\t%s\t%.2f\t%.2f\t%s\n", $etat, $phase, $x, $ms, $s, $r ); } } }
