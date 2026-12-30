<?php
/**
 * Appels à MD5(), SHA1() ou SHA() dans les chaînes SQL des extensions (jetons PHP, commentaires exclus).
 * Usage : php extensions.php <dossier de zips ou de dossiers> ; une ligne par trouvaille : extension, fichier, ligne, extrait.
 * Écarte vendor/…/tests, et une chaîne en minuscules sans mot-clé SQL en capitales.
 */
ini_set('memory_limit', '2G');
$fn  = '/(?<![\w>$:\\\\-])(?:MD5|SHA1?)\s*\(/';
$min = '/(?<![\w>$:\\\\-])(?:md5|sha1?)\s*\(/';
$sql = '/\b(?:SELECT|UPDATE|INSERT|DELETE|WHERE|SET|JOIN|VALUES|GROUP BY|ORDER BY|CONCAT|GENERATED)\b/';
function examine(string $ext, string $fichier, string $code): void
{
    global $fn, $min, $sql;
    if (!preg_match('/(?:md5|sha1?)\s*\(/i', $code) || preg_match('#/tests?/#i', $fichier)) return;
    foreach (@token_get_all($code) as $t) {
        if (!is_array($t) || !in_array($t[0], [T_CONSTANT_ENCAPSED_STRING, T_ENCAPSED_AND_WHITESPACE], true)) continue;
        if (preg_match($fn, $t[1]) || (preg_match($min, $t[1]) && preg_match($sql, $t[1]))) {
            echo $ext, "\t", $fichier, "\t", $t[2], "\t", substr(preg_replace('/\s+/', ' ', $t[1]), 0, 200), "\n";
        }
    }
}
$lus = 0;
foreach (glob($argv[1] . '/*') as $p) {
    $ext = basename($p, '.zip');
    if (is_dir($p)) {
        foreach (new RecursiveIteratorIterator(new RecursiveDirectoryIterator($p, FilesystemIterator::SKIP_DOTS)) as $f) {
            if ($f->getExtension() === 'php') examine($ext, substr((string) $f, strlen($p) + 1), file_get_contents((string) $f));
        }
    } else {
        $z = new ZipArchive();
        if ($z->open($p) !== true) { fwrite(STDERR, "illisible : $ext\n"); continue; }
        for ($i = 0; $i < $z->numFiles; $i++) {
            $n = $z->getNameIndex($i);
            if (str_ends_with($n, '.php')) examine($ext, $n, (string) $z->getFromIndex($i));
        }
        $z->close();
    }
    $lus++;
}
fwrite(STDERR, "$lus paquet(s) lu(s)\n");
