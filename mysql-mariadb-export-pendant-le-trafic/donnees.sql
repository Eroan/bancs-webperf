SET SESSION group_concat_max_len = 100000; -- 1 024 octets d'usine sous MySQL : l'insertion serait refusée
-- environ 1 Go à la forme de WordPress : 100 000 articles de 6 Ko, 2 000 000 de métadonnées, une table de commandes
CREATE TABLE d (n INT PRIMARY KEY); INSERT INTO d VALUES (0),(1),(2),(3),(4),(5),(6),(7),(8),(9);
CREATE TABLE n (n INT PRIMARY KEY); INSERT INTO n SELECT a.n+10*b.n+100*c.n+1000*e.n+10000*f.n+1 FROM d a, d b, d c, d e, d f;
CREATE TABLE wp_options (option_id BIGINT UNSIGNED NOT NULL AUTO_INCREMENT PRIMARY KEY, option_name VARCHAR(191) NOT NULL, option_value LONGTEXT NOT NULL, autoload VARCHAR(20) NOT NULL, UNIQUE KEY (option_name)) ENGINE=InnoDB;
INSERT INTO wp_options SELECT n, CONCAT('option_', n), REPEAT(MD5(n), 8), 'off' FROM n WHERE n <= 2000;
CREATE TABLE wp_posts (ID BIGINT UNSIGNED NOT NULL AUTO_INCREMENT PRIMARY KEY, post_date DATETIME NOT NULL, post_content LONGTEXT NOT NULL, post_title TEXT NOT NULL, post_status VARCHAR(20) NOT NULL, KEY sd (post_status, post_date)) ENGINE=InnoDB;
INSERT INTO wp_posts SELECT n.n, '2020-01-01' + INTERVAL n.n HOUR, (SELECT GROUP_CONCAT(MD5(n.n * 1000 + d.n * 100 + e.n), REPEAT('texte de remplissage ', 1) SEPARATOR ' ') FROM d, d e), CONCAT('Article ', n.n), 'publish' FROM n;
CREATE TABLE wp_postmeta (meta_id BIGINT UNSIGNED NOT NULL AUTO_INCREMENT PRIMARY KEY, post_id BIGINT UNSIGNED NOT NULL, meta_key VARCHAR(255), meta_value LONGTEXT, KEY post_id (post_id), KEY meta_key (meta_key(191))) ENGINE=InnoDB;
INSERT INTO wp_postmeta (post_id, meta_key, meta_value) SELECT n.n, CONCAT('cle_', d.n, '_', e.n), MD5(n.n * 100 + d.n * 10 + e.n) FROM n, d, d e WHERE e.n < 2;
CREATE TABLE commandes (id BIGINT UNSIGNED NOT NULL AUTO_INCREMENT PRIMARY KEY, t DOUBLE NOT NULL, v VARCHAR(100)) ENGINE=InnoDB;
ANALYZE TABLE wp_options, wp_posts, wp_postmeta;
