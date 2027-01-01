# Protocole : où `node --cpu-prof` écrit-il ses profils, et quand n'en écrit-il pas ?

Promesses jugées : la documentation de Node 26 (`cli.md`) et le billet « Node CPU Profiling » (Web Performance Calendar,
2026-12-31), dont « `NODE_OPTIONS` refuse `--cpu-prof` jusqu'à la 22 » et « un nom fixe écrase les profils ».

## Montage

Images `node:22`, `node:24` et `node:26` (versions imprimées), conteneur jetable, `cas.sh` : chaque cas dans un dossier neuf.
`lent.cjs` calcule 300 ms, lance un worker (200 ms), puis un processus enfant par `spawn` dans le sous-dossier `sous/` (200 ms).

## Cas et attendus, écrits avant la série publiée

Un premier passage de tri (2027-01-01) a fixé ces attendus ; la série publiée les contrôle.

| Cas | Commande | Attendu |
|---|---|---|
| option | `node --cpu-prof` | 2 profils : fil principal (fil 0) et worker ; aucun pour l'enfant |
| options_env | `NODE_OPTIONS="--cpu-prof"` | 3 profils, celui de l'enfant dans `sous/` |
| dir_relatif_env | avec `--cpu-prof-dir=./p` | 3 profils, `p/` recréé sous le dossier courant de l'enfant |
| dir_absolu_env | avec `--cpu-prof-dir=/tmp/abs` | 3 profils dans le même dossier |
| nom_pid | `--cpu-prof-name='P.${pid}.cpuprofile'` | 1 seul profil pour deux fils : l'un écrase l'autre |
| nom_fixe_env | `--cpu-prof-name=fixe.cpuprofile` | 1 profil par dossier, fils confondus |
| sigterm | processus arrêté par SIGTERM, sans gestionnaire | aucun profil, sortie 143 |
| sigint | même arrêt, gestionnaire qui appelle `process.exit(0)` | 1 profil |

Aucune durée publiée.
