FROM php:8.4.28-fpm
RUN apt-get update -qq && apt-get install -y -qq nginx libzstd-dev liblz4-dev procps iproute2 >/dev/null \
 && docker-php-ext-install -j8 mysqli pdo_mysql >/dev/null \
 && pecl install igbinary >/dev/null && docker-php-ext-enable igbinary \
 && pecl install -D 'enable-redis-igbinary="yes" enable-redis-lzf="yes" enable-redis-zstd="yes" with-libzstd="yes" enable-redis-lz4="yes" with-liblz4="yes"' redis >/dev/null && docker-php-ext-enable redis
RUN apt-get install -y -qq ethtool >/dev/null
