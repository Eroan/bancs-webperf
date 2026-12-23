-- 2 000 articles et 50 révisions chacun, contenu de 4 Ko environ ; écrit en SQL, comme un site qui a vécu.
SET SESSION max_recursive_iterations = 200000;
SET @t = REPEAT('Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor. ', 50);
INSERT INTO wp_posts (post_author, post_date, post_date_gmt, post_content, post_title, post_excerpt, post_status, comment_status, ping_status, post_name, to_ping, pinged, post_modified, post_modified_gmt, post_content_filtered, post_type)
  WITH RECURSIVE s(n) AS (SELECT 1 UNION ALL SELECT n + 1 FROM s WHERE n < 2000)
  SELECT 1, NOW() - INTERVAL n HOUR, NOW() - INTERVAL n HOUR, CONCAT('Article ', n, ' ', @t), CONCAT('Article ', n), '', 'publish', 'open', 'open', CONCAT('article-', n), '', '', NOW(), NOW(), '', 'post' FROM s;
INSERT INTO wp_posts (post_author, post_date, post_date_gmt, post_content, post_title, post_excerpt, post_status, comment_status, ping_status, post_name, to_ping, pinged, post_modified, post_modified_gmt, post_content_filtered, post_type, post_parent)
  WITH RECURSIVE s(n) AS (SELECT 1 UNION ALL SELECT n + 1 FROM s WHERE n < 50)
  SELECT 1, p.post_date + INTERVAL s.n MINUTE, p.post_date + INTERVAL s.n MINUTE, CONCAT(s.n, ' ', p.post_content), p.post_title, '', 'inherit', 'closed', 'closed', CONCAT(p.ID, '-revision-v1'), '', '', NOW(), NOW(), '', 'revision', p.ID FROM s JOIN wp_posts p ON p.post_type = 'post' AND p.post_name LIKE 'article-%';
INSERT INTO wp_postmeta (post_id, meta_key, meta_value) SELECT ID, '_banc_meta', post_title FROM wp_posts WHERE post_type = 'revision';
INSERT INTO wp_term_relationships (object_id, term_taxonomy_id, term_order) SELECT ID, 1, 0 FROM wp_posts WHERE post_type = 'post' AND post_name LIKE 'article-%';
UPDATE wp_term_taxonomy SET count = 2000 WHERE term_taxonomy_id = 1;
