# Test de charge : modèle fermé contre modèle ouvert, et ce qu'une page en cache cache

Deux questions.

**A. Un blocage du serveur se voit-il ?** Serveur Node qui répond en 10 ms, puis se bloque 5 s au milieu d'un essai de 20 s (toute requête reçue pendant le blocage attend sa fin). Même essai lancé par `ab` et par k6 en modèle fermé (10 utilisateurs qui attendent leur réponse avant la requête suivante), puis par k6 en modèle ouvert (50 arrivées par seconde, quoi que fasse le serveur).

Attendus écrits avant le passage : pendant 5 s sur 20, un visiteur sur quatre subit le blocage. Le modèle ouvert donne donc environ 25 % de requêtes lentes et un p90 de plusieurs secondes ; le modèle fermé n'en compte que 10 sur plusieurs milliers et rend un p95 et un p99 proches de 10 ms.

**B. Que mesure un test sur l'accueil d'un WordPress en cache ?** WordPress 7.2 sous Apache, 2 processeurs, derrière nginx en `fastcgi_cache` équivalent (`proxy_cache`, clé avec la chaîne de requête). Débit d'arrivée croissant par paliers sur : la page en cache ; la même avec un paramètre aléatoire (`?v=…`) ; la recherche interne.

Attendus : la page en cache tient tous les paliers ; les deux autres décrochent (erreurs, `dropped_iterations` ou p95 au-dessus de 2 s) à un palier bien plus bas, et le processeur du conteneur PHP est au plafond.

Un seul passage par cas : ce sont des ordres de grandeur sur un poste, pas la capacité d'un serveur.
