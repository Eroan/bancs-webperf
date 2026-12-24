<?php /* mesure.php <tours> <id produit> <cas…> : une requête à la fois, cas tiré au sort à chaque tour */
[, $n, $id] = $argv; $V = array_slice( $argv, 3 ); $panier = trim( file_get_contents( '/r/panier.txt' ) );
$h = curl_init( 'http://wpfr-' . $V[0] . "/?add-to-cart=$id" ); curl_setopt_array( $h, [ CURLOPT_HTTPHEADER => [ 'Host: banc' ], CURLOPT_RETURNTRANSFER => true, CURLOPT_HEADER => true ] ); preg_match_all( '/^set-cookie: ([^;]+)/mi', curl_exec( $h ), $m ); $cookie = implode( '; ', $m[1] );
$P = [ 'article' => [ '/?p=1', 0 ], 'boutique' => [ '/?post_type=product', 0 ], 'fiche produit' => [ '/?product=variable-3', 0 ], 'panier' => [ "/?page_id=$panier", 0 ],
	'administration : tableau de bord' => [ '/wp-admin/index.php', 1 ], 'administration : liste des produits' => [ '/wp-admin/edit.php?post_type=product', 1 ], 'administration : modifier un article' => [ '/wp-admin/post.php?post=1&action=edit', 1 ] ];
$une = function ( $v, $p ) use ( $P, $cookie ) {
	static $H = []; $c = $H[ $v ] ??= curl_init();
	curl_setopt_array( $c, [ CURLOPT_URL => "http://wpfr-$v" . $P[ $p ][0], CURLOPT_HTTPHEADER => [ 'Host: banc', 'X-Banc: ' . $P[ $p ][1] ], CURLOPT_RETURNTRANSFER => true, CURLOPT_COOKIE => $p === 'panier' ? $cookie : '', CURLOPT_TIMEOUT => 60 ] );
	$b = curl_exec( $c ); return [ curl_getinfo( $c, CURLINFO_TOTAL_TIME ) * 1000, curl_getinfo( $c, CURLINFO_RESPONSE_CODE ), (string) $b ]; };
foreach ( $V as $v ) { for ( $i = 0; $i < 8; $i++ ) { foreach ( $P as $p => $_ ) { $une( $v, $p ); } } }
$ordre = $V;
for ( $t = 0; $t < (int) $n; $t++ ) { foreach ( $P as $p => $_ ) { shuffle( $ordre ); foreach ( $ordre as $v ) {
	[ $ms, $code, $b ] = $une( $v, $p ); $q = preg_match( '/<!-- banc ([\d.]+) ms ([\d.]+) mo (\d+) fichiers (\d+) l10n -->/', $b, $m ); preg_match( '/<html[^>]*lang="([^"]+)"/', $b, $l );
	printf( "%s\t%s\t%.2f\t%d\t%d\t%s\t%s\t%s\t%s\t%d\t%d\t%d\t%d\n", $v, $p, $ms, $code, $q, $l[1] ?? '', $m[2] ?? -1, $m[3] ?? -1, $m[4] ?? -1, strlen( $b ), strlen( gzencode( $b, 6 ) ), $p === 'panier' ? (int) str_contains( rawurldecode( $b ), 'Produit 7' ) : 1, strlen( gzencode( implode( '', preg_match_all( '#<script[^>]*id="[^"]*-js-translations"[^>]*>.*?</script>#s', $b, $z ) ? $z[0] : array() ), 6 ) ) ); } } }
foreach ( $V as $v ) { file_put_contents( "/r/etat-$v.json", file_get_contents( "http://wpfr-$v/?etat=1", false, stream_context_create( [ 'http' => [ 'header' => 'Host: banc' ] ] ) ) ); }
