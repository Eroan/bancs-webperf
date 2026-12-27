<?php
// Surcharge de isBot() posée sur la fonction d'une version donnée : verdict du cœur, puis de la surcharge.
$v = $argv[1];
preg_match('/public static function isBot\([^)]*\)\s*\{.*?\n    \}/s', file_get_contents(__DIR__ . "/vendor/Connection-$v.php"), $m) or exit("isBot introuvable\n");
eval('class ConnectionCore {' . $m[0] . '}');
require __DIR__ . '/surcharge/Connection.php';
$M = 'Mozilla/5.0 ';
$cas = array_map(fn ($l) => array_slice(explode("\t", $l), 0, 2), array_filter(file(__DIR__ . '/agents.tsv', FILE_IGNORE_NEW_LINES), fn ($l) => $l !== '' && $l[0] !== '#'));
$cas[] = ['WeChat, navigateur intégré', $M . '(Linux; Android 15; 2407 Build/AQ3A; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/134.0.0.0 Mobile Safari/537.36 MMWEBID/1 MicroMessenger/8.0.60 WeChat/arm64 MMWEBSDK/20250503'];
$cas[] = ['Robot qui se dit motorola', $M . '(Linux; Android 15; motorola edge 50; compatible; Googlebot/2.1; +http://www.google.com/bot.html)'];
foreach ($cas as [$nom, $ua]) {
    $_SERVER['HTTP_USER_AGENT'] = $ua;
    echo json_encode(['version' => $v, 'nom' => $nom, 'coeur' => ConnectionCore::isBot(), 'surcharge' => Connection::isBot()], JSON_UNESCAPED_UNICODE), "\n";
}
unset($_SERVER['HTTP_USER_AGENT']);
echo json_encode(['version' => $v, 'nom' => 'Aucun agent', 'coeur' => ConnectionCore::isBot(), 'surcharge' => Connection::isBot()], JSON_UNESCAPED_UNICODE), "\n";
