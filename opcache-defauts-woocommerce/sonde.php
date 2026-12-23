<?php // sonde OPcache sans opcache_get_status() : charge WordPress, puis compte les fichiers de la page absents du cache
header( 'Content-Type: text/plain; charset=utf-8' );
require __DIR__ . '/wp-load.php';
$f = array_filter( get_included_files(), fn( $x ) => __FILE__ !== $x );
$absents = array_filter( $f, fn( $x ) => ! opcache_is_script_cached( $x ) );
printf( "PHP %s, %s Mo, %s Mo de chaînes, %s fichiers\n", PHP_VERSION, ini_get( 'opcache.memory_consumption' ), ini_get( 'opcache.interned_strings_buffer' ), ini_get( 'opcache.max_accelerated_files' ) );
printf( "fichiers chargés : %d ; absents du cache : %d ; pic de mémoire : %.1f Mo\n", count( $f ), count( $absents ), memory_get_peak_usage() / 1048576 );
