root /srv/www; index index.html;
location ~* \.(?:jpe?g|png|gif|webp|avif|svg|ico|css|js|map|woff2?|ttf|otf|pdf)$ { try_files $uri =404; access_log /var/log/nginx/banc.log combined if=$statique_journalise; }
location / { try_files $uri $uri/ /index.html; }
