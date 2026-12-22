# Protocole : base de données et disque plein, mémoire insuffisante, fichier abîmé

Question : que disent le client et le journal de MariaDB et de MySQL quand le disque se remplit, quand le noyau tue le
serveur faute de mémoire, et quand le fichier d'une table est abîmé ?

Écrit avant la mesure (2026-12-22).

## Montage

- `mariadb:11.4` et `mysql:8.4`, dossier de données sur un `tmpfs` de taille bornée, journal binaire actif ; des
  insertions doublent une table de lignes de 1 Mo jusqu'au refus.
- Mémoire : `mariadb:11.4` limitée à 450 Mo pour un buffer pool de 1 Go (200 Mo au premier passage : arrêt avant même de servir).
- Table abîmée : trois pages de `u.ibd` remplacées par des octets aléatoires, serveur arrêté, puis redémarré.
- Mot de passe tiré au hasard à chaque passage, jamais imprimé.

## Attendu, écrit avant le passage

- Disque plein : écritures en erreur ou bloquées, lectures toujours servies ; place rendue par la purge du journal binaire.
- Mémoire : conteneur arrêté en `OOMKilled`, code 137, aucune ligne d'erreur dans le journal de la base ; reprise par
  « crash recovery » au redémarrage.
- Table abîmée : erreur sur cette table, les autres restent lisibles.

## Corrections entre les passages

- Passage 1 : codes de sortie faussés, MySQL jamais plein, base de l'essai « table abîmée » absente. Non publié.
- Passage 2 : 30 Mo libérés à côté de la base, trop peu pour débloquer une insertion de 40 Mo ; MariaDB s'est arrêtée
  d'elle-même sans que le script en garde la raison. Gardé dans `brut/sortie-disque-passage-2.txt`.
- Passage 3 (partie disque seule) : 150 Mo à libérer, état et journal du serveur imprimés s'il s'arrête.

## Limites

- Un `tmpfs` se remplit comme un disque mais n'a ni inodes ni quotas comparables à un ext4.
- Le tueur est celui du groupe de contrôle du conteneur ; sur un serveur, celui de la machine.
- Limites minuscules, choisies pour aller vite.

## Rejouer

```bash
bash run.sh            # tout
bash run.sh disque     # une partie ; ou : bash run.sh memoire
```
