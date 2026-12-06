# Protocole : quelles pannes Uptime Kuma signale-t-il, et quand ?

Écrit le 2026-12-06, avant la série. Banc précédent non publié : 2026-10-17, Uptime Kuma 2.5.6 (même scénario, même
montage, un passage), repris dans la fiche du wiki
`supervision-site-web-disponibilite-contenu-certificat-domaine-et-battements`.

## Question

Une supervision qui ne regarde que le code HTTP laisse passer une page servie en 200 mais tronquée (fatale PHP après
l'envoi des en-têtes). Sous Uptime Kuma 2.5.13 (version stable du 2026-12-01) :

1. une sonde « HTTP(s) - Keyword » qui cherche `</html>` signale-t-elle une page tronquée, quand une sonde au code
   HTTP seul et une sonde au mot-clé placé en tête de page ne la signalent pas ?
2. les trois signalent-elles une page en 500 ?
3. une sonde « Push » (battement d'une tâche planifiée) signale-t-elle l'arrêt des battements, et un battement
   `status=down` avec son message ?
4. une panne prolongée produit-elle une seule notification (aucune relance par défaut), puis une notification de
   retour ?

## Montage

- Image `louislam/uptime-kuma:2.5.13` (empreinte `sha256:d4cc60d8f4f2b103425ae4206ddbb2f2cc8f01b3280c7b9f9b4f1a5dc9eb279e`),
  conteneur neuf par passage (préfixe `banc-kuma-`, base SQLite dans le conteneur, port publié sur 127.0.0.1 au port
  choisi par Docker), supprimé à la fin.
- `cible.py` : serveur local (port choisi par le système) ; `/page` sert une page de 2,2 Ko dont l'état suit la phase
  (`ok` : document complet jusqu'à `</html>` ; `tronque` : 200, corps coupé avant le pied de page et `</html>` ;
  `erreur` : 500) ; `/webhook` journalise chaque notification reçue (`brut/…-alertes.jsonl`). Joint depuis le
  conteneur par `host.docker.internal`.
- `kuma-setup.js` (socket.io-client 4.8.4) : compte administrateur du banc (mot de passe tiré au hasard, gardé hors du
  dépôt), une notification webhook, quatre sondes : M1 mot-clé `</html>`, M2 code HTTP seul (200-299), M3 mot-clé
  « Banc supervision » (titre, en tête de page), intervalle 20 s, 1 nouvelle tentative à 20 s, aucune relance ; M4
  Push, intervalle 30 s, 0 tentative.
- `scenario.sh` : phases horodatées (`brut/…-scenario.log`) : `ok` 60 s avec un battement toutes les 10 s ;
  `tronque` 90 s, battements arrêtés ; `ok` 50 s, battements repris ; battement `status=down&msg=…` ; `erreur` 60 s ;
  `ok` avec un dernier battement, puis 45 s sans battement.
- 2 passages. Délais publiés à la seconde (l'horloge de Kuma travaille par intervalles de 20 et 30 s) ; charge du
  poste relevée au départ, pas gardée. `synthese.py` imprime `RESULTATS.md`.

## Attendus (écrits avant la série, d'après le banc du 2026-10-17)

| Phase | M1 `</html>` | M2 code HTTP | M3 mot-clé en tête | M4 push |
|---|---|---|---|---|
| page tronquée (90 s) | panne signalée dans la phase | rien | rien | panne « No heartbeat in the time window » 30 à 35 s après le dernier battement |
| retour `ok` | retour signalé | rien | rien | retour signalé au premier battement |
| `status=down&msg=…` | | | | panne signalée aussitôt, message repris |
| page en 500 (60 s) | panne | panne | panne | |
| retour `ok` | retour | retour | retour | retour |
| 45 s sans battement | | | | panne « No heartbeat » |

Et pour chaque sonde, une seule notification par changement d'état : aucune relance pendant une panne.

## Témoins

- Les quatre sondes sont créées (réponse `ok` de l'API) et la page est demandée par M1, M2 et M3 dans chaque phase.
- Aucune notification pendant la première phase `ok`.

## Écart au protocole (2026-12-06)

Premier lancement interrompu avant toute mesure : Kuma répondait en HTTP mais refusait encore le WebSocket quand
`kuma-setup.js` a voulu créer les sondes (« websocket error »). Correctifs : attente de `/api/entry-page`, puis jusqu'à
30 tentatives de connexion. Deuxième lancement, même échec : Uptime Kuma 2 démarre sur l'écran de choix de la base et
n'ouvre son API qu'une fois ce choix fait (`/api/entry-page` rend `{"type":"setup-database"}`). Correctif : `POST
/setup-database` avec `{"dbConfig":{"type":"sqlite"}}`, réponse gardée dans `brut/…-base.json`, puis attente de
`entryPage`. Troisième lancement : création des sondes bloquée, le mot de passe tiré au hasard (hexadécimal) étant
refusé comme trop faible, et les appels suivants, non authentifiés, restant sans réponse. Correctif : mot de passe en
base64 complété de majuscule, chiffre et symbole ; `kuma-setup.js` s'arrête au premier refus et après 60 s.
Quatrième lancement, même blocage, diagnostiqué à part sur un conteneur de test : le serveur n'enregistre ses
gestionnaires qu'après l'envoi de `info`, `setup` et `loginRequired` ; un appel émis dès la connexion est perdu sans
réponse (le mot de passe n'y était pour rien). Correctif : création des sondes après `loginRequired`, plus 500 ms.
Aucune donnée produite par ces quatre lancements (dossiers retirés), attendus inchangés.

## Limites

- Un seul scénario, intervalles courts (20 et 30 s) : les délais suivent ces intervalles, pas ceux d'une sonde réelle.
- Alertes d'échéance de certificat et de domaine non testées (lues dans le code par la fiche).
