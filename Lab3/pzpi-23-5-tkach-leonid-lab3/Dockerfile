FROM alpine:3.20

LABEL maintainer="Tkach Leonid <leonid.tkach@nure.ua>"

RUN apk add --no-cache apache2 \
    && mkdir -p /run/apache2 /var/www/localhost/htdocs

COPY public_html/ /var/www/localhost/htdocs/
RUN echo "ErrorDocument 404 /404.html" >> /etc/apache2/httpd.conf

ENV SERVER_NAME=localhost

EXPOSE 80

CMD ["httpd", "-D", "FOREGROUND"]
