# Protocole : où arrivent le titre et la canonique d'une page Next.js dont `generateMetadata` est lente

Promesse jugée : « une `generateMetadata` lente envoie `<title>` et `rel=canonical` dans le `<body>` pour Googlebot, et
`htmlLimitedBots` les ramène dans le `<head>` ». Google n'accepte la canonique que dans le `<head>` (documentation
« Consolidate duplicate URLs »). Le banc dit où les balises arrivent, pas ce que Google en fait.

## Montage

- `app-next/` : Next.js 16.5.3, React 19.3.0, trois pages : `lente` (`generateMetadata` de 2 s à la requête), `cache`
  (même attente sous `'use cache'`), `statique` (objet `metadata`). Chacune déclare titre, description, canonique et
  `robots: noindex`, pour suivre les quatre balises.
- Six constructions : Cache Components actif ou non (`CC=1|0`) × trois réglages de `htmlLimitedBots` (`defaut` : absent ;
  `remplace` : `/Googlebot/` seul ; `complete` : liste par défaut de Next.js 16.5.3 plus `Googlebot`).
- Cinq agents : Chrome, Googlebot pour smartphone, Google-InspectionTool, Bingbot, Twitterbot.

## Instruments

- HTML servi, lu en flux par `fetch`, sans exécution : position de chaque balise par rapport à `</head>`, nombre
  d'occurrences, arrivée du premier octet.
- DOM après exécution : Chrome installé, sans fenêtre, agent Googlebot : parent de `<title>` et de la canonique.
- Trois passages par cellule ; un verdict qui varie arrête la synthèse.

## Attendus, écrits avant la première série

1. `lente`, réglage `defaut` : Chrome et Googlebot `body`, les trois autres `head`.
2. `lente`, `remplace` : Googlebot `head` ; Google-InspectionTool, Bingbot et Twitterbot passent en `body`.
3. `lente`, `complete` : tous les robots en `head`, Chrome en `body`.
4. `statique` : `head` partout (témoin positif de l'instrument).
5. `cache`, Cache Components actif : `head` partout.
6. Robot traité en HTML limité : premier octet à 2 s au moins sur `lente`.

`cache` ne se construit que sous Cache Components. Aucune durée n'est publiée en dehors du seuil de l'attendu 6.

## Lecture des écarts

Le premier passage de la synthèse s'arrêtait sur trois cellules variables, toutes de la page `cache` : le premier robot en
HTML limité reçoit la page rendue à la requête, cache du serveur encore vide, et attend les deux secondes ; les deux
passages suivants lisent le cache. La place des balises, elle, ne varie pas. La colonne du premier octet donne donc un
compte de passages, et cette variation est déclarée dans `synthese.py` pour cette seule page.
