DELETE p FROM wp_posts p
JOIN (SELECT ID FROM (
        SELECT ID, ROW_NUMBER() OVER (PARTITION BY post_parent ORDER BY post_date DESC, ID DESC) rn
        FROM wp_posts WHERE post_type = 'revision') t
      WHERE rn > 5) d ON d.ID = p.ID;
