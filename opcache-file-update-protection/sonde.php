<?php
header('Content-Type: text/plain; charset=utf-8');
printf("opcache.enable             : %s\n", ini_get('opcache.enable') ?: '0');
if (function_exists('opcache_get_status')) {
    $s = opcache_get_status(false);
    if ($s) {
        $st = $s['opcache_statistics'];
        printf("mémoire utilisée           : %.1f Mo\n", $s['memory_usage']['used_memory'] / 1048576);
        printf("scripts / hits / misses    : %d / %d / %d\n", $st['num_cached_scripts'], $st['hits'], $st['misses']);
    } else {
        echo "OPcache ne tourne pas dans ce PHP\n";
    }
} else {
    // Fonction interdite par l'hébergeur, ou extension absente : ce n'est pas la même chose.
    printf("extension chargée          : %s\n", extension_loaded('Zend OPcache') ? 'oui' : 'non');
    printf("disable_functions          : %s\n", implode(', ', preg_grep('/^opcache_/', array_map('trim', explode(',', (string) ini_get('disable_functions'))))) ?: 'aucune fonction opcache_*');
    printf("mémoire / fichiers réglés  : %s / %s\n", ini_get('opcache.memory_consumption'), ini_get('opcache.max_accelerated_files'));
    if (function_exists('opcache_is_script_cached')) {
        printf("cette sonde est en cache   : %s\n", opcache_is_script_cached(__FILE__) ? 'oui (OPcache tourne)' : 'non (rejouer une seconde fois)');
    }
}
