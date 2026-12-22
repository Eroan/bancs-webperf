cd /usr/local/apache2; mkdir -p /var/www/exemple/sous
echo ACCUEIL > /var/www/exemple/index.php; echo STATIQUE > /var/www/exemple/a.css; echo 'Directive_inconnue on' > /var/www/exemple/.htaccess
sed -i 's/#\(LoadModule rewrite_module\)/\1/; s#^DocumentRoot .*#DocumentRoot "/var/www/exemple"#' conf/httpd.conf; cat /tmp/vhost.inc >> conf/httpd.conf
httpd -v | head -1; httpd -t
httpd; sleep 1
for u in /a.css /un-article/ /index.php; do printf '%s : ' $u; perl -MIO::Socket::INET -e '$s=IO::Socket::INET->new("127.0.0.1:80");print $s "GET $ARGV[0] HTTP/1.0\r\nHost: x\r\n\r\n";@l=<$s>;$l[0]=~s/\r\n//;print "$l[0] | $l[-1]"' $u; done
sed -i 's/AllowOverride None\r\?$/AllowOverride None/; /exemple">/,/Require/ s/AllowOverride None/AllowOverride All/' conf/httpd.conf; httpd -k graceful; sleep 1
echo "temoin AllowOverride All, .htaccess invalide :"; perl -MIO::Socket::INET -e '$s=IO::Socket::INET->new("127.0.0.1:80");print $s "GET /a.css HTTP/1.0\r\nHost: x\r\n\r\n";@l=<$s>;print $l[0]'; 
