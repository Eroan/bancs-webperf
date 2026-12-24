# Ce que coûte une redirection avant la page, et sur une ressource

Question : combien ajoute chaque redirection à l'affichage d'une première visite, selon qu'elle reste sur la même origine, change d'origine ou passe de HTTP à HTTPS ?

Client : Chrome 159 sans fenêtre, mobile 390 × 844 (densité 2), contexte neuf à chaque visite, ordre tiré au sort, médianes. Serveur : nginx 1.30.9 en HTTP/2 dans un conteneur, réseau façonné par `tc netem` à la sortie du serveur : « lent » (1,6 Mbit/s, 150 ms) et « rapide » (9 Mbit/s, 60 ms). Avant chaque visite, deux requêtes témoins doivent répondre en moins de 1,2 fois la durée au repos. Série lancée processeur au repos à 70 % au moins. Les deux réseaux se jouent en même temps, chacun dans son Chrome et son conteneur, sur un poste de 14 cœurs.

Page d'arrivée : HTML, une feuille de 15 Ko compressés, une photo de premier écran. Cas : page directe ; une, deux, trois redirections 301 sur la même origine ; domaine nu vers `www` (certificats distincts, puis certificat commun aux deux noms) ; HTTP vers HTTPS ; HTTP domaine nu vers l'adresse finale en une fois, ou en deux étapes dans les deux ordres ; redirection par JavaScript et par `meta refresh` ; feuille ou photo redirigée, sur la même origine ou depuis une autre. Le contexte neuf écarte les 301 et la politique HSTS déjà en cache : c'est la première visite.

Attentes : Un passage pilote a servi à régler le banc ; ces attentes ont été écrites avant la série, après la lecture du pilote.

1. Même origine : un aller-retour par redirection.
2. Nouvelle origine : trois allers-retours de plus (TCP, TLS, requête) ; un certificat commun en épargne deux en HTTP/2.
3. Une feuille redirigée retarde le premier affichage d'autant ; une photo redirigée ne retarde que le LCP.

Constat contraire à l'attente 3 : la feuille redirigée retarde le premier affichage de plus que son aller-retour, parce que la photo passe alors devant elle sur la ligne.

Limites : pas de résolution DNS (elle s'ajoute à chaque nouveau nom), serveur sans temps de calcul (une redirection rendue par PHP ajoute le sien), Chrome seul.

## Série rejouée le 24 décembre 2026

La première série passait par des paquets de 65 535 octets, MTU d'usine des conteneurs de Docker Desktop : le démarrage lent de TCP n'y était pas reproduit. `run.sh` ramène le MTU à 1 500 ; les résultats de ce dossier viennent de la série rejouée. La première reste lisible au commit `ecf8bb2e01c257b92963b3897e0113d72ec14190`.
