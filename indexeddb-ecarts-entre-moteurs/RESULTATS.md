# Résultats : quatre écarts d'IndexedDB entre moteurs

Série `serie-5p-2026-12-25T08-00-46-825Z.json` du 2026-12-25, 5 passages par case, Playwright 1.65.0, macOS, sans fenêtre : chrome 159.0.8154.113, firefox 159.0, webkit 27.2.

Fichier produit par `synthese.py`. Tous les relevés sont conformes aux attendus du protocole, relevés identiques d'un passage à l'autre. En gras : ce qui s'écarte de la spécification.

## Profil sur disque (`launchPersistentContext`)

| Cas | Spécification | Chrome | Firefox | WebKit |
|---|---|---|---|---|
| clé en double, puis clé valide, puis `commit()` | abort [1] | abort [1] | **complete [1,2]** | abort [1] |
| même suite, sans `commit()` | abort [1] | abort [1] | abort [1] | abort [1] |
| clé valide, puis clé en double, puis `commit()` | abort [1] | abort [1] | abort [1] | abort [1] |
| `blob.slice(2, 5)` écrit par un worker, relu après sa fin | taille 3, contenu 234 | taille 3, contenu 234 | taille 3, contenu 234 | **taille 3, contenu 0123456789** |
| même morceau, copié par `arrayBuffer()` avant l'écriture | taille 3, contenu 234 | taille 3, contenu 234 | taille 3, contenu 234 | taille 3, contenu 234 |
| `cursor.update()` sans changement, curseur sur un index | 1,2,3 | 1,2,3 | 1,2,3 | 1,2,3 |
| enregistrement ajouté au dernier pas du curseur | 1,2,3,4,5 | **1,2,3,4** | 1,2,3,4,5 | 1,2,3,4,5 |

## Contexte ordinaire (`newContext()`)

| Cas | Spécification | Chrome | Firefox | WebKit |
|---|---|---|---|---|
| clé en double, puis clé valide, puis `commit()` | abort [1] | abort [1] | **complete [1,2]** | abort [1] |
| même suite, sans `commit()` | abort [1] | abort [1] | abort [1] | abort [1] |
| clé valide, puis clé en double, puis `commit()` | abort [1] | abort [1] | abort [1] | abort [1] |
| `blob.slice(2, 5)` écrit par un worker, relu après sa fin | taille 3, contenu 234 | taille 3, contenu 234 | taille 3, contenu 234 | **sans réponse** |
| même morceau, copié par `arrayBuffer()` avant l'écriture | taille 3, contenu 234 | taille 3, contenu 234 | taille 3, contenu 234 | **sans réponse** |
| `cursor.update()` sans changement, curseur sur un index | 1,2,3 | 1,2,3 | 1,2,3 | 1,2,3 |
| enregistrement ajouté au dernier pas du curseur | 1,2,3,4,5 | 1,2,3,4,5 | 1,2,3,4,5 | 1,2,3,4,5 |
