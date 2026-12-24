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

## Série rejouée le 24 décembre 2026

La première série passait par des paquets de 65 535 octets, MTU d'usine des conteneurs de Docker Desktop : le démarrage lent de TCP n'y était pas reproduit. `run.sh` ramène le MTU à 1 500 ; les résultats de ce dossier viennent de la série rejouée. La première reste lisible au commit `ecf8bb2e01c257b92963b3897e0113d72ec14190`.

Ce que le rejeu change : la conclusion s'inverse. Les attentes 1 et 3 sont démenties : à partir de dix domaines, le LCP d'une photo écrite dans le HTML recule d'un tiers sur le réseau lent, à tout poids. L'attente 4 aussi pour Firefox et WebKit, qui la reçoivent 0,6 s plus tard. Sept visites dans les trois moteurs, au lieu de cinq.

Contre-épreuve ajoutée après la série, pour écarter un effet de la file simulée (1 000 paquets, plus profonde que beaucoup de liaisons) : mêmes pages avec une file de 100 paquets, `FILE=100 CAS='0-0 500-1 500-5 500-10 2000-10 0-0-tard 500-10-tard 2000-10-tard' bash run.sh 7`, fichiers `brut/file100-*`. Lecture : un retard dû à la file simulée aurait disparu ; il se maintient.

Partie à trois moteurs rejouée une seconde fois le 24 décembre 2026 : `ignoreHTTPSErrors` de Playwright, seul, fait ouvrir à Chrome chaque connexion HTTPS deux fois ; les tiers partaient après la photo et Chrome sortait sans retard. Le certificat est maintenant admis au lancement, et Chrome montre le même retard que les autres. Série fautive lisible au commit `cccd8ced74e9630b746b51b6bc8f88b913251818`.
