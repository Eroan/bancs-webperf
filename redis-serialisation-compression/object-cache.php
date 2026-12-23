<?php
// Drop-in de banc : cache en mémoire du processus, note chaque valeur persistante écrite.
require ABSPATH . WPINC . '/class-wp-object-cache.php';
class Banc_Cache extends WP_Object_Cache { public static $np = array(); public static $jeu = array();
	private function note( $k, $d, $g ) { $g = $g ?: 'default'; if ( ! isset( self::$np[ $g ] ) ) self::$jeu[ "$g:$k" ] = $d; }
	public function set( $key, $data, $group = 'default', $expire = 0 ) { $this->note( $key, $data, $group ); return parent::set( $key, $data, $group, $expire ); } }
function wp_cache_init() { $GLOBALS['wp_object_cache'] = new Banc_Cache(); }
function wp_cache_add_non_persistent_groups( $g ) { foreach ( (array) $g as $x ) Banc_Cache::$np[ $x ] = 1; }
require ABSPATH . WPINC . '/cache-compat.php';
foreach ( array( 'add' => '$k,$d,$g="",$e=0|$k,$d,$g,(int)$e', 'set' => '$k,$d,$g="",$e=0|$k,$d,$g,(int)$e', 'replace' => '$k,$d,$g="",$e=0|$k,$d,$g,(int)$e', 'delete' => '$k,$g=""|$k,$g', 'incr' => '$k,$o=1,$g=""|$k,$o,$g', 'decr' => '$k,$o=1,$g=""|$k,$o,$g', 'flush' => '|', 'switch_to_blog' => '$b|(int)$b' ) as $f => $a ) { [ $p, $q ] = explode( '|', $a ); if ( ! function_exists( "wp_cache_$f" ) ) eval( "function wp_cache_$f($p){return \$GLOBALS['wp_object_cache']->$f($q);}" ); }
function wp_cache_get( $k, $g = '', $f = false, &$t = null ) { return $GLOBALS['wp_object_cache']->get( $k, $g, $f, $t ); }
function wp_cache_add_global_groups( $g ) { $GLOBALS['wp_object_cache']->add_global_groups( $g ); }
function wp_cache_close() { return true; }
function wp_cache_supports( $f ) { return false; }
register_shutdown_function( function () { if ( Banc_Cache::$jeu && PHP_SAPI !== 'cli' ) file_put_contents( '/tmp/jeu/' . uniqid( '', true ), serialize( array( $_SERVER['REQUEST_URI'], Banc_Cache::$jeu ) ) ); } );
