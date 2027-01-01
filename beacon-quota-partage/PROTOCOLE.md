# Protocole : une grosse balise d'un tiers fait-elle perdre celles du site ?

Promesse jugée : « la limite de 64 Kio des requêtes `keepalive` en vol est commune à toute la page : une balise volumineuse
envoyée par un script tiers fait refuser celles du site ». Fetch Standard : la limite porte sur le groupe de fetch
(document), sans distinction d'origine de destination ni de script.

## Montage

- Page sur `http://localhost:<port>`, collecteur du site sur `localhost`, collecteur du tiers sur `127.0.0.1` (autre site).
- Le collecteur retient sa réponse 1 500 ms : la requête reste en vol. Chaque corps reçu est journalisé avec son étiquette.
- Chrome installé, Firefox et WebKit de Playwright 1.65.0, sans fenêtre, contexte neuf par passage, trois passages.

## Cas

| Cas | Tiers, d'abord | Site, 50 ms après |
|---|---|---|
| temoin | rien | `sendBeacon` 5 Kio |
| petit | `sendBeacon` 5 Kio | `sendBeacon` 5 Kio |
| gros | `sendBeacon` 62 Kio | `sendBeacon` 5 Kio |
| gros-repli | `sendBeacon` 62 Kio | `sendBeacon` 5 Kio, puis si `false`, `fetch` `keepalive` |
| gros-ordinaire | `sendBeacon` 62 Kio | `sendBeacon` 5 Kio, puis si `false`, `fetch` sans `keepalive` |
| gros-fini | `sendBeacon` 62 Kio | `sendBeacon` 5 Kio, 2 500 ms après (réponse reçue) |
| gros-iframe | `sendBeacon` 62 Kio depuis un iframe du tiers | `sendBeacon` 5 Kio |
| seul-trop-gros | rien | `sendBeacon` 70 Kio |
| seul-1-mio | rien | `sendBeacon` 1 Mio (ajouté après la première série) |
| fetch-trop-gros | rien | `fetch` `keepalive` 70 Kio (ajouté après la première série) |

Relevé : valeur rendue par `sendBeacon`, sort du `fetch`, réception par le serveur.

## Attendus, écrits avant la série

temoin, petit, gros-fini : reçu. gros : refusé (`false`, rien reçu). gros-repli : refusé aussi, même quota.
gros-ordinaire : reçu (la page reste ouverte). gros-iframe : reçu, autre document. seul-trop-gros : refusé.
Un moteur qui s'en écarte est un résultat, pas une erreur ; `temoin` et `seul-trop-gros` servent de témoins de l'instrument.

## Lecture des écarts

Première série : Firefox 159 a accepté et livré les 70 Kio de `seul-trop-gros`, prévu comme témoin de refus, et n'a refusé
aucune balise. Le refus n'est donc pas un témoin valable pour ce moteur. Deux cas ajoutés avant la série publiée disent si
son `sendBeacon` a une limite (1 Mio) et si son `fetch` `keepalive` en a une (70 Kio). La synthèse contrôle désormais que
chaque corps reçu est entier ; `temoin` reste le témoin positif commun aux trois moteurs.
