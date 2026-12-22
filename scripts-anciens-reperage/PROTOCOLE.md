# Protocole : repérage des scripts anciens

Questions : l'extrait de console `reperer.js` trouve-t-il les services arrêtés et les rustines d'anciens navigateurs, sans
prendre un fichier au nom voisin ? Que fait encore un `analytics.js` oublié, le service étant fermé ?

## Montage

Page fictive servie par les routes de Playwright, qui déclare les scripts ; les fichiers sont vides. `reperer.js` est évalué
tel que publié, seule sa valeur de retour change (la liste au lieu du compte). Chrome stable, Firefox, WebKit, sans fenêtre.
Pour `analytics.js`, le fichier réel est demandé à Google, avec un identifiant fictif ; ses autres requêtes sont coupées.

## Instruments et témoins

Adresses à trouver, adresses voisines à laisser, variables globales, `ga` déclarée sans le script : attendus portés par
`synthese.py`, qui refuse la série si l'un manque.

## Limites

- Un script fondu dans un bundle et sans variable globale échappe au repérage.
- La réponse de Google à la requête de mesure n'est pas observée.

## Rejouer

```bash
npm ci && npx playwright install firefox webkit && bash run.sh
```
