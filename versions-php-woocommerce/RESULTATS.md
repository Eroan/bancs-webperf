# Résultats : WooCommerce de PHP 8.1 à 8.6

Série du 2026-12-23, 130 produits, WooCommerce 11.4.1, WordPress 7.2, Storefront, sans autre extension, Apache et mod_php (images officielles), OPcache de 256 Mo, JIT coupé, MariaDB 11.4 en mémoire. 40 passages par page et par version, versions alternées à chaque requête. Premier octet, en ms.

Témoins : conformes (réponses 200, mêmes pages à 2 % près, produit présent dans le panier du client et absent sans son cookie).

| Version | Article | Boutique (16 produits) | Produit variable | Panier | Somme | Écart avec 8.1 |
|---|---|---|---|---|---|---|
| 8.1.34 | 29,4 | 36,0 | 36,7 | 46,1 | 148,3 | +0,0 % |
| 8.2.34 | 29,1 | 35,6 | 35,7 | 45,2 | 145,6 | -1,8 % |
| 8.3.35 | 28,2 | 36,5 | 35,8 | 45,5 | 146,0 | -1,5 % |
| 8.4.28 | 28,1 | 35,0 | 36,3 | 44,6 | 144,1 | -2,8 % |
| 8.5.13 | 27,9 | 35,0 | 36,9 | 44,8 | 144,6 | -2,4 % |
| 8.6.0 (compilée en ZTS) | 32,2 | 40,2 | 40,5 | 51,1 | 163,9 | +10,6 % |

9e décile :

| Version | Article | Boutique (16 produits) | Produit variable | Panier |
|---|---|---|---|---|
| 8.1.34 | 58,1 | 49,8 | 62,5 | 82,1 |
| 8.2.34 | 47,0 | 57,5 | 54,6 | 76,8 |
| 8.3.35 | 48,7 | 62,6 | 66,2 | 71,8 |
| 8.4.28 | 59,4 | 63,4 | 55,8 | 58,9 |
| 8.5.13 | 53,6 | 52,1 | 67,7 | 78,0 |
| 8.6.0 | 68,1 | 63,1 | 66,9 | 94,7 |
