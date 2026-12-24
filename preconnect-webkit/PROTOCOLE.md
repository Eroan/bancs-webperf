# WebKit : un `preconnect` juste devant le script du même tiers

Question : le retard relevé dans `head-ordre-capo-navigateurs` (0,8 s sous WebKit quand un `preconnect` précède un script synchrone du même tiers) tient-il au protocole du tiers ? Et le `preconnect` sert-il quand la requête vient plus tard ?

Client : WebKit de Playwright 1.65.0 sans fenêtre, contexte neuf, ordre tiré au sort, médianes. Réseau « lent » (1,6 Mbit/s, 150 ms). Tiers sur un autre port de la même adresse : en clair, en TLS HTTP/1.1, en TLS HTTP/2. Cas : sans indice, `preconnect`, `preconnect crossorigin` ; réponse immédiate ou après 600 ms ; puis script demandé 2,5 s après le `preconnect`.

Attentes : Un passage pilote a servi à régler le banc ; ces attentes ont été écrites avant la série, après la lecture du pilote.

1. Tiers en HTTP/1.1 : le `preconnect` collé au script le retarde ; en HTTP/2, aucun écart.
2. Script demandé plus tard : le `preconnect` épargne l'ouverture de la connexion.

Limites : WebKit de Playwright sous macOS, pas Safari ; certificat auto-signé accepté par le pilote ; adresse IP, sans résolution DNS ; un seul réseau.
