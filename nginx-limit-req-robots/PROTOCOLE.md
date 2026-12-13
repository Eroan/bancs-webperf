# Protocole : limitation de débit nginx pour les robots visés

Question : avec une clé de limitation posée par `map` pour les seuls agents visés, `limit_req_zone … rate=10r/m` et
`limit_req … burst=5 nodelay` sur les chemins d'action, combien de requêtes d'un robot passent, à quels instants, et
les autres agents et les autres chemins sont-ils touchés ?

## Montage

- `nginx.conf` : le `map`, la zone et la `location` des actions du snippet du wiki, servis sur deux fichiers
  statiques (`www/`). La `location` d'`admin-ajax.php`, qui demande PHP, n'est pas reprise. `try_files` et non
  `return` : `return` répond en phase de réécriture, avant que `limit_req` ne joue.
- `run.sh` : image officielle `nginx:1.30.9` (variable `IMAGE`), conteneur nommé `banc-nginx-limit-req-robots`,
  port publié sur `127.0.0.1`, `nginx -t`, puis `banc.py`.
- `banc.py` : requêtes émises depuis l'hôte à instants fixes (une toutes les 0,33 s pendant 10 s, ou une toutes les
  0,2 s pendant 61 s). Le conteneur est redémarré avant chaque scénario : la zone de comptage repart vide, les agents
  visés partageant la même clé (l'adresse du client).

## Instruments

Statut HTTP et instant d'émission de chaque requête (horloge monotone de l'hôte, arrondi à 0,1 s). Témoins : un agent
de navigateur ne doit jamais recevoir de 429, un agent visé doit en recevoir ; sinon `synthese.py` sort en erreur.

## Limites

- Une seule adresse cliente : la séparation des compteurs par adresse n'est pas exercée.
- Les instants sont ceux de l'émission ; ils découlent du débit configuré (une place toutes les 6 s), pas de la machine.
- Pas de PHP, pas de proxy devant nginx : le module realip n'est que constaté dans `nginx -V`.

## Rejouer

```bash
bash run.sh                       # nginx:1.30.9
IMAGE=nginx:1.31.11 bash run.sh   # autre version : une série par image dans brut/
```
