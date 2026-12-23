# Résultats

Témoins : 750 mesures, 0 en erreur ou incomplètes ; 25 par page et par réglage. defaut PHP 8.6.0 128 8 10000 ; chaines PHP 8.6.0 128 32 10000 ; parc PHP 8.6.0 512 32 20000 ; large PHP 8.6.0 512 64 50000 ; memoire PHP 8.6.0 48 8 10000 ; cles PHP 8.6.0 512 32 900. 130 produits, WooCommerce 11.4.1, WordPress 7.2.

## Durée médiane de la page (ms) et écart avec le réglage du parc

| Réglage | article | boutique | produit | panier | admin |
|---|---|---|---|---|---|
| defaut | 26.4 (-2 %) | 35.4 (+3 %) | 33.0 (-1 %) | 42.2 (-1 %) | 63.8 (+2 %) |
| chaines | 27.1 (+0 %) | 34.3 (-1 %) | 34.4 (+3 %) | 42.0 (-1 %) | 63.2 (+1 %) |
| parc | 27.0 (+0 %) | 34.5 (+0 %) | 33.5 (+0 %) | 42.5 (+0 %) | 62.4 (+0 %) |
| large | 26.8 (-1 %) | 34.1 (-1 %) | 33.3 (-1 %) | 41.5 (-2 %) | 62.1 (-0 %) |
| memoire | 62.4 (+131 %) | 73.0 (+112 %) | 71.9 (+115 %) | 88.2 (+108 %) | 135.4 (+117 %) |
| cles | 70.0 (+159 %) | 80.8 (+134 %) | 80.5 (+140 %) | 97.1 (+129 %) | 143.4 (+130 %) |

## Pic de mémoire de la requête (Mo, médiane)

| Réglage | article | boutique | produit | panier | admin |
|---|---|---|---|---|---|
| defaut | 10.1 | 10.6 | 10.6 | 12.4 | 12.4 |
| chaines | 10.1 | 10.6 | 10.6 | 12.4 | 12.4 |
| parc | 10.1 | 10.6 | 10.6 | 12.4 | 12.4 |
| large | 10.1 | 10.6 | 10.6 | 12.4 | 12.4 |
| memoire | 23.2 | 23.7 | 23.9 | 28.3 | 36.0 |
| cles | 25.6 | 26.2 | 26.4 | 30.7 | 38.5 |

Fichiers PHP inclus par page : article 1357, boutique 1377, produit 1401, panier 1463, admin 1576.

## État d'OPcache en fin de série

| Réglage | Mémoire occupée (Mo) | libre (Mo) | gaspillée (Mo) | Chaînes : taille (Mo) | occupées (Mo) | libres (Mo) | Scripts | Clés / maximum | cache plein | Taux de réussite | redémarrages (mémoire, clés) | échecs pendant la série |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| defaut | 70.3 | 57.7 | 0.0 | 8.0 | 8.0 | 0.00 | 1776 | 1817 / 16229 | non | 99.3 % | 0, 0 | 0 |
| chaines | 90.4 | 37.6 | 0.0 | 32.0 | 15.8 | 16.20 | 1725 | 1767 / 16229 | non | 99.3 % | 0, 0 | 0 |
| parc | 91.2 | 420.8 | 0.0 | 32.0 | 15.8 | 16.20 | 1725 | 1767 / 32531 | non | 99.3 % | 0, 0 | 0 |
| large | 124.7 | 387.3 | 0.0 | 64.0 | 23.8 | 40.20 | 1725 | 1767 / 65407 | non | 99.3 % | 0, 0 | 0 |
| memoire | 48.0 | 0.0 | 0.0 | 8.0 | 7.3 | 0.67 | 1052 | 1058 / 16229 | oui | 72.0 % | 0, 0 | 50425 |
| cles | 69.6 | 442.4 | 0.0 | 32.0 | 13.1 | 18.93 | 983 | 983 / 983 | oui | 67.2 % | 0, 0 | 59061 |

## Sonde sans `opcache_get_status()`

```
== defaut
PHP 8.6.0, 128 Mo, 8 Mo de chaînes, 10000 fichiers
fichiers chargés : 1338 ; absents du cache : 0 ; pic de mémoire : 8.2 Mo
== memoire
PHP 8.6.0, 48 Mo, 8 Mo de chaînes, 10000 fichiers
fichiers chargés : 1338 ; absents du cache : 288 ; pic de mémoire : 20.9 Mo
== cles
PHP 8.6.0, 512 Mo, 32 Mo de chaînes, 900 fichiers
fichiers chargés : 1338 ; absents du cache : 357 ; pic de mémoire : 23.3 Mo
```
