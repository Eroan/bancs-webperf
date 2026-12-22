# Résultats

WordPress 7.2, PHP 8.4, Apache et nginx servant le même dossier, réseau sortant coupé (aucun service distant joint). Photo de référence importée avant l'extension ; le témoin sans extension est retranché des restes.

| Extension | Photo d'avant, Apache | La même, nginx | Fichiers créés à l'import d'une photo | Restes en base après suppression | Restes en fichiers |
|---|---|---|---|---|---|
| imagify 2.3.6 | image/jpeg, 110132 octets | image/jpeg, 110132 octets | 6 .jpg | 5 options, 4 tables | uploads/imagify-backup-…/.htaccess, uploads/imagify-backup-…/index.php, uploads/imagify-backup-…/web.config |
| shortpixel-image-optimiser 6.6.3 | image/jpeg, 110132 octets | image/jpeg, 110132 octets | 6 .jpg | 2 options, 4 tables | aucun ; marqueurs dans .htaccess |
| ewww-image-optimizer 8.9.4 | image/jpeg, 110132 octets | image/jpeg, 110132 octets | 6 .jpg | 73 options, 3 tables | aucun ; marqueurs dans .htaccess |
| wp-smushit 4.4.1 | image/jpeg, 110132 octets | image/jpeg, 110132 octets | 1 .bak.jpg, 6 .jpg | 12 options, 1 tables | 1 dérivés .bak.jpg, uploads/smush/index.php |
| optimole-wp 4.2.21 | image/jpeg, 110132 octets | image/jpeg, 110132 octets | 6 .jpg | 9 options, 0 tables | uploads/optimole-logs/.htaccess, uploads/optimole-logs/index.html |
| webp-converter-for-media 6.7.5 | image/webp, 73106 octets | image/jpeg, 110132 octets | 6 .jpg, 6 .jpg.webp | 0 options, 0 tables | .htaccess, uploads/.htaccess |
| tiny-compress-images 3.9.1 | image/jpeg, 110132 octets | image/jpeg, 110132 octets | 6 .jpg | 3 options, 0 tables | aucun |
| image-optimization 1.7.9 | image/jpeg, 110132 octets | image/jpeg, 110132 octets | 6 .jpg | 18 options, 4 tables | aucun |
| webp-uploads 2.7.1 | image/jpeg, 110132 octets | image/jpeg, 110132 octets | 6 .avif, 1 .jpg | 0 options, 0 tables | 6 dérivés .avif |
