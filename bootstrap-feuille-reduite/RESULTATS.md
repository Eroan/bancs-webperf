# Résultats : réduire la feuille de Bootstrap

Série du 2026-12-22 : bootstrap 5.3.9, sass 1.69.7, lightningcss 1.32.0, purgecss 9.1.0. Page d'essai : `page.html` et `page.js`.

Témoins : conformes.

| Feuille | Octets minifiés | gzip -9 | Part du gzip d'origine | btn-primary (écrite dans le HTML) | show (posée par script, écrite entière) | alert-success (composée : `alert-${type}`) | carousel (absente de la page) |
|---|---|---|---|---|---|---|---|
| bootstrap.min.css entier | 232360 | 30895 | 100 % | gardée | gardée | gardée | gardée |
| Sass partiel (composants de la page) | 162627 | 22800 | 74 % | gardée | gardée | gardée | absente |
| PurgeCSS sur la feuille entière | 31598 | 6363 | 21 % | gardée | gardée | absente | absente |
| PurgeCSS sur le Sass partiel | 30048 | 6108 | 20 % | gardée | gardée | absente | absente |
| PurgeCSS sur la feuille entière, liste de sûreté /^alert-/ | 33208 | 6576 | 21 % | gardée | gardée | gardée | absente |
