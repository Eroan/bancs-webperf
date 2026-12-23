<?php /* mesure.php <lien> <hôte redis> <hôte base> <passages> : une ligne par lecture ; ce que WordPress fait au début de chaque page, sans WordPress autour */
[, $lien, $hr, $hd, $n] = $argv; mysqli_report(MYSQLI_REPORT_ERROR | MYSQLI_REPORT_STRICT);
$db = new mysqli($hd, 'root', 'banc', 'wp'); $db->set_charset('utf8mb4');
$php = new Redis(); $php->connect($hr, 6379); $php->setOption(Redis::OPT_SERIALIZER, Redis::SERIALIZER_PHP);
$ign = new Redis(); $ign->connect($hr, 6379); $ign->setOption(Redis::OPT_SERIALIZER, Redis::SERIALIZER_IGBINARY);
$tailles = [100, 800, 3000, 10000]; $mots = preg_split('/[^a-zA-Z]+/', file_get_contents('/b/mesure.php') . implode(' ', get_defined_functions()['internal'])); mt_srand(5);
$valeur = function ($ko) use ($mots) { $o = []; $l = 0; while ($l < $ko * 1000) { $a = []; for ($i = 0; $i < 40; $i++) $a[$mots[array_rand($mots)] . $i] = $mots[array_rand($mots)] . ' ' . mt_rand(); $s = serialize($a); $l += strlen($s); $o[] = $s; } return $o; };
if ($lien === 'prepare') { foreach ($tailles as $t) { $v = $valeur($t); $tab = []; $db->query("CREATE TABLE o$t (option_id bigint unsigned auto_increment primary key, option_name varchar(191) unique, option_value longtext, autoload varchar(20), key autoload(autoload))");
    $st = $db->prepare("INSERT INTO o$t (option_name, option_value, autoload) VALUES (?, ?, 'on')"); foreach ($v as $i => $x) { $k = "opt_$i"; $st->bind_param('ss', $k, $x); $st->execute(); $tab[$k] = $x; } $php->set("p$t", $tab); $ign->set("i$t", $tab);
    printf("%d Ko : %d options, %d octets en base, %d en Redis (PHP), %d en Redis (igbinary)\n", $t, count($v), array_sum(array_map('strlen', $v)), $php->strlen("p$t"), $ign->strlen("i$t")); } exit; }
$cas = ['base' => function ($t) use ($db) { $r = $db->query("SELECT option_name, option_value FROM o$t WHERE autoload IN ('yes', 'on', 'auto-on', 'auto')"); $a = []; while ($x = $r->fetch_object()) $a[$x->option_name] = $x->option_value; return $a; }, 'redis' => fn($t) => $php->get("p$t"), 'igbinary' => fn($t) => $ign->get("i$t")];
foreach ($tailles as $t) foreach ($cas as $f) $f($t);
for ($i = 0; $i < $n; $i++) { $l = []; foreach ($tailles as $t) foreach ($cas as $c => $_) $l[] = [$t, $c]; shuffle($l); foreach ($l as [$t, $c]) { $d = hrtime(true); $a = $cas[$c]($t); $ms = (hrtime(true) - $d) / 1e6; printf("%s\t%d\t%s\t%.3f\t%d\n", $lien, $t, $c, $ms, count($a)); } }
