# Protocole : `<link rel=preconnect>` selon le binaire Chrome et l'origine (rejeu de l'observation 1303)

Écrit le 2026-12-18 après les passages pilotes et avant les séries A et B ; complété après la série (section « Lecture »).

## Question

Le banc abandonné du 2026-12-15 (`preconnect-crossorigin-connexions`) avait vu chrome-headless-shell 159 n'ouvrir
aucune connexion pour `preconnect`, et la reprise de la connexion préouverte varier entre Chrome installé et Chrome for
Testing. Rejeu : selon le binaire (chrome-headless-shell, Chrome for Testing complet en `--headless=new`, Chrome installé
en `--headless=new`) et l'origine (locale HTTP/1.1, CDN public jsDelivr en HTTPS/h2), la requête qui suit un `preconnect`
reprend-elle la connexion préouverte ?

## Montage

- `banc.mjs` : origine A `http://127.0.0.1:<port A>` (page), origine B `http://localhost:<port B>` (script classique et
  police de 64 octets, `Access-Control-Allow-Origin: *`, `no-store`), ports choisis par le système, marqueur
  `d2-preconnect-banc` relu par `fetch` et dans le DOM de chaque page. B numérote chaque connexion acceptée et note sa
  fermeture. Origine distante : `cdn.jsdelivr.net` (js-cookie 3.0.5, police Inter 5.1.0), page toujours servie par A.
- Indice : aucun, `preconnect` sans `crossorigin`, `preconnect crossorigin` ; ressource demandée 1 500 ms après `load`
  (script inséré ou `FontFace.load()`).
- Mesure (CDP brut, `cdp.mjs`) : `Network.responseReceived`, `timing.connectStart` (-1 = connexion déjà ouverte),
  `connectionId`, `connectionReused`. Navigateur relancé sur profil neuf à chaque cas.
- Témoin de l'instrument d'abord, par binaire et origine : sans indice, deux requêtes successives vers l'origine, la
  seconde doit sortir à `connectStart` -1. Témoin négatif : sans indice, la requête ouvre sa connexion (≥ 0).
- Série A : navigation lancée dès le démarrage (comme le banc du 2026-12-15), 10 passages par cas apparié, 3 par cas
  croisé. Série B : Chrome installé seul, navigation 3 s après le démarrage, 10 passages.
- Binaires : chrome-headless-shell 159.0.8154.59 (copie de `resource-hints-ecarts/vendor`), Chrome for Testing
  156.0.8078.4 (cache Playwright 1248), Chrome installé 159.0.8154.108. Chrome for Testing 159 absent du poste
  (téléchargement non fait). NetLog (`--log-net-log`, `lire-netlog.py`) sur passages isolés pour la cause.
- Garde de repos avant chaque série (seuil 85 %), aucun autre navigateur de banc au départ ni à la fin.

## Lecture

`RESULTATS.md` (imprimé par `synthese.py`, sortie 0). chrome-headless-shell : aucune reprise (0/10 dans chaque cellule,
locale et distante), aucune connexion ouverte avant la requête côté serveur, aucune tâche `is_preconnect` ni résolution
spéculative au NetLog, `dns-prefetch` compris (3 passages). Chrome for Testing 156 : reprise 10/10 dans les cas appariés,
locale et distante. Chrome installé 159 lancé et aussitôt navigué : connexion préouverte puis fermée avant la requête
(locale : 19 cas sur 20 fermés, reprise 1/20 ; distante : reprise 0/20), NetLog : `SOCKET_POOL_CLOSING_SOCKET` « Cert
verifier changed » dans les quelque 200 ms qui suivent la première navigation. Même binaire, navigation 3 s après le
démarrage : reprise 10/10 dans chaque cellule. Cas croisés (`crossorigin` ne correspondant pas à la ressource) : 0
reprise partout, la connexion préouverte restant inutilisée.

## Limites

- Sans fenêtre seulement (Chrome en fenêtre non lancé, faute d'accord). Chrome for Testing 159 non testé.
- Cause de l'absence dans headless-shell : `NetworkHintsHandler` lié par `chrome/browser/chrome_browser_interface_binders.cc`,
  absent de `headless/lib/browser/headless_content_browser_client.cc` (lus sur `main` le 2026-12-18, `code/`).

Versement dans le dépôt (2026-12-18) : le NetLog de Chrome installé est versé en extrait, `netlog/chrome159-sans-script.extrait.json`, produit par `python3 filtrer-netlog.py <netlog complet> <extrait>` : constantes, plus les événements des sources du banc (page locale, `localhost`, jsDelivr) et de leurs dépendances (501 sur 5 310). Les requêtes de fond du navigateur sont écartées : elles portaient la clé d'API intégrée à Chrome. Toute clé restante est masquée, ainsi que le nœud de cache `rrN---sn-…gvt1.com`. Contrôle : `lire-netlog.py <extrait> localhost` rend les mêmes 239 lignes que sur le journal complet, nom de nœud masqué près, fermeture « Cert verifier changed » comprise ; un motif absent fait sortir le filtre en erreur. Journal complet non versé (le contrôle « AIza » doit rendre 0 avant tout versement d'une capture réseau). Les journaux de chrome-headless-shell ne parlent qu'à `127.0.0.1` et `localhost`. `code/` : deux fichiers Chromium (licence BSD, en-têtes conservés) lus sur `main` le 2026-12-18.
