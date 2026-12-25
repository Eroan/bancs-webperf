# Résultats : tailles de Resource Timing pour une ressource d'une autre origine

Fichier produit par `synthese.py`. Série du 2026-12-25, 72 relevés, trois passages par moteur ; cas dont la valeur varie d'un passage à l'autre : 0.

Ressource : 3109 octets décodés, 109 transmis en gzip. Chaque case : `encodedBodySize` / `decodedBodySize` / `transferSize`.

| Cas | chrome 159.0.8154.113 | firefox 159.0 | webkit 27.2 |
|---|---|---|---|
| même origine (témoin) | 109 / 3109 / 409 | 109 / 3109 / 409 | 109 / 3109 / 409 |
| autre origine, aucun en-tête | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 |
| `Timing-Allow-Origin` seul | 109 / 3109 / 409 | 0 / 0 / 300 | 0 / 0 / 0 |
| CORS servi, image sans `crossorigin` | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 |
| CORS servi, image avec `crossorigin` | 0 / 0 / 0 | 109 / 3109 / 0 | 0 / 0 / 0 |
| les deux en-têtes, image sans `crossorigin` | 109 / 3109 / 409 | 0 / 0 / 300 | 0 / 0 / 0 |
| les deux en-têtes, image avec `crossorigin` | 109 / 3109 / 409 | 109 / 3109 / 409 | 0 / 0 / 0 |
| CORS servi, `fetch()`, sans `Timing-Allow-Origin` | 0 / 0 / 0 | 109 / 3109 / 0 | 0 / 0 / 0 |
