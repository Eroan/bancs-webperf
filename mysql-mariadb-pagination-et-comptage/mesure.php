<?php /* mesure.php <hôte> : chaque requête 7 fois après un tour à vide ; « cas, page, ms médiane, empreinte du résultat, lignes lues » */
require '/b/commun.php'; $c = cnx($argv[1]); $W = "statut = 'publish'"; $R = [];
$m = function ($cas, $o, $f) use ($c) { $f(); $t = []; q($c, 'FLUSH STATUS'); $r = $f(); $lus = 0; foreach (q($c, "SHOW SESSION STATUS LIKE 'Handler_read%'")->fetch_all() as [$k, $v]) $lus += (int) $v; for ($i = 0; $i < 7; $i++) { $a = hrtime(true); $f(); $t[] = (hrtime(true) - $a) / 1e6; } sort($t); printf("%s\t%s\t%.3f\t%s\t%d\n", $cas, $o, $t[3], substr(md5(json_encode($r)), 0, 8), $lus); };
$ids = fn($s) => array_map('intval', array_column(q($c, $s)->fetch_all(MYSQLI_ASSOC), 'id'));
foreach ([0, 1000, 10000, 100000, 890000] as $o) {
  $m('OFFSET', $o, fn() => $ids("SELECT * FROM articles WHERE $W ORDER BY cree DESC, id DESC LIMIT 10 OFFSET $o"));
  $m('identifiants puis lignes', $o, fn() => $ids("SELECT a.* FROM articles a JOIN (SELECT id FROM articles WHERE $W ORDER BY cree DESC, id DESC LIMIT 10 OFFSET $o) p ON p.id = a.id ORDER BY a.cree DESC, a.id DESC"));
  $b = q($c, "SELECT cree, id FROM articles WHERE $W ORDER BY cree DESC, id DESC LIMIT 1 OFFSET " . max(0, $o - 1))->fetch_row();
  $m('repère', $o, $o ? fn() => $ids("SELECT * FROM articles WHERE $W AND cree <= '$b[0]' AND (cree < '$b[0]' OR id < $b[1]) ORDER BY cree DESC, id DESC LIMIT 10") : fn() => $ids("SELECT * FROM articles WHERE $W ORDER BY cree DESC, id DESC LIMIT 10"));
  if ($o) $m('repère en couple', $o, fn() => $ids("SELECT * FROM articles WHERE $W AND (cree, id) < ('$b[0]', $b[1]) ORDER BY cree DESC, id DESC LIMIT 10")); }
$v = fn($s) => q($c, $s)->fetch_row()[0];
$m('COUNT table', '', fn() => $v('SELECT COUNT(*) FROM articles')); $m('COUNT index', '', fn() => $v("SELECT COUNT(*) FROM articles WHERE $W")); $m('COUNT sans index', '', fn() => $v('SELECT COUNT(*) FROM articles WHERE auteur = 7')); $m('COUNT borné', '', fn() => $v("SELECT COUNT(*) FROM (SELECT 1 FROM articles WHERE $W LIMIT 1001) t"));
$m('CALC', '', function () use ($c, $ids, $v, $W) { $ids("SELECT SQL_CALC_FOUND_ROWS * FROM articles WHERE $W ORDER BY cree DESC, id DESC LIMIT 10"); return $v('SELECT FOUND_ROWS()'); });
printf("estimation\t\t0\t%d\t0\n", $v("SELECT table_rows FROM information_schema.tables WHERE table_name = 'articles' AND table_schema = 'banc'"));
