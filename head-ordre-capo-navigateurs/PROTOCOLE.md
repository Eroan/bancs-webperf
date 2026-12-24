# Méthode CAPO : quels blocages évite-t-elle, dans quel navigateur ?

## Question

Le banc `head-ordre-capo` a mesuré la vitesse de huit ordres dans le seul Chrome. Or CAPO ne promet pas un gain sur chaque page : elle vise à écarter les blocages, quel que soit le navigateur. Quels blocages l'ordre du `head` crée-t-il réellement, et dans quels moteurs ?

## Montage

- Trois moteurs par Playwright, sans fenêtre, mobile émulé de 390 px, contexte neuf à chaque visite, ordre tiré au sort : Chrome installé, Firefox et WebKit fournis par Playwright. WebKit de Playwright n'est pas Safari publié. Firefox en fenêtre de 390 px **sans** émulation mobile : avec `isMobile`, Firefox 159.0 de Playwright annonce un premier affichage avant la feuille de style (53 ms contre 1 085 sans, page d'essai à feuille rendue après une seconde), vu au passage pilote et vérifié à part ; les pages « viewport » ne se jouent donc que dans Chrome et WebKit.
- **Ordres complets** : les 32 balises du banc précédent en ordre CAPO, CAPO avec photo et `async` après les feuilles, ordre d'un CMS, ordre inverse, et 30 Ko de JSON-LD à la fin ou en haut. Puis trois ordres (CAPO, CMS, inverse) avec un script synchrone tiers rendu après 600 ms, sans préchargement de photo ; ces pages n'ont pas non plus de script `async`. Leur `preconnect` est sans effet dans Chrome et Firefox, dont le contexte isolé de Playwright ne l'exécute pas ; il agit dans WebKit.
- **Un blocage par page** (réseau lent seulement) : titre avant ou après un script synchrone d'une seconde ; court script en ligne qui injecte un script `async`, avant ou après une feuille d'une seconde ; ce que chaque moteur demande pendant qu'un script d'une seconde bloque l'analyse, avec et sans CSP en `<meta>`, et un témoin sans ce script ; `meta charset` au début ou après 4 Ko et plus, le serveur n'annonçant pas l'encodage ; balise viewport avant ou après un préchargement à `imagesrcset`.
- nginx 1.30.9 en HTTP/2, fichiers précompressés, encodage annoncé en en-tête sauf dans les deux pages « codage » (dans le banc précédent il ne l'était nulle part, ce qui pénalisait peut-être l'ordre inverse). Un petit serveur Node dans la même pile réseau rend les réponses retardées et tient le rôle du tiers sur un autre port. Un couple de serveurs par moteur ; débit et latence par `tc netem` : 1,6 Mbit/s et 150 ms, 9 Mbit/s et 60 ms.
- **`preconnect`** : essai à part (`preconnect.mjs`), avant ou après un script synchrone d'une seconde, profil neuf sur disque par page, serveurs locaux sans bridage, aucune requête vers le tiers. Dans Firefox, `network.http.speculative-parallel-limit` est remis à 20, sans quoi le témoin (`preconnect` seul) n'ouvre rien. Cinq passages.
- Instants de demande lus dans le journal des serveurs, depuis l'arrivée de la demande du document : même horloge et même méthode pour les trois moteurs. Premier affichage, titre et fin de chargement lus dans la page.
- Avant chaque visite, deux sondes HTTPS de suite sous 1,2 fois la durée au repos. Les trois moteurs tournent en même temps, chacun sur sa ligne.

## Attendus écrits avant la série

1. Titre : retardé d'une seconde dans les trois moteurs quand il suit le script.
2. Injection après la feuille : script injecté demandé une seconde plus tard dans les trois moteurs, une feuille en attente bloquant tout script en ligne qui la suit.
3. Découverte : feuille, `async`, `defer` et préchargements demandés pendant le blocage par les trois moteurs ; différences sur `preconnect`, `@import` en ligne et `modulepreload`.
4. Codage tardif : document redemandé ou réanalysé dans au moins un moteur.
5. Viewport tardif : image d'ordinateur choisie dans Chrome et WebKit.
6. Ordres complets : écarts plus grands entre moteurs qu'entre ordres ; ordre inverse le plus lent partout.

## Série complémentaire, ajoutée après la série

Dans WebKit seulement, l'ordre CAPO avec tiers affichait 0,8 s après celui du CMS. Les deux ordres ont été rejoués avec et sans `preconnect`, puis avec ce `preconnect` déplacé en tête de l'ordre du CMS (`CAS=… bash run.sh 7`, réseau lent), pour séparer l'effet de l'ordre de celui du `preconnect`.

## Limites

Le tiers répond en HTTP/1.1 avec un certificat auto-signé admis par le pilote : le retard dû au `preconnect` dans WebKit est à confirmer sur Safari et avec un vrai certificat, sa cause n'est pas établie.

Ordinateur sans bridage du processeur ; un seul serveur, sans CDN ; Chrome 159 et versions de Playwright dites dans les résultats ; Safari sur iPhone non essayé.

## Rejouer

`ln -s <dossier d'un banc avec Playwright>/node_modules node_modules ; IMAGE=<photo.jpg> POLICE=<police.woff2> bash run.sh 7 && CAS=tiers-capo,tiers-capo-sans-preconnect,tiers-cms,tiers-cms-preconnect-en-tete,tiers-cms-sans-preconnect bash run.sh 7 && python3 synthese.py`

## Série rejouée le 24 décembre 2026

La première série passait par des paquets de 65 535 octets, MTU d'usine des conteneurs de Docker Desktop : le démarrage lent de TCP n'y était pas reproduit. `run.sh` ramène le MTU à 1 500 ; les résultats de ce dossier viennent de la série rejouée. La première reste lisible au commit `ecf8bb2e01c257b92963b3897e0113d72ec14190`.
