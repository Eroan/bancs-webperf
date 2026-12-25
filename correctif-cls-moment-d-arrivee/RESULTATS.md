# Résultats : un correctif de décalage selon le moment où il arrive

Série `serie-5p-2026-12-25T07-45-43-895Z.json` du 2026-12-25, 5 passages par cas, Chrome 159.0.8154.113 par Playwright 1.65.0, sans fenêtre, 390 x 844.

Fichier produit par `synthese.py`. Tous les cas sont conformes à l'attendu. Chaque relevé est identique d'un passage à l'autre.

| Position du bloc | Cas | Correctif | CLS | Déplacement visible des liens | Moment du décalage | Hauteur finale du bloc | Conforme |
|---|---|---|---|---|---|---|---|
| sous la ligne de flottaison | `temoin` | aucun | 0,230 | 277 px | à l'image | 269 px | oui |
| sous la ligne de flottaison | `ecourte` | aucun, relevé arrêté au titre visible | 0,000 | 0 px | aucun | 0 px | oui |
| sous la ligne de flottaison | `tardif` | `aspect-ratio`, posé 1 s après la fin du défilement | 0,230 | 277 px | avant l'image | 269 px | oui |
| sous la ligne de flottaison | `apres-load` | `aspect-ratio`, posé juste après `load` | 0,000 | 0 px | aucun | 269 px | oui |
| sous la ligne de flottaison | `initialisation` | `aspect-ratio`, balise `<style>` posée par script d'initialisation | 0,000 | 0 px | aucun | 269 px | oui |
| sous la ligne de flottaison | `feuille-construite` | `aspect-ratio`, extrait publié (feuille construite, script d'initialisation) | 0,000 | 0 px | aucun | 269 px | oui |
| sous la ligne de flottaison | `feuille` | `aspect-ratio`, dans la feuille de la page | 0,000 | 0 px | aucun | 269 px | oui |
| sous la ligne de flottaison | `min-height` | `min-height: 180px`, dans la feuille de la page | 0,053 | 89 px | à l'image | 269 px | oui |
| visible d'emblée | `temoin` | aucun | 0,251 | 277 px | à l'image | 269 px | oui |
| visible d'emblée | `apres-load` | `aspect-ratio`, posé juste après `load` | 0,251 | 277 px | avant l'image | 269 px | oui |
| visible d'emblée | `initialisation` | `aspect-ratio`, balise `<style>` posée par script d'initialisation | 0,000 | 0 px | aucun | 269 px | oui |
| visible d'emblée | `feuille-construite` | `aspect-ratio`, extrait publié (feuille construite, script d'initialisation) | 0,000 | 0 px | aucun | 269 px | oui |
| visible d'emblée | `feuille` | `aspect-ratio`, dans la feuille de la page | 0,000 | 0 px | aucun | 269 px | oui |
