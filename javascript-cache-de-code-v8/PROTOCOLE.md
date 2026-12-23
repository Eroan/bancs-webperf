# Protocole : cache de code de V8 et indices de compilation

## Questions

1. Combien de temps de compilation et d'exécution un script épargne-t-il à la deuxième puis à la troisième visite, et qu'est-ce qui annule ce gain (URL qui change,
   script en ligne, script trop petit) ?
2. Un Service Worker qui met le script en cache à l'installation donne-t-il le code compilé dès la visite suivante ?
3. Que donne `//# allFunctionsCalledOnLoad` à la première visite, sur du code utilisé au chargement et sur du code qui ne l'est pas ?

## Montage

- Chrome installé, profil sur disque neuf à chaque série (un contexte privé, celui d'usine de Playwright, ne garde aucun code compilé : essai du 2026-12-23), processeur ralenti 4 fois (`Emulation.setCPUThrottlingRate`). Script : jQuery 3.7.1, Swiper 11.2.10, Chart.js 4.5.0 et
  GSAP 3.13.0, versions minifiées mises bout à bout, chargées en `defer`, servies avec `Cache-Control: public, max-age=31536000, immutable`.
- Quatre visites de suite dans le même navigateur, chacune dans un onglet neuf, l'onglet précédent fermé après deux secondes. Trace (`v8.compile`, `v8.produceCache`,
  `EvaluateScript`) : compilation, taille de code consommé ou produit, durée totale d'évaluation.
- Cas : fichier stable ; `?v=` différent à chaque visite ; même code en ligne dans le HTML ; fichier de moins de 1 Kio ; Service Worker (`cache.addAll` à l'installation), Service Worker qui met en cache à la première demande.
- Page et script en UTF-8 : un autre encodage fait jeter le code « complet » préparé à l'installation du Service Worker (v8.dev).
- Indices : fichier de 1 500 fonctions de taille ordinaire, toutes appelées au chargement, ou aucune ; avec et sans le commentaire magique, première visite.

## Attendus écrits avant la série (v8.dev)

Première visite : compilation ; deuxième : compilation, puis code mis en cache ; troisième : code lu en cache. Rien pour l'URL changeante, le script en ligne hors
rechargement, le petit fichier. Service Worker : code en cache dès la première visite servie par lui.

## Rejouer

`npm install && bash recuperer.sh && node banc.mjs && python3 synthese.py`
