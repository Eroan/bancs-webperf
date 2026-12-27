<?php
// Connection::isBot() de trois versions de PrestaShop, extraite telle quelle, appelée sur chaque agent de agents.tsv.
$versions = ['8.2.9' => 'Connection-8.2.9.php', '9.2.2' => 'Connection-9.2.2.php', '9.3' => 'Connection-9.3-b2385f7.php'];
$fonctions = [];
foreach ($versions as $v => $f) {
    preg_match('/public static function isBot\([^)]*\)\s*\{(.*?)\n    \}/s', file_get_contents(__DIR__ . "/vendor/$f"), $m) or exit("isBot introuvable dans $f\n");
    $fonctions[$v] = eval('return function ($userAgent = null) {' . $m[1] . '};');
}
foreach (file(__DIR__ . '/agents.tsv', FILE_IGNORE_NEW_LINES) as $l) {
    if ($l === '' || $l[0] === '#') continue;
    [$nom, $ua, $a, $b, $c] = explode("\t", $l);
    $_SERVER['HTTP_USER_AGENT'] = $ua;
    $r = ['nom' => $nom, 'agent' => $ua, 'attendu' => ['8.2.9' => $a, '9.2.2' => $b, '9.3' => $c]];
    foreach ($fonctions as $v => $f) $r['obtenu'][$v] = $f() ? 'r' : 'v';
    echo json_encode($r, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES | JSON_THROW_ON_ERROR), "\n";
}
echo json_encode(['php' => PHP_VERSION]), "\n";
