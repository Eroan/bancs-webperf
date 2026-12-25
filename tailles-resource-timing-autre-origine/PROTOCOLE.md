# Protocole : tailles de Resource Timing pour une ressource d'une autre origine

Question : quel en-tête ouvre `encodedBodySize`, `decodedBodySize` et `transferSize` d'une ressource d'une autre
origine : `Timing-Allow-Origin`, ou `Access-Control-Allow-Origin` avec une requête en mode `cors` ? MDN décrit la
seconde règle pour les deux premières propriétés ; un extrait de contrôle qui lit ces tailles en dépend.

## Montage

- `banc.mjs` : Playwright 1.65.0, Chrome stable installé (`channel: 'chrome'`), Firefox et WebKit de Playwright, sans
  fenêtre, un contexte neuf par passage. Page servie par `http://localhost:8801`, ressources par
  `http://127.0.0.1:8802` : un SVG de 3 109 octets, transmis en gzip.
- Huit cas : une image de la même origine (témoin), six images de l'autre origine (sans en-tête ; `Timing-Allow-Origin`
  seul ; CORS servi, avec et sans l'attribut `crossorigin` ; les deux en-têtes, avec et sans l'attribut), et un
  `fetch()` en mode `cors` sans `Timing-Allow-Origin`.
- Trois passages par moteur ; `synthese.py` signale toute valeur qui varie et sort en erreur si le témoin de la même
  origine ne donne pas une taille encodée inférieure à la taille décodée.

## Limites

- WebKit de Playwright n'est pas Safari publié ; HTTP/1.1 sans TLS.
- Aucune durée n'est mesurée.

## Rejouer

```bash
npm i && npx playwright install firefox webkit
bash run.sh
```
