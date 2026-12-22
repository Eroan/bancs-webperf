# Trier un journal d'accès pendant une attaque : les commandes retrouvent-elles ce qu'on y a mis ?

Journal nginx fabriqué (format `combined`, graine fixe) : une heure de trafic normal, environ 60 requêtes par minute venues de 900 adresses, et, de 14 h 20 à 14 h 30, environ 3 000 requêtes par minute sur `/?s=<aléatoire>` depuis 400 adresses réparties dans trois plages /24 et une plage IPv6 /48, avec le même agent.

Attendus, écrits avant le passage : `tri.sh`, publié au wiki, joué dans Debian (mawk) et dans un second conteneur avec gawk, donne la même sortie et désigne

1. les minutes 14:20 à 14:29 en tête ;
2. les trois plages /24 et la plage /48 en tête des réseaux, alors qu'aucune adresse seule ne dépasse 2 % du total ;
3. l'agent commun ;
4. le chemin `/` avec presque autant de chaînes de requête différentes que d'appels.

Second essai, sur nginx : une page mise en cache avec la chaîne de requête dans la clé reçoit 200 appels à paramètre aléatoire, puis la même avec une clé qui n'en garde pas : nombre d'appels qui atteignent l'application. Troisième : `limit_req` par adresse face à 200 appels venus d'une seule adresse, puis de 200 adresses.
