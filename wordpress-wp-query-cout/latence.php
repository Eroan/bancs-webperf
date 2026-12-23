<?php
// latence.php <étiquette> <hôte ou socket> : µs par requête et ms par connexion
[ , $nom, $h ] = $argv; $sock = $h[0] === '/' ? $h : null; $hote = $sock ? 'localhost' : $h; mysqli_report( MYSQLI_REPORT_ERROR | MYSQLI_REPORT_STRICT );
$conn = function ( $tls = false, $pers = false ) use ( $hote, $sock ) { $m = mysqli_init(); $m->real_connect( ( $pers ? 'p:' : '' ) . $hote, 'wp', 'banc', 'wp', 3306, $sock, $tls ? MYSQLI_CLIENT_SSL | MYSQLI_CLIENT_SSL_DONT_VERIFY_SERVER_CERT : 0 ); return $m; };
$med = function ( $v ) { sort( $v ); return $v[ intdiv( count( $v ), 2 ) ]; }; $sortie = array( $nom );
foreach ( array( false, true ) as $tls ) { if ( $sock && $tls ) { $sortie[] = ''; continue; } $m = $conn( $tls ); $nb = 300; $v = array(); for ( $i = 0; $i < $nb; $i++ ) { $t = hrtime( true ); $m->query( "SELECT option_value FROM wp_options WHERE option_name = 'blogname' LIMIT 1" )->fetch_row(); $v[] = ( hrtime( true ) - $t ) / 1000; } $sortie[] = round( $med( $v ) ); $chiffre = $m->query( "SHOW STATUS LIKE 'Ssl_cipher'" )->fetch_row()[1]; if ( (bool) $chiffre !== $tls ) fwrite( STDERR, "TÉMOIN TLS EN ÉCHEC $nom\n" ); $m->close(); }
foreach ( array( array( false, false ), array( true, false ), array( false, true ) ) as [ $tls, $pers ] ) { if ( $sock && $tls ) { $sortie[] = ''; continue; } $v = array(); for ( $i = 0; $i < 31; $i++ ) { $t = hrtime( true ); $m = $conn( $tls, $pers ); $v[] = ( hrtime( true ) - $t ) / 1000; $m->close(); } $sortie[] = round( $med( array_slice( $v, 1 ) ) ); }
echo implode( "\t", $sortie ), "\n";
