# Résultats : ce que coûte la revérification des fichiers par OPcache

Fichier produit par `synthese.py`. WordPress 7.2 ; WooCommerce 11.4.0 ; PHP 8.4.28.

## Témoins

- 720 pages complètes en 200 sur 720.
- `revalidate_freq=0` : `validate_timestamps=1`, `revalidate_freq=0`, 1480 fichiers en cache, 1480 compilations.
- `revalidate_freq=2` (défaut) : `validate_timestamps=1`, `revalidate_freq=2`, 1472 fichiers en cache, 1472 compilations.
- `validate_timestamps=0` : `validate_timestamps=0`, `revalidate_freq=2`, 1472 fichiers en cache, 1472 compilations.

## Durée des pages (ms)

| Réglage | Accueil, médiane | 1er à 9e décile | Boutique, médiane | 1er à 9e décile |
|---|---|---|---|---|
| `revalidate_freq=0` | 36,3 | 35,2 à 41,2 | 57,6 | 55,1 à 63,3 |
| `revalidate_freq=2` (défaut) | 35,1 | 33,8 à 39,5 | 55,5 | 53,8 à 60,4 |
| `validate_timestamps=0` | 34,9 | 33,5 à 39,9 | 55,5 | 53,6 à 61,0 |

## Appels système de lecture d'état de fichiers pendant une page

| Réglage | Page | Pause avant la page | Lectures d’état | Lignes citant un `.php`, accès et ouvertures compris |
|---|---|---|---|---|
| `revalidate_freq=0` | accueil | 0 s | 1513 | 1656 |
| `revalidate_freq=0` | accueil | 3 s | 1513 | 1656 |
| `revalidate_freq=0` | boutique | 0 s | 1569 | 1689 |
| `revalidate_freq=0` | boutique | 3 s | 1569 | 1689 |
| `revalidate_freq=2` (défaut) | accueil | 0 s | 64 | 207 |
| `revalidate_freq=2` (défaut) | accueil | 3 s | 1510 | 1653 |
| `revalidate_freq=2` (défaut) | boutique | 0 s | 97 | 217 |
| `revalidate_freq=2` (défaut) | boutique | 3 s | 1566 | 1686 |
| `validate_timestamps=0` | accueil | 0 s | 64 | 207 |
| `validate_timestamps=0` | accueil | 3 s | 64 | 207 |
| `validate_timestamps=0` | boutique | 0 s | 97 | 217 |
| `validate_timestamps=0` | boutique | 3 s | 97 | 217 |
