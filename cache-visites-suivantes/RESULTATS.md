# Résultats : ce que la politique de cache des fichiers change aux visites suivantes

chrome 159.0.8154.113 ; firefox 159.0 ; nginx version: nginx/1.30.9 ; webkit 27.2. Médianes de 7 parcours ; 19 fichiers (une feuille, cinq scripts, treize images) ; HTML toujours revalidé.

## Première page

| Politique des fichiers | Réponses 200 | Réponses 304 | Ko reçus | FCP lent (ms) | LCP lent (ms) | FCP rapide (ms) | LCP rapide (ms) |
|---|---|---|---|---|---|---|---|
| `max-age=31536000` | 19 | 0 | 261 | 852 | 1 452 | 360 | 500 |
| `max-age=31536000, immutable` | 19 | 0 | 261 | 760 | 1 432 | 364 | 508 |
| `max-age=0, must-revalidate`, ETag | 19 | 0 | 261 | 852 | 1 472 | 364 | 508 |
| `max-age=0`, ni ETag ni Last-Modified | 19 | 0 | 261 | 860 | 1 468 | 304 | 468 |
| `no-store` | 19 | 0 | 261 | 756 | 1 432 | 348 | 500 |
| aucun en-tête, fichier de 200 jours | 19 | 0 | 261 | 760 | 1 432 | 312 | 496 |

## Page suivante, dans la foulée (connexion ouverte)

| Politique des fichiers | Réponses 200 | Réponses 304 | Ko reçus | FCP lent (ms) | LCP lent (ms) | FCP rapide (ms) | LCP rapide (ms) |
|---|---|---|---|---|---|---|---|
| `max-age=31536000` | 0 | 0 | 0 | 204 | 204 | 104 | 104 |
| `max-age=31536000, immutable` | 0 | 0 | 0 | 200 | 200 | 100 | 100 |
| `max-age=0, must-revalidate`, ETag | 0 | 19 | 2 | 364 | 372 | 168 | 168 |
| `max-age=0`, ni ETag ni Last-Modified | 19 | 0 | 261 | 436 | 1 040 | 176 | 276 |
| `no-store` | 19 | 0 | 261 | 428 | 1 032 | 176 | 300 |
| aucun en-tête, fichier de 200 jours | 0 | 0 | 0 | 200 | 200 | 92 | 92 |

## Retour plus tard (connexion fermée)

| Politique des fichiers | Réponses 200 | Réponses 304 | Ko reçus | FCP lent (ms) | LCP lent (ms) | FCP rapide (ms) | LCP rapide (ms) |
|---|---|---|---|---|---|---|---|
| `max-age=31536000` | 0 | 0 | 0 | 512 | 512 | 224 | 224 |
| `max-age=31536000, immutable` | 0 | 0 | 0 | 508 | 508 | 224 | 224 |
| `max-age=0, must-revalidate`, ETag | 0 | 19 | 2 | 664 | 676 | 288 | 296 |
| `max-age=0`, ni ETag ni Last-Modified | 19 | 0 | 261 | 848 | 1 460 | 360 | 508 |
| `no-store` | 19 | 0 | 261 | 836 | 1 456 | 360 | 516 |
| aucun en-tête, fichier de 200 jours | 0 | 0 | 0 | 504 | 504 | 228 | 228 |

## Rechargement

| Politique des fichiers | Réponses 200 | Réponses 304 | Ko reçus | FCP lent (ms) | LCP lent (ms) | FCP rapide (ms) | LCP rapide (ms) |
|---|---|---|---|---|---|---|---|
| `max-age=31536000` | 0 | 0 | 0 | 192 | 192 | 92 | 92 |
| `max-age=31536000, immutable` | 0 | 0 | 0 | 192 | 192 | 92 | 92 |
| `max-age=0, must-revalidate`, ETag | 0 | 19 | 2 | 340 | 344 | 172 | 172 |
| `max-age=0`, ni ETag ni Last-Modified | 19 | 0 | 261 | 416 | 1 040 | 172 | 272 |
| `no-store` | 19 | 0 | 261 | 420 | 1 032 | 168 | 288 |
| aucun en-tête, fichier de 200 jours | 0 | 0 | 0 | 192 | 192 | 92 | 92 |

## Requêtes envoyées par moteur

Réponses 200 / réponses 304, sur 19 fichiers ; trois passages, une seule valeur quand ils concordent.

| Politique | Chrome, page suivante | Chrome, rechargement | Firefox, page suivante | Firefox, rechargement | WebKit, page suivante | WebKit, rechargement |
|---|---|---|---|---|---|---|
| `max-age=31536000` | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| `max-age=31536000, immutable` | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| `max-age=0, must-revalidate`, ETag | 0 / 19 | 0 / 19 | 0 / 19 | 0 / 19 | 0 / 19 | 0 / 19 |
| `max-age=0`, ni ETag ni Last-Modified | 19 / 0 | 19 / 0 | 19 / 0 | 19 / 0 | 19 / 0 | 19 / 0 |
| `no-store` | 19 / 0 | 19 / 0 | 19 / 0 | 19 / 0 | 19 / 0 | 19 / 0 |
| aucun en-tête, fichier de 200 jours | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
