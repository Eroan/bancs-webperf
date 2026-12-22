# Protocole : cache de page de Joomla

Questions :

1. Quels réglages de cache et quels en-têtes un Joomla neuf envoie-t-il à un visiteur anonyme ?
2. Que change le plugin « System - Page Cache » ? Un article modifié apparaît-il aussitôt, et sinon, qu'est-ce qui le
   fait apparaître ?
3. Que pèsent les ressources du thème par défaut, et portent-elles une durée de cache ?

## Montage

- `banc.sh` : images officielles `joomla:6.2.2-php8.4-apache` et `mariadb:11.8`, réseau Docker isolé, base en mémoire,
  identifiants tirés au sort, conteneurs supprimés à la fin. Site neuf, thème Cassiopeia, six articles créés par l'API.
- Réglages changés par `php cli/joomla.php config:set` ; plugins activés en base.

## Instruments

- **En-têtes** : curl, deuxième lecture de la page.
- **Fraîcheur** : titre d'un article modifié par l'API, puis comptage du nouveau titre dans la page servie. Témoins :
  l'ancien titre présent avant la modification, le nouveau présent en base après.
- **Octets** : corps lu par curl, puis `gzip -6`.
- **Image principale** : balise `<img>` relue dans le HTML servi, avant et après une surcharge de gabarit.

## Limites

- Le script relève aussi un temps de réponse. Il n'est pas publié : site presque vide, base en mémoire, écarts de
  quelques millisecondes qui ne disent rien d'un site réel.
- Une seule version de Joomla, un seul thème, aucune extension tierce.
- La modification passe par l'API, pas par l'écran d'administration ; le code appelé pour vider le cache est celui du
  modèle, commun aux deux.

## Rejouer

```bash
bash banc.sh
python3 synthese.py
```
