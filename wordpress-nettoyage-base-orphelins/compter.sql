SELECT 'transients périmés' AS quoi, COUNT(*) AS n FROM wp_options WHERE option_name REGEXP '^_(site_)?transient_timeout_' AND option_value < UNIX_TIMESTAMP()
UNION ALL SELECT 'contenus à la corbeille', COUNT(*) FROM wp_posts WHERE post_status = 'trash'
UNION ALL SELECT 'commentaires indésirables', COUNT(*) FROM wp_comments WHERE comment_approved IN ('spam', 'trash')
UNION ALL SELECT 'métas de contenus disparus', COUNT(*) FROM wp_postmeta m LEFT JOIN wp_posts p ON p.ID = m.post_id WHERE p.ID IS NULL
UNION ALL SELECT 'métas de commentaires disparus', COUNT(*) FROM wp_commentmeta m LEFT JOIN wp_comments c ON c.comment_ID = m.comment_id WHERE c.comment_ID IS NULL;
