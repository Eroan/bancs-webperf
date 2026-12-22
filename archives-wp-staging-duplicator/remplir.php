<?php // wp eval-file : octets et lignes connus, cas pièges, préproduction déclarée à WP Staging.
global $wpdb;
$u = wp_upload_dir()['basedir']; $r = ABSPATH;
mt_srand(7); $alea = function ($n) { $s = ''; while (strlen($s) < $n) { $s .= pack('N', mt_rand()); } return substr($s, 0, $n); };
@mkdir("$u/2026/été", 0755, true); @mkdir("{$r}dossier-racine"); @mkdir("{$r}preprod/wp-content/uploads", 0755, true);
$f = [
  "$u/2026/été/L’affiche d’août.txt" => "accent, apostrophe courbe\n",
  "$u/vide.txt" => '', "$u/un-octet.bin" => 'x',
  "$u/binaire-3mo.pdf" => $alea(3 * 1048576 + 17), "$u/texte-2mo.txt" => str_repeat("ligne répétée\n", 150000),
  "$u/balises.txt" => "<F><RP>piege</RP></F>\n</G></A>\n",
  "$u/archive.gz" => gzencode('gz'), "$u/reste.tmp" => 'tmp', "$u/petit.zip" => $alea(1000),
  "{$r}robots.txt" => "User-agent: *\n", "{$r}dossier-racine/note.txt" => "racine\n",
  "{$r}preprod/wp-config.php" => "<?php // préproduction\n", "{$r}preprod/wp-content/uploads/maquette.txt" => "perdu ?\n",
];
foreach ($f as $p => $c) { file_put_contents($p, $c); }
foreach (["$u/gros-201mo.mp4" => 201, "$u/gros-51mo.zip" => 51] as $p => $mo) { $h = fopen($p, 'wb'); ftruncate($h, $mo * 1048576); fclose($h); }
$wpdb->query("DROP TABLE IF EXISTS wp_banc"); $wpdb->query("CREATE TABLE wp_banc (id INT PRIMARY KEY, t LONGTEXT NULL, b BLOB NULL, n INT NULL) CHARACTER SET utf8mb4");
$t = ["l'été d\"août \\ 😀", null, "deux\nlignes\n(\"piège\")\nINSERT INTO `wp_x` VALUES (1);\nCREATE TABLE piege", '', "','NULL','"];
foreach ($t as $i => $v) { $wpdb->insert('wp_banc', ['id' => $i + 1, 't' => $v, 'b' => $i % 2 ? null : $alea(300), 'n' => $i ?: null]); }
$wpdb->query("CREATE TABLE IF NOT EXISTS wpstg0_options (id INT PRIMARY KEY, v TEXT)"); $wpdb->query("REPLACE INTO wpstg0_options VALUES (1, 'préproduction')");
update_option('wpstg_staging_sites', ['preprod' => ['cloneName' => 'preprod', 'directoryName' => 'preprod', 'path' => "{$r}preprod/", 'url' => home_url('/preprod'), 'number' => 0, 'version' => '4.25.0', 'status' => 'finished', 'prefix' => 'wpstg0_', 'datetime' => time()]]);
set_transient('banc', 'transient', 3600);
echo "REMPLI : ", count($f) + 2, " fichiers, ", $wpdb->get_var('SELECT COUNT(*) FROM wp_banc'), " lignes\n";
