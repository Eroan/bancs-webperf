# Ce que coûte chaque ajout par défaut de WordPress sur le front

Question : emojis, styles globaux, `classic-theme-styles`, jQuery Migrate, `comment-reply`, liens du `<head>`, mise en ligne des feuilles de blocs : combien d'octets, de requêtes et de millisecondes rend chaque retrait ?

Client : Chrome 159 sans fenêtre, mobile 390 × 844 (densité 2), contexte neuf à chaque visite, ordre tiré au sort, médianes. Serveur : nginx 1.30.9 en HTTP/2 dans un conteneur, réseau façonné par `tc netem` à la sortie du serveur : « lent » (1,6 Mbit/s, 150 ms) et « rapide » (9 Mbit/s, 60 ms). Avant chaque visite, deux requêtes témoins doivent répondre en moins de 1,2 fois la durée au repos. Série lancée processeur au repos à 70 % au moins. Les deux réseaux se jouent en même temps, chacun dans son Chrome et son conteneur, sur un poste de 14 cœurs.
Processeur du navigateur ralenti quatre fois. HTML et fichiers sortent du cache de nginx (temps serveur nul, témoin `X-Cache`).

WordPress 7.2, un article fait de blocs du cœur (image, titres, colonnes, bouton, citation, liste), commentaires ouverts, jQuery demandé dans l'en-tête comme le font beaucoup d'extensions. Thème classique (Twenty Twenty-One) et thème de blocs (Twenty Twenty-Five). Variantes : un retrait à la fois, tous ensemble (thème classique), feuilles jamais mises en ligne (`styles_inline_size_limit` à 0), feuille de blocs entière au lieu des feuilles par bloc.

Attentes : Un passage pilote a servi à régler le banc ; ces attentes ont été écrites avant la série, après la lecture du pilote.

1. Chaque retrait pèse moins de 3 Ko compressés, sauf jQuery Migrate.
2. Aucun ne déplace le premier affichage de plus de 5 %, sauf jQuery Migrate, script bloquant.
3. `styles_inline_size_limit` à 0 ajoute une feuille bloquante par bloc et retarde l'affichage.

Constat contraire à l'attente 2 : jQuery Migrate non plus ne déplace pas le premier affichage de plus de 5 % ; seuls les six retraits ensemble le font.

Témoin de cache : une réponse par visite n'est pas un `HIT`. Rejoué sur une copie du banc qui imprime l'adresse : c'est l'avatar du commentaire d'exemple, demandé à Gravatar, donc seul appel qui sort de la machine. Il est en bas de page et n'entre pas dans les octets comptés.

Limites : un seul article, sans extension ; HTML servi du cache ; Chrome seul.

## Série rejouée le 24 décembre 2026

La première série passait par des paquets de 65 535 octets, MTU d'usine des conteneurs de Docker Desktop : le démarrage lent de TCP n'y était pas reproduit. `run.sh` ramène le MTU à 1 500 ; les résultats de ce dossier viennent de la série rejouée. La première reste lisible au commit `ecf8bb2e01c257b92963b3897e0113d72ec14190`.

Le rejeu ne déplace presque rien : le HTML, de 8 à 16 Ko, remplit déjà à peu près le premier envoi, et la feuille de style part dans une fenêtre élargie (explication la plus probable).
