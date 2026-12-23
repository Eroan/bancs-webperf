# Protocole : coût synchrone de `localStorage`

## Questions

1. Combien de temps le premier accès bloque-t-il le fil principal selon le volume déjà stocké, navigateur fraîchement lancé et navigateur déjà chaud ?
2. Que coûtent ensuite une lecture et une écriture, petites ou grosses ?
3. Lire un gros état JSON au démarrage : lecture et `JSON.parse()`.

## Montage

- Chromium (Chrome installé), Firefox et WebKit de Playwright, profil sur disque ; page vide servie en local avec COOP et COEP, pour l'horloge la plus fine.
- Volumes : 0, 100 Ko, 1 Mo, 4,5 Mo de caractères ASCII, en clés de 10 Ko, écrits par une page de préparation ; navigateur fermé, relancé, puis page de mesure.
- Relevés : durée du premier `localStorage.getItem()` (navigateur relancé), du même dans une seconde page du même processus, dans Chrome avec le processeur ralenti 9 fois (réglage de la machine pour un mobile milieu de gamme), d'une lecture et d'une écriture de
  20 octets (moyenne de 200), d'une écriture de 100 Ko, d'une lecture de 1 Mo en une clé et de son `JSON.parse()`. Cinq passages, médianes et étendues.

## Témoins

Nombre de clés relues égal au nombre écrit ; page `crossOriginIsolated`.

## Rejouer

`npm install && node banc.mjs && python3 synthese.py`
