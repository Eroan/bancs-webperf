<?php
/* wp eval-file valeurs.php : valeur d'autoload écrite selon l'appel et la taille. */
global $wpdb;
$lit = fn( $o ) => $wpdb->get_var( $wpdb->prepare( "SELECT autoload FROM $wpdb->options WHERE option_name = %s", $o ) );
$g = str_repeat( 'x', 160000 );
$cas = array(
	'add_option petite, sans parametre'       => fn() => add_option( 'val_a', 'p' ),
	'add_option 160 Ko, sans parametre'       => fn() => add_option( 'val_b', $g ),
	'add_option 160 Ko, true'                 => fn() => add_option( 'val_c', $g, '', true ),
	'add_option petite, false'                => fn() => add_option( 'val_d', 'p', '', false ),
);
$noms = array( 'val_a', 'val_b', 'val_c', 'val_d' );
foreach ( array_merge( $noms, array( 'val_e', 'val_f' ) ) as $o ) { delete_option( $o ); }
$i = 0;
foreach ( $cas as $k => $f ) { $f(); echo "$k : ", $lit( $noms[ $i++ ] ), "\n"; }
update_option( 'val_a', $g ); echo 'auto, puis valeur portee a 160 Ko : ', $lit( 'val_a' ), "\n";
update_option( 'val_a', 'p2' ); echo 'auto-off, puis valeur redevenue petite : ', $lit( 'val_a' ), "\n";
$wpdb->insert( $wpdb->options, array( 'option_name' => 'val_e', 'option_value' => 'p', 'autoload' => 'yes' ) ); wp_cache_flush();
update_option( 'val_e', $g ); echo 'ancienne ligne yes, puis valeur portee a 160 Ko : ', $lit( 'val_e' ), "\n";
wp_set_option_autoload( 'val_e', false ); echo 'wp_set_option_autoload( false ) : ', $lit( 'val_e' ), "\n";
update_option( 'val_e', $g . 'y' ); echo 'off, puis update_option sans parametre : ', $lit( 'val_e' ), "\n";
update_option( 'val_e', $g . 'z', true ); echo 'off, puis update_option avec true : ', $lit( 'val_e' ), "\n";
update_option( 'val_e', $g . 'z', false ); echo 'meme valeur, update_option avec false (valeur inchangee) : ', $lit( 'val_e' ), "\n";
foreach ( array_merge( $noms, array( 'val_e' ) ) as $o ) { delete_option( $o ); }
