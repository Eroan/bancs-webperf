# Protocole : un refus en expression régulière face à `location ^~`

Question : dans un site WordPress sous nginx, un `location ~* … { deny all; }` protège-t-il encore les dossiers sensibles
de `uploads/` quand un `location ^~ /wp-content/uploads/` est ajouté (404 rapide sur les médias absents) ? L'ordre des
blocs compte-t-il, et quelle écriture protège ?

Protocole rédigé le 2026-12-22 après la mesure, à partir du scénario ; la ligne d'attendu, elle, est imprimée par
`scenario.sh` avant les résultats.

## Variantes (`nginx.conf`, un port par variante, noms dans `cas.txt`)

- A : le refus en expression régulière seul.
- B : le refus, puis les blocs de 404 rapide, dont `^~ /wp-content/uploads/`.
- C : les blocs de 404 rapide, puis le refus.
- D : un `location ^~` par dossier refusé, avant les blocs de 404 rapide.
- E : les mêmes `^~`, après.
- F : le refus en expression régulière imbriqué dans `location ^~ /wp-content/uploads/`.

## Mesure

Statut HTTP de huit adresses par variante : une photo (témoin, 200 attendu partout), un journal WooCommerce, une
sauvegarde, deux exports, deux écritures détournées du même chemin (`//`, `%77`) et un `.php` déposé dans les médias.
Attendu : 403 partout sauf pour la photo ; le `.php` est relevé sans attendu.

## Limites

- Une version de nginx (1.30.6), aucun PHP derrière : un `.php` servi en 200 l'est en texte source.
- Seules les règles de sélection des `location` sont testées, pas un site complet.

## Rejouer

```bash
bash run.sh nginx:1.30.6
```
