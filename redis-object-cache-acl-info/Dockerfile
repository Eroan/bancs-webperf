FROM wordpress:7.1.5-php8.4-apache
RUN pecl install redis-6.3.0 && docker-php-ext-enable redis \
 && curl -sSfL -o /usr/local/bin/wp https://github.com/wp-cli/wp-cli/releases/download/v3.0.1/wp-cli-3.0.1.phar \
 && echo "9fa301a5a49818abc77f5a0c70656978487cefc53150c1abc3ac2562d733a161  /usr/local/bin/wp" | sha256sum -c - \
 && chmod +x /usr/local/bin/wp
