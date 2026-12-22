# Résultats : TTFB d'une boutique PrestaShop selon ses réglages

Série `serie-2026-12-22T13-17.jsonl` : PrestaShop 8.2.6, PHP 8.1.34, MariaDB 11.4.14, 30 mesures par page et par variante, processeur inactif à 86 % au départ. Millisecondes : médiane (90e centile). Protocole : `PROTOCOLE.md`.

## Premier octet (TTFB)

| Variante | accueil | catégorie | produit |
|---|---|---|---|
| témoin (début) | 19 (21) | 33 (35) | 34 (35) |
| cache Smarty coupé | 50 (54) | 31 (34) | 33 (36) |
| compilation forcée | 31 (34) | 58 (61) | 62 (65) |
| mode débogage | 19 (20) | 34 (36) | 34 (36) |
| profilage | 25 (27) | 51 (54) | 47 (48) |
| OPcache coupé | 59 (64) | 83 (90) | 84 (89) |
| témoin (fin) | 21 (23) | 35 (37) | 35 (37) |

## Page HTML entière

| Variante | accueil | catégorie | produit |
|---|---|---|---|
| témoin (début) | 19 (21) | 33 (35) | 34 (35) |
| cache Smarty coupé | 50 (54) | 31 (34) | 33 (37) |
| compilation forcée | 31 (34) | 58 (61) | 62 (65) |
| mode débogage | 19 (20) | 34 (36) | 34 (37) |
| profilage | 26 (28) | 52 (55) | 48 (50) |
| OPcache coupé | 59 (64) | 83 (90) | 84 (90) |
| témoin (fin) | 21 (23) | 35 (38) | 35 (37) |

## Page entière, rapport au témoin du début (médianes)

| Variante | accueil | catégorie | produit |
|---|---|---|---|
| cache Smarty coupé | ×2.6 | ×0.9 | ×1.0 |
| compilation forcée | ×1.6 | ×1.7 | ×1.8 |
| mode débogage | ×1.0 | ×1.0 | ×1.0 |
| profilage | ×1.3 | ×1.6 | ×1.4 |
| OPcache coupé | ×3.1 | ×2.5 | ×2.5 |
| témoin (fin) | ×1.1 | ×1.1 | ×1.0 |

Taille du HTML, accueil (Ko) : témoin (début) 99, cache Smarty coupé 99, compilation forcée 99, mode débogage 113, profilage 661, OPcache coupé 99, témoin (fin) 99.

Témoins positifs réussis : 14 sur 14 (avant et après chaque variante). Réponses autres que 200 : 0 sur 630.

Constaté pendant l'essai à blanc, série `2026-12-22T13-07` non gardée : avec `opcache.enable=0`, un script qui appelle `opcache_get_status()` faisait planter le processus Apache (« Segmentation fault »), sans réponse ; la boutique, elle, répondait. D'où le `ini_get()` préalable du témoin.
