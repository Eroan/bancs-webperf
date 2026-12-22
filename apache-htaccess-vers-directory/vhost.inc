<Directory "/var/www/exemple">
    AllowOverride None
    Require all granted
    # Bloc WordPress et règles personnelles repris du .htaccess
    RewriteEngine On
    RewriteBase /
    RewriteRule ^index\.php$ - [L]
    RewriteCond %{REQUEST_FILENAME} !-f
    RewriteCond %{REQUEST_FILENAME} !-d
    RewriteRule . /index.php [L]
</Directory>
