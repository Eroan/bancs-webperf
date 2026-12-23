<?php
// mesure.php <hôte> <étiquette> <passages> : lit /b/brut/jeu.ser, écrit brut/mesures.tsv sur la sortie
class_exists( 'stdClass' ); [ , $h, $et, $n ] = $argv; $jeu = unserialize( file_get_contents( '/b/brut/jeu.ser' ) ); // objets : __PHP_Incomplete_Class conservés tels quels
$jeu = array_filter( $jeu, fn( $v ) => ! str_contains( serialize( $v ), 'O:' ) || ! preg_match( '/O:\d+:"(?!stdClass)/', serialize( $v ) ) ); // sans classes WordPress absentes ici
$r = new Redis(); $r->connect( $h, 6379 ); $S = array( 'php' => Redis::SERIALIZER_PHP, 'igbinary' => Redis::SERIALIZER_IGBINARY ); $C = array( 'aucune' => Redis::COMPRESSION_NONE, 'lzf' => Redis::COMPRESSION_LZF, 'lz4' => Redis::COMPRESSION_LZ4, 'zstd' => Redis::COMPRESSION_ZSTD );
$cas = array(); foreach ( $S as $s => $sv ) foreach ( $C as $c => $cv ) $cas[] = array( $s, $c, $sv, $cv );
$cl = array(); foreach ( $jeu as $k => $v ) { $l = strlen( serialize( $v ) ); $cl[ $l < 1024 ? 'petite' : ( $l < 10240 ? 'moyenne' : 'grande' ) ][] = $k; }
if ( $et === 'local' ) foreach ( $cl as $c => $ks ) fwrite( STDERR, "$c\t" . count( $ks ) . "\t" . array_sum( array_map( fn( $k ) => strlen( serialize( $jeu[ $k ] ) ), $ks ) ) . "\n" );
for ( $p = 0; $p <= $n; $p++ ) { $o = array_merge( array_slice( $cas, $p % 8 ), array_slice( $cas, 0, $p % 8 ) );
	foreach ( $o as [ $s, $c, $sv, $cv ] ) { $r->flushDB(); $r->setOption( Redis::OPT_SERIALIZER, $sv ); $r->setOption( Redis::OPT_COMPRESSION, $cv ); $lig = array( $et, $s, $c );
		foreach ( array( 'petite', 'moyenne', 'grande' ) as $t ) { $x = hrtime( true ); foreach ( $cl[ $t ] as $k ) $r->set( $k, $jeu[ $k ] ); $y = hrtime( true ); $lu = array(); foreach ( $cl[ $t ] as $k ) $lu[ $k ] = $r->get( $k ); $z = hrtime( true ); $lig[] = round( ( $y - $x ) / 1e3 ); $lig[] = round( ( $z - $y ) / 1e3 );
			if ( $p === 0 ) { foreach ( $lu as $k => $v ) if ( serialize( $v ) !== serialize( $jeu[ $k ] ) ) fwrite( STDERR, "TEMOIN $s $c $k différent\n" ); } }
		if ( $p === 1 ) { $m = 0; foreach ( $jeu as $k => $v ) $m += $r->rawCommand( 'MEMORY', 'USAGE', $k, 'SAMPLES', '0' ); $lig[] = $m; } else $lig[] = '';
		if ( $p ) echo implode( "\t", $lig ), "\n"; } }
