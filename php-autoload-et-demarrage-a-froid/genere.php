<?php /* projet Composer : 3 000 classes PSR-4 réparties dans 60 espaces de noms ; la page en charge 300 */
@mkdir('/app/src', 0777, true); $l = [];
for ($i = 0; $i < 3000; $i++) { $ns = 'N' . ($i % 60); @mkdir("/app/src/$ns"); $m = '';
  for ($j = 0; $j < 8; $j++) $m .= "    public function m$j(array \$a, int \$n = $j): array { \$r = []; foreach (\$a as \$k => \$v) { if (\$n > $j && is_string(\$v)) { \$r[\$k] = strtoupper(\$v) . '$i-$j'; } else { \$r[\$k] = [\$v, \$n * $i]; } } return \$r; }\n";
  file_put_contents("/app/src/$ns/C$i.php", "<?php\ndeclare(strict_types=1);\nnamespace Banc\\$ns;\nfinal class C$i\n{\n    public const ID = $i;\n    private array \$etat = ['a' => 1, 'b' => [2, 3]];\n$m}\n"); if ($i % 10 === 0) $l[] = "Banc\\$ns\\C$i"; }
file_put_contents('/app/composer.json', json_encode(['name' => 'agence/banc', 'autoload' => ['psr-4' => ['Banc\\' => 'src/']]], JSON_UNESCAPED_SLASHES));
file_put_contents('/app/liste.php', '<?php return ' . var_export($l, true) . ';');
file_put_contents('/app/index.php', '<?php $a = hrtime(true); require "/app/vendor/autoload.php"; $n = 0; foreach (require "/app/liste.php" as $c) { $n += $c::ID; } printf("%d\t%.3f", $n, (hrtime(true) - $a) / 1e6);');
file_put_contents('/app/prechargement.php', '<?php require "/app/vendor/autoload.php"; foreach (require "/app/liste.php" as $c) class_exists($c);');
