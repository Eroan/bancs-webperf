# Résultats

Série du 2027-01-01, chrome 159.0.8154.113, firefox 159.0, webkit 27.2. Passages par cellule : 3.

| Cas | Moteur | balise du tiers reçue | `sendBeacon` du site | secours | balise du site reçue |
|---|---|---|---|---|---|
| temoin | chrome | 0/3 (aucune envoyée) | true | - | 3/3 |
| petit | chrome | 3/3 | true | - | 3/3 |
| gros | chrome | 3/3 | false | - | 0/3 |
| gros-repli | chrome | 3/3 | false | TypeError | 0/3 |
| gros-ordinaire | chrome | 3/3 | false | parti | 3/3 |
| gros-fini | chrome | 3/3 | true | - | 3/3 |
| gros-iframe | chrome | 3/3 | true | - | 3/3 |
| seul-trop-gros | chrome | 0/3 (aucune envoyée) | false | - | 0/3 |
| seul-1-mio | chrome | 0/3 (aucune envoyée) | false | - | 0/3 |
| fetch-trop-gros | chrome | 0/3 (aucune envoyée) | - | TypeError | 0/3 |
| temoin | firefox | 0/3 (aucune envoyée) | true | - | 3/3 |
| petit | firefox | 3/3 | true | - | 3/3 |
| gros | firefox | 3/3 | true | - | 3/3 |
| gros-repli | firefox | 3/3 | true | - | 3/3 |
| gros-ordinaire | firefox | 3/3 | true | - | 3/3 |
| gros-fini | firefox | 3/3 | true | - | 3/3 |
| gros-iframe | firefox | 3/3 | true | - | 3/3 |
| seul-trop-gros | firefox | 0/3 (aucune envoyée) | true | - | 3/3 |
| seul-1-mio | firefox | 0/3 (aucune envoyée) | true | - | 3/3 |
| fetch-trop-gros | firefox | 0/3 (aucune envoyée) | - | TypeError | 0/3 |
| temoin | webkit | 0/3 (aucune envoyée) | true | - | 3/3 |
| petit | webkit | 3/3 | true | - | 3/3 |
| gros | webkit | 3/3 | false | - | 0/3 |
| gros-repli | webkit | 3/3 | false | TypeError | 0/3 |
| gros-ordinaire | webkit | 3/3 | false | parti | 3/3 |
| gros-fini | webkit | 3/3 | true | - | 3/3 |
| gros-iframe | webkit | 3/3 | true | - | 3/3 |
| seul-trop-gros | webkit | 0/3 (aucune envoyée) | false | - | 0/3 |
| seul-1-mio | webkit | 0/3 (aucune envoyée) | false | - | 0/3 |
| fetch-trop-gros | webkit | 0/3 (aucune envoyée) | - | TypeError | 0/3 |
