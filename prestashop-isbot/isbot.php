<?php
// Banc prestashop-isbot : Connection::isBot() de PrestaShop 9.2.1, extraite telle quelle de vendor/Connection.php,
// appelée sur chaque agent de agents.tsv. Sortie JSON (une ligne par agent) sur la sortie standard.
$src = file_get_contents(__DIR__ . '/vendor/Connection.php');
preg_match('/public static function isBot\(\$userAgent = null\)\s*\{(.*?)\n    \}/s', $src, $m) or exit("isBot introuvable\n");
eval('function isBot($userAgent = null) {' . $m[1] . '}');
foreach (file(__DIR__ . '/agents.tsv', FILE_IGNORE_NEW_LINES) as $l) {
    if ($l === '' || $l[0] === '#') continue;
    [$nom, $ua, $att] = explode("\t", $l);
    if ($ua[0] === '@') {
        [$f, $c] = explode(':', substr($ua, 1));
        preg_match("/$c = '([^']+)'/", file_get_contents(__DIR__ . "/vendor/$f"), $u) or exit("$c introuvable dans $f\n");
        $ua = $u[1];
    }
    echo json_encode(['nom' => $nom, 'agent' => $ua, 'attendu' => $att === 'true', 'obtenu' => isBot($ua)], JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES), "\n";
}
echo json_encode(['php' => PHP_VERSION, 'commentaire_liste' => preg_match('#// Last updated : ([0-9-]+)#', $src, $d) ? $d[1] : null]), "\n";
