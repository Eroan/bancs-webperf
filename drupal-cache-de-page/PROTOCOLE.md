# Protocole : caches de Drupal

Questions, sur un site neuf en profil standard :

1. Quels en-têtes un visiteur anonyme reçoit-il d'usine, puis avec une durée navigateur et proxy ?
2. Un contenu modifié apparaît-il aussitôt dans les pages qui l'affichent ? Et une écriture directe en base ?
3. Que reçoit un visiteur connecté (Dynamic Page Cache, BigPipe) ?
4. Que change l'agrégation des CSS et des JavaScript ?
5. Les commandes citées dans la fiche du wiki s'exécutent-elles, avec Drush 13 comme avec Drush 15 ?
6. Un site en maintenance ferme-t-il aussi les pages déjà en cache ?

## Montage

- `prepare.sh` : image officielle `drupal`, à laquelle Composer ajoute Drush, et les clients MariaDB et SQLite.
- `banc.sh` : Drupal 11 et Drush 13 ; MariaDB 11.8, base en mémoire, réseau Docker isolé.
- `banc-dr.sh` : Drupal 12 et Drush 15, commandes passées par `vendor/bin/dr` ; base SQLite, créée par `dr install`.
- `complement.sh` : installation de Drush 15, contrôle du module JSON:API, étiquette `http_response`.
- `montage.php` : crée le type de contenu « article » et son image, absents du profil standard en 11.5 et 12.
- Identifiants tirés au sort, conteneurs supprimés à la fin.

## Instruments

- **En-têtes** : curl, deux lectures de suite ; `X-Drupal-Cache` et `X-Drupal-Dynamic-Cache`.
- **Fraîcheur** : nouveau titre compté dans la page servie. Témoin : écriture directe en base, que Drupal ignore.
- **BigPipe** : repères `data-big-pipe-…` comptés dans le HTML d'un utilisateur connecté.
- **Octets** : fichiers référencés par la page, bruts et en `gzip -6`.

## Limites

- Le script relève aussi des temps de réponse : non publiés, pris machine occupée.
- Site presque vide, aucun module tiers, Apache, thème livré par le profil standard.
- BigPipe n'est pas observé : aucune page du banc ne contient de bloc envoyé après coup.
- Aucune mise à jour de base en attente : `updatedb` et `deploy` s'exécutent sans rien appliquer.

## Rejouer

```bash
bash tout.sh && python3 synthese.py
```
