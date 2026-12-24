<?php // charge.php <hôte> <durée s> <sortie> <numéro> : un visiteur, 25 pages par seconde ; une page sur cinq écrit (métadonnée, option, commande)
[, $h, $duree, $f, $k] = $argv; $k = (int) $k;
	mysqli_report(MYSQLI_REPORT_ERROR | MYSQLI_REPORT_STRICT); $m = new mysqli($h, 'root', 'banc', 'wp'); mt_srand($k + 1); $s = fopen("$f.$k", 'w'); $t0 = microtime(true); $i = 0;
	while (($prevu = $t0 + $i * .04) < $t0 + $duree) { $x = $prevu - microtime(true); if ($x > 0) usleep((int) ($x * 1e6)); $id = mt_rand(1, 100000); $d = microtime(true);
		foreach ([mt_rand(1, 2000), mt_rand(1, 2000)] as $o) $m->query("SELECT option_value FROM wp_options WHERE option_name = 'option_$o'")->fetch_all();
		$m->query("SELECT * FROM wp_posts WHERE ID = $id")->fetch_all(); $m->query("SELECT * FROM wp_postmeta WHERE post_id = $id")->fetch_all(); $l = microtime(true); $e = 0;
		if ($i % 5 === 0) { $m->query("INSERT INTO wp_postmeta (post_id, meta_key, meta_value) VALUES ($id, 'vue', '1')"); $m->query("UPDATE wp_options SET option_value = '$d' WHERE option_name = 'option_" . ($k + 1) . "'"); $m->query("INSERT INTO commandes (t, v) VALUES ($d, 'x')"); $e = microtime(true) - $l; }
		// l'attente compte depuis l'heure prévue : une page retenue retarde les suivantes du même visiteur
		fprintf($s, "%.4f\t%.3f\t%.3f\t%.3f\n", $prevu, ($l - $d) * 1000, $e * 1000, (microtime(true) - $prevu) * 1000); $i++; }
