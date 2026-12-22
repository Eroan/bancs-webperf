<?php
// Témoin du banc : ce que le PHP du serveur web voit vraiment des réglages. Dernière ligne : JSON.
// opcache_get_status() n'est appelée que si OPcache est actif : sous PHP 8.1.34, elle fait planter le processus quand il est coupé.
require __DIR__ . '/config/config.inc.php';
$s = Context::getContext()->smarty;
echo "\n", json_encode([
    'debogage' => _PS_MODE_DEV_, 'profilage' => _PS_DEBUG_PROFILING_,
    'cache_smarty' => (int) Configuration::get('PS_SMARTY_CACHE'), 'force_compile' => (bool) $s->force_compile,
    'opcache' => ini_get('opcache.enable') && (opcache_get_status(false)['opcache_enabled'] ?? false),
]);
