<?php
// Banc smarty-regex-replace-loading : le bloc publié (tpl/bloc.tpl, copié de la fiche du wiki) rendu par Smarty
// sur chaque cas de cas.json ; sortie attendue écrite avant la série. Une ligne JSON par cas sur la sortie standard.
require __DIR__ . '/vendor/autoload.php';
$s = new \Smarty\Smarty();
$s->setTemplateDir(__DIR__ . '/tpl'); $s->setCompileDir(__DIR__ . '/c'); $s->setForceCompile(true);
foreach (json_decode(file_get_contents(__DIR__ . '/cas.json'), true) as $c) {
    $s->assign('sub_menu_item', ['text' => $c['entree']]);
    $html = trim($s->fetch('bloc.tpl'));
    preg_match('#^<div class="html-block">\n?(.*?)\n?</div>$#s', $html, $m) or exit("bloc non reconnu : $html\n");
    echo json_encode(['cas' => $c['cas'], 'entree' => $c['entree'], 'attendu' => $c['attendu'], 'limite' => $c['limite'] ?? false,
                      'obtenu' => $m[1]], JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES), "\n";
}
echo json_encode(['smarty' => \Smarty\Smarty::SMARTY_VERSION, 'php' => PHP_VERSION]), "\n";
