# Scripts tiers : à partir de combien de domaines, et selon qui les insère

Questions, laissées ouvertes par `tiers-nombre-et-poids` :

1. À partir de combien de domaines tiers des scripts `async` retardent-ils la photo du premier écran ?
2. Un gestionnaire de balises (un script qui en insère neuf autres) coûte-t-il plus ou moins que dix balises écrites dans le HTML ?
3. Quel remède tient : `fetchpriority="low"`, `defer`, un seul domaine tiers, le domaine du site, l'insertion après `load` ?
4. Que coûte un seul script tiers synchrone placé avant la feuille de style ?

Montage : celui de `tiers-nombre-et-poids`. Une feuille de 15 Ko, deux scripts maison `defer` de 25 Ko, une photo dans le HTML en `fetchpriority="high"`, des scripts tiers de 50 Ko compressés, un par domaine (certificats distincts, donc connexions distinctes). nginx 1.30.9 en HTTP/2 dans un conteneur, paquets de 1 500 octets, réseau façonné par `tc netem` à la sortie du serveur : 1,6 Mbit/s et 150 ms ; 9 Mbit/s et 60 ms. Chrome 159 sans fenêtre, mobile émulé, contexte neuf à chaque visite, ordre tiré au sort, deux sondes au repos avant chaque visite. Série lancée quand le processeur est au repos à 70 % au moins.

`moteurs.mjs` rejoue six pages dans Chrome, Firefox et WebKit de Playwright, un port de 127.0.0.1 par « domaine » : chaque moteur se compare à sa propre page sans tiers.

Attentes écrites avant la série :

1. Le retard apparaît entre 3 et 6 domaines, puis plafonne : chaque connexion envoie son premier lot de paquets sur la même ligne, et la photo attend ce surplus.
2. Le gestionnaire coûte moins que dix balises : ses neuf scripts partent deux allers-retours plus tard, quand la photo est déjà en route. Sur le réseau lent, il en reste une partie.
3. `low` et `defer` ne changent rien (les connexions sont distinctes, aucune priorité ne s'applique entre elles) ; un seul domaine tiers et l'insertion après `load` ne coûtent rien ; le domaine du site coûte cher sur nginx 1.30, qui sert dans l'ordre des demandes.
4. Le script synchrone retarde le premier affichage de trois allers-retours au moins (connexion, TLS, réponse) plus son temps de transfert.

Témoins : nombre de scripts exécutés et de domaines joints égal à l'attendu par page ; photo retenue comme élément du LCP ; « retardé » se compte par visite face à la médiane sans tiers, plus de 10 %, et la page `gestionnaire-load`, où la cause est impossible, doit en compter zéro ou une.

Limites : pas de résolution DNS, un seul goulot commun à tous les domaines, scripts sans calcul, processeur non ralenti.

Lecture :

1. Le retard apparaît bien entre quatre et six domaines, mais ne plafonne pas avant dix : il grandit avec chacun.
2. Dans Chrome, le gestionnaire ne coûte rien au LCP, même sur le réseau lent. Dans Firefox et WebKit, il coûte 178 et 58 ms sur le réseau lent, et deux domaines retardent déjà la photo (182 et 125 ms) : le seuil de quatre à six domaines vaut pour Chrome.
3. Confirmée pour `low`, `defer`, le domaine unique et l'insertion après `load` ; le domaine du site coûte moins cher que prévu.
4. Confirmée : premier affichage retardé de 968 ms sur le réseau lent (déduit), 304 sur le rapide.

La partie à trois moteurs a été rejouée : `ignoreHTTPSErrors` de Playwright, seul, fait ouvrir à Chrome chaque connexion HTTPS deux fois (640 à 794 ms de connexion au lieu de 315 à 323, à 150 ms), ce qui repoussait les tiers après la photo et effaçait le retard. Le certificat est maintenant admis au lancement.
