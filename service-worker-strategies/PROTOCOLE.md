# Service worker : fait-il mieux que le cache HTTP à la page suivante ?

Questions :

1. Sur un site dont les fichiers statiques sont en cache un an, que rend un service worker qui les sert depuis Cache Storage ?
2. Que coûte un service worker qui ne fait que relayer, ou qui n'a pas de gestionnaire `fetch` ? Et son démarrage, quand il est arrêté ?
3. Que rend le HTML servi depuis le cache, et que rend la précharge de navigation (`navigationPreload`) sur un « réseau d'abord » ?
4. Le service worker rattrape-t-il de mauvais en-têtes de cache ?

Montage : page de 20 Ko de HTML compressé, feuille de 14 Ko, deux scripts `defer` de 60 Ko, photo de premier écran. nginx 1.30.9 en HTTP/2 dans un conteneur, paquets de 1 500 octets, réseau façonné par `tc netem` : 1,6 Mbit/s et 150 ms ; 9 Mbit/s et 60 ms. Chrome 159 sans fenêtre, mobile émulé.

Une mesure : contexte neuf, visite de `a.html`, attente du service worker actif et de son précache, `about:blank`, puis visite de `b.html` (même feuille, mêmes scripts, même photo), seule mesurée. État « arrêté » : `ServiceWorker.stopAllWorkers` (CDP) avant la seconde visite, comme après trente secondes sans page ; état « actif » : visite enchaînée. Le script du service worker pèse 30 Ko compressés, taille d'une bibliothèque courante.

Variantes : sans service worker, statiques en `immutable` ou en `no-cache` ; service worker sans `fetch` ; relais (`respondWith(fetch(request))`) ; statiques depuis le cache, navigation non interceptée ; réseau d'abord pour le HTML, avec et sans précharge de navigation ; HTML et statiques depuis le cache.

`moteurs.mjs` rejoue quatre variantes, service worker actif, dans Chrome, Firefox et WebKit de Playwright, sur `http://localhost` (contexte sûr sans certificat) en HTTP/1.1 : chaque moteur se compare à sa page sans service worker. Profil persistant neuf à chaque visite : une première série, jouée dans le contexte ordinaire de Playwright, montrait WebKit retélécharger les statiques sous un service worker de relais ; c'est l'effet de la navigation privée, sans cache disque, gardée ici comme cas à part.

Attentes écrites avant la série :

1. Rien de mesurable : le cache HTTP sert déjà la feuille en quelques millisecondes.
2. Relais : quelques millisecondes actif, 20 à 60 ms arrêté sur ce poste (170 ms en médiane sur Android d'après Chrome). Sans `fetch` : rien. Statiques seuls : la navigation attend quand même le démarrage, le navigateur devant demander au worker s'il intercepte.
3. HTML depuis le cache : le plus gros gain, un aller-retour et le transfert du HTML ; la précharge de navigation efface le coût du démarrage.
4. Oui : c'est là qu'il rend le plus, une fois les fichiers en `no-cache`.

Témoins : `navigator.serviceWorker.controller` non nul ; aucune requête de statique reçue par le serveur pendant la seconde visite, sauf en `no-cache` sans service worker et en relais ; photo élément du LCP.

Limites : processeur non ralenti, le ralentissement de Chrome ne s'appliquant pas au worker : le démarrage est un plancher. Serveur qui répond aussitôt.

Lecture :

1. Confirmée : écarts de 8 ms au plus, dans les deux sens.
2. Relais : confirmée pour l'état actif ; arrêté, 3 ou 4 ms de démarrage seulement sur ce poste, moins qu'attendu. Statiques seuls, worker arrêté : la page n'attend pas le démarrage (`workerStart` à 0), contrairement à l'attente.
3. HTML depuis le cache : confirmée, plus gros gain. Précharge de navigation : sans effet lisible, le démarrage étant trop court ici pour qu'elle ait quelque chose à effacer.
4. Confirmée : les statiques en `no-cache` coûtent un aller-retour que le service worker supprime. De bons en-têtes le suppriment aussi.
