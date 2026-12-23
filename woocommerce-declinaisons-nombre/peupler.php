<?php /* wp eval-file : quatre produits variables à 10, 30, 100 et 300 déclinaisons (taille × couleur), une image par couleur */
require_once ABSPATH . 'wp-admin/includes/image.php';
WC_Install::install(); WC_Install::newly_installed(); update_option( 'woocommerce_coming_soon', 'no' ); update_option( 'woocommerce_default_country', 'FR' ); update_option( 'woocommerce_currency', 'EUR' );
$d = wp_upload_dir(); $img = array();
for ( $i = 0; $i < 15; $i++ ) { $g = imagecreatetruecolor( 1200, 1200 ); mt_srand( $i ); for ( $k = 0; $k < 300; $k++ ) { imagefilledellipse( $g, mt_rand( 0, 1200 ), mt_rand( 0, 1200 ), mt_rand( 20, 300 ), mt_rand( 20, 300 ), imagecolorallocate( $g, mt_rand( 0, 255 ), mt_rand( 0, 255 ), mt_rand( 0, 255 ) ) ); }
	$f = $d['path'] . "/couleur-$i.jpg"; imagejpeg( $g, $f, 80 ); $id = wp_insert_attachment( array( 'post_mime_type' => 'image/jpeg', 'post_title' => "Couleur $i", 'post_status' => 'inherit' ), $f ); wp_update_attachment_metadata( $id, wp_generate_attachment_metadata( $id, $f ) ); $img[] = $id; }
foreach ( array( 10 => array( 5, 2 ), 30 => array( 6, 5 ), 100 => array( 10, 10 ), 300 => array( 20, 15 ) ) as $n => $dim ) {
	$T = array_map( fn( $i ) => 'T' . ( 34 + $i ), range( 0, $dim[0] - 1 ) ); $C = array_map( fn( $i ) => "Couleur $i", range( 0, $dim[1] - 1 ) ); $attrs = array();
	foreach ( array( 'Taille' => $T, 'Couleur' => $C ) as $nom => $o ) { $a = new WC_Product_Attribute(); $a->set_name( $nom ); $a->set_options( $o ); $a->set_visible( true ); $a->set_variation( true ); $attrs[] = $a; }
	$p = new WC_Product_Variable(); $p->set_name( "Produit à $n" ); $p->set_slug( "produit-$n" ); $p->set_attributes( $attrs ); $p->set_image_id( $img[0] ); $p->set_gallery_image_ids( array_slice( $img, 1, 3 ) ); $p->set_description( str_repeat( 'Coton et lin tissés. ', 40 ) ); $id = $p->save(); $k = 0;
	foreach ( $T as $i => $t ) foreach ( $C as $j => $c ) { $v = new WC_Product_Variation(); $v->set_parent_id( $id ); $v->set_attributes( array( 'taille' => $t, 'couleur' => $c ) ); $v->set_regular_price( 40 + $i ); if ( 0 === $k % 3 ) $v->set_sale_price( 30 + $i ); $v->set_manage_stock( true ); $v->set_stock_quantity( 5 ); $v->set_image_id( $img[ $j ] ); $v->set_sku( "S$n-$k" ); $v->save(); $k++; }
	WC_Product_Variable::sync( $id ); echo "$n $id ", count( wc_get_product( $id )->get_children() ), "\n"; }
