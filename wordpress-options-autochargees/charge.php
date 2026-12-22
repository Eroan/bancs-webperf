<?php
/* wp eval-file charge.php <n> : pose n options de 100 Ko autochargées, retire les autres options du banc. */
global $wpdb;
$n = (int) $args[0];
foreach ( $wpdb->get_col( "SELECT option_name FROM $wpdb->options WHERE option_name LIKE 'banc\\_%'" ) as $o ) { delete_option( $o ); }
for ( $i = 0; $i < $n; $i++ ) { add_option( "banc_$i", substr( base64_encode( random_bytes( 80000 ) ), 0, 100000 ), '', true ); }
echo "charge $n\n";
