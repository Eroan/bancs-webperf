# Scripts tiers : le poids, le nombre de domaines ou le calcul ?

Question : à partir de quel poids, de quel nombre de domaines, des scripts tiers `async` retardent-ils l'affichage ? Le moment du chargement et le calcul pèsent-ils plus ?

Client : Chrome 159 sans fenêtre, mobile 390 × 844 (densité 2), contexte neuf à chaque visite, ordre tiré au sort, médianes. Serveur : nginx 1.30.9 en HTTP/2 dans un conteneur, réseau façonné par `tc netem` à la sortie du serveur : « lent » (1,6 Mbit/s, 150 ms) et « rapide » (9 Mbit/s, 60 ms). Avant chaque visite, deux requêtes témoins doivent répondre en moins de 1,2 fois la durée au repos. Série lancée processeur au repos à 70 % au moins. Les deux réseaux se jouent en même temps, chacun dans son Chrome et son conteneur, sur un poste de 14 cœurs.

Page : une feuille de 15 Ko, deux scripts maison `defer` de 25 Ko, une photo de premier écran. Tiers : 0, 250, 500, 1 000, 2 000 Ko compressés sur dix domaines ; 500 Ko sur 1, 5, 10, 15, 30 domaines ; mêmes scripts en fin de corps ou insérés après `load`. Cas « tard » : la photo est insérée par le second script maison, comme le fait un carrousel. Cas « calcul » : chacun des dix scripts occupe le processeur 100 ms. Chaque domaine a son certificat, donc sa connexion.

`moteurs.mjs` rejoue six de ces pages dans Chrome, Firefox et WebKit (Playwright 1.65.0) : un port de 127.0.0.1 par « domaine », faute de table de noms dans les deux derniers ; Firefox sans `isMobile`, dont le premier affichage est faux dans ce mode. Chrome y rouvre ses connexions à cause du certificat de banc : les moteurs se comparent chacun à leur propre page sans tiers, pas entre eux.

Attentes : Un passage pilote a servi à régler le banc ; ces attentes ont été écrites avant la série, après la lecture du pilote.

1. Photo présente dans le HTML et prioritaire : le poids et le nombre de domaines ne déplacent presque pas le LCP, les tiers arrivant après l'ouverture de leurs connexions ; seul `load` recule.
2. Photo insérée tard : le LCP recule avec le poids des tiers.
3. Le nombre de domaines, à poids égal, compte peu.
4. Les trois moteurs font passer la photo avant les scripts `async` tiers.
5. Le calcul des tiers retarde le LCP quand ils arrivent avant l'image.

Limites : pas de résolution DNS, un seul goulot commun à tous les domaines, scripts de tailles égales, processeur non ralenti.
