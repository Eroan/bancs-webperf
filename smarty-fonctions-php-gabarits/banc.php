<?php
// Usage : php banc.php <version>. Une ligne JSON par gabarit rendu, puis une ligne de contexte.
error_reporting(E_ALL);
$v = $argv[1];
require __DIR__ . "/vendor/smarty-$v/libs/Smarty.class.php";
$classe = class_exists('Smarty\\Smarty') ? 'Smarty\\Smarty' : 'Smarty';
$avis = [];
set_error_handler(function ($n, $m) use (&$avis) {
    if (!str_contains($m, 'Implicitly') && !str_contains($m, 'nullable')) {
        $avis[] = ['niveau' => $n, 'message' => $m];
    }
    return true;
});
$cas = [
    'strpos en condition' => '{if strpos($s,"b")!==false}oui{/if}',
    'preg_match en condition' => '{if preg_match("/b/",$s)}oui{/if}',
    'mt_rand en modificateur' => '{assign var=i value=10|mt_rand:10}{$i}',
    'var_dump en modificateur' => '{$s|@var_dump}',
    'regex_replace (modificateur de Smarty)' => '{$s|regex_replace:"/b/":"X"}',
    'portée globale' => '{assign var=g value=1 scope="global"}{$g}',
];
foreach ([false, true] as $enregistrees) {
    foreach ($cas as $nom => $gabarit) {
        $avis = [];
        $s = new $classe();
        $s->setCompileDir(sys_get_temp_dir() . "/banc-smarty-$v-" . (int) $enregistrees);
        $s->force_compile = true;
        $s->assign('s', 'abc');
        if ($enregistrees) {
            foreach (['strpos', 'preg_match', 'mt_rand', 'var_dump'] as $f) {
                $s->registerPlugin('modifier', $f, $f);
            }
        }
        $erreur = null;
        $sortie = '';
        try {
            ob_start();
            $r = $s->fetch('string:' . $gabarit);
            $sortie = trim(preg_replace('/\s+/', ' ', ob_get_clean() . $r));
        } catch (Throwable $e) {
            ob_end_clean();
            $erreur = $e->getMessage();
        }
        echo json_encode(['version' => $v, 'cas' => $nom, 'gabarit' => $gabarit, 'enregistrees' => $enregistrees, 'sortie' => $sortie, 'erreur' => $erreur, 'avis' => $avis], JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES), "\n";
    }
}
echo json_encode(['meta' => true, 'version' => $v, 'smarty' => $classe::SMARTY_VERSION, 'php' => PHP_VERSION]), "\n";
