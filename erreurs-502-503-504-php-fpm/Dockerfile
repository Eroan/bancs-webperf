FROM debian:trixie
ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update -qq && apt-get install -y -qq nginx apache2 apache2-utils php8.4-fpm php8.4-opcache php8.4-mysql libapache2-mod-php8.4 libfcgi-bin curl procps python3 bc >/dev/null && apt-get clean
