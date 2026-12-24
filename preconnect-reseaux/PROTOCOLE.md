# Protocole : que rend `preconnect` sur un réseau mobile ?

## Questions

1. Image principale sur un autre domaine : `preconnect` avance-t-il le LCP quand l'image est dans le HTML, puis quand elle est cachée dans une feuille de style ?
2. Feuille et police sur deux autres domaines (cas de Google Fonts) : que rendent les deux `preconnect`, et que coûte l'oubli de `crossorigin` ?
3. Six `preconnect` vers des domaines inutilisés retardent-ils la page ?

## Montage

- Origines : ports différents du même serveur nginx 1.30.9, chacun avec sa connexion TCP et TLS 1.3 ; même lien bridé pour toutes (`tc netem`). Image de 107,7 Ko. Pas de résolution DNS : `localhost`.
- Chrome sans fenêtre, mobile émulé, ordre tiré au sort. Un profil neuf sur disque par page, chargée 3 s après le lancement. Deux montages écartés au passage pilote : contexte isolé de Playwright, où aucune connexion préouverte n'a servi, page neutre préalable comprise ; profil réutilisé, où Chrome préouvre de lui-même les origines déjà vues, ce qui efface la différence.
- Temps des ressources lus par CDP : celles qu'une feuille d'un autre domaine demande manquent dans Resource Timing. Témoin : durée de connexion de la ressource, nulle quand `preconnect` a servi.

## Attendus écrits avant la série

Image dans le HTML : gain nul, Chrome la découvre aussitôt. Fond CSS : gain proche du temps de connexion (deux allers-retours). Police : gain sur l'origine de la police seulement. Six inutiles : effet faible.

## Limites

Sans DNS, le gain de `preconnect` est un minimum : une vraie origine y ajoute la résolution. Série jouée sur un poste de travail en service, processeur inactif à 70 % au moins avant le départ.

## Rejouer

`ln -s <dossier d'un banc avec Playwright>/node_modules node_modules ; IMAGE=photo.jpg POLICE=police.woff2 bash run.sh 7 && python3 synthese.py`

## Série rejouée le 24 décembre 2026

La première série passait par des paquets de 65 535 octets, MTU d'usine des conteneurs de Docker Desktop : le démarrage lent de TCP n'y était pas reproduit. `run.sh` ramène le MTU à 1 500 ; les résultats de ce dossier viennent de la série rejouée. La première reste lisible au commit `ecf8bb2e01c257b92963b3897e0113d72ec14190`.
