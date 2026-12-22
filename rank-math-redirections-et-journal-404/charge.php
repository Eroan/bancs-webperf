<?php
/* wp eval-file charge.php <n> : n redirections actives, une adresse exacte chacune. */
global $wpdb;
$n = (int) $args[0];
$t = $wpdb->prefix . 'rank_math_redirections';
$wpdb->query( "TRUNCATE $t" ); $wpdb->query( "TRUNCATE {$t}_cache" );
for ( $i = 1; $i <= $n; $i += 500 ) {
	$v = array();
	for ( $j = $i; $j < $i + 500 && $j <= $n; $j++ ) {
		$src = serialize( array( array( 'ignore' => '', 'pattern' => "ancienne-adresse-$j", 'comparison' => 'exact' ) ) );
		$v[] = $wpdb->prepare( '(%s,%s,301,"active",NOW(),NOW())', $src, home_url( "/nouvelle-$j/" ) );
	}
	$wpdb->query( "INSERT INTO $t (sources,url_to,header_code,status,created,updated) VALUES " . implode( ',', $v ) );
}
echo $wpdb->get_var( "SELECT COUNT(*) FROM $t" ), " redirections\n";
