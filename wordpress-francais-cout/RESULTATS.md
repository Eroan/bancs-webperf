# Résultats : le coût du français dans WordPress

Fichier produit par `synthese.py`. WordPress 7.2 ; contact-form-7 6.2.6 ; redirection 5.10.1 ; woocommerce 11.4.1 ; wordpress-seo 29.1 ; PHP 8.4.29.

## Témoins

- 1400 mesures, 40 par case ; réponses autres que 200 : 0 ; sans mesure interne : 0 ; panier sans produit : 0.
- Langue de la page et fichiers `.l10n.php` inclus : anglais en-US, 0 à 0 ; francais fr-FR, 5 à 7 ; francais-mo fr-FR, 0 à 0 ; anglais-8 en-US, 0 à 0 ; francais-8 fr-FR, 5 à 7.
- Fichiers de traduction installés : `.mo` 10, 2,8 Mo ; `.l10n.php` 10, 2,4 Mo ; `.json` 368, 1,7 Mo.

## Durée de la page (ms, médiane), et écart avec l’anglais

| Page | anglais | français, `.l10n.php` | français, `.mo` | anglais, tampon de 8 Mo | français, tampon de 8 Mo |
|---|---|---|---|---|---|
| article | 27,9 | 28,5 (+0,6, +2 %) | 34,2 (+6,3, +23 %) | 27,6 (-0,3, -1 %) | 28,7 (+0,8, +3 %) |
| boutique | 33,3 | 34,3 (+1,1, +3 %) | 40,0 (+6,7, +20 %) | 33,4 (+0,2, +1 %) | 34,7 (+1,4, +4 %) |
| fiche produit | 33,0 | 34,1 (+1,1, +3 %) | 39,5 (+6,4, +19 %) | 33,2 (+0,2, +0 %) | 34,6 (+1,6, +5 %) |
| panier | 40,8 | 42,5 (+1,8, +4 %) | 48,1 (+7,3, +18 %) | 40,6 (-0,2, -0 %) | 42,2 (+1,4, +4 %) |
| administration : tableau de bord | 48,8 | 51,3 (+2,5, +5 %) | 58,2 (+9,3, +19 %) | 49,0 (+0,2, +0 %) | 51,7 (+2,8, +6 %) |
| administration : liste des produits | 68,0 | 70,8 (+2,7, +4 %) | 78,0 (+9,9, +15 %) | 67,9 (-0,1, -0 %) | 71,4 (+3,4, +5 %) |
| administration : modifier un article | 117,8 | 125,9 (+8,1, +7 %) | 133,5 (+15,7, +13 %) | 116,7 (-1,1, -1 %) | 125,6 (+7,8, +7 %) |

## Pic de mémoire de la requête (Mo, médiane), et écart avec l’anglais

| Page | anglais | français, `.l10n.php` | français, `.mo` | anglais, tampon de 8 Mo | français, tampon de 8 Mo |
|---|---|---|---|---|---|
| article | 11,9 | 12,9 (+1,0, +9 %) | 16,0 (+4,1, +35 %) | 11,9 (+0,0, +0 %) | 13,0 (+1,1, +9 %) |
| boutique | 12,3 | 13,4 (+1,0, +8 %) | 16,5 (+4,1, +33 %) | 12,4 (+0,1, +0 %) | 13,4 (+1,1, +9 %) |
| fiche produit | 12,3 | 13,3 (+1,0, +8 %) | 16,4 (+4,1, +34 %) | 12,4 (+0,1, +1 %) | 13,4 (+1,1, +9 %) |
| panier | 14,3 | 15,5 (+1,2, +8 %) | 18,6 (+4,3, +30 %) | 14,3 (+0,1, +0 %) | 15,5 (+1,3, +9 %) |
| administration : tableau de bord | 13,9 | 15,2 (+1,3, +9 %) | 19,1 (+5,2, +38 %) | 14,0 (+0,1, +1 %) | 15,3 (+1,4, +10 %) |
| administration : liste des produits | 14,7 | 16,4 (+1,7, +12 %) | 20,3 (+5,6, +38 %) | 14,8 (+0,1, +0 %) | 16,5 (+1,8, +12 %) |
| administration : modifier un article | 25,1 | 26,2 (+1,2, +5 %) | 30,1 (+5,1, +20 %) | 25,1 (+0,1, +0 %) | 26,3 (+1,2, +5 %) |

## HTML de la page en gzip (Ko) et fichiers `.l10n.php` inclus

| Page | anglais | français | dont traductions des scripts, compressées à part | fichiers `.l10n.php` en français | fichiers PHP inclus, anglais | français |
|---|---|---|---|---|---|---|
| article | 15,1 | 15,6 | 0,4 | 5 | 2150 | 2155 |
| boutique | 15,4 | 15,9 | 0,4 | 5 | 2168 | 2173 |
| fiche produit | 18,2 | 18,9 | 0,4 | 5 | 2193 | 2198 |
| panier | 66,2 | 76,9 | 9,0 | 5 | 2255 | 2260 |
| administration : tableau de bord | 61,1 | 94,1 | 30,7 | 7 | 2475 | 2482 |
| administration : liste des produits | 81,2 | 171,0 | 85,0 | 7 | 2495 | 2501 |
| administration : modifier un article | 164,7 | 340,6 | 159,7 | 7 | 3081 | 3088 |

## État d’OPcache en fin de série

| Cas | Mémoire occupée (Mo) | dont fichiers `.l10n.php` | Fichiers `.l10n.php` en cache | Tampon des chaînes (Mo) | occupé | libre | Scripts |
|---|---|---|---|---|---|---|---|
| anglais | 115,2 | 0,0 | 0 | 32,0 | 18,4 | 13,6 | 3425 |
| français, `.l10n.php` | 115,4 | 0,9 | 7 | 32,0 | 20,7 | 11,3 | 3282 |
| français, `.mo` | 114,3 | 0,0 | 0 | 32,0 | 18,3 | 13,7 | 3267 |
| anglais, tampon de 8 Mo | 97,7 | 0,0 | 0 | 8,0 | 8,0 | 0,0 | 3267 |
| français, tampon de 8 Mo | 101,6 | 3,9 | 7 | 8,0 | 8,0 | 0,0 | 3273 |
