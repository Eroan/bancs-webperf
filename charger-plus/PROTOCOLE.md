# « Charger plus » en amélioration d'une pagination, face au défilement infini

Liste paginée côté serveur (60 éléments, 12 par page). `charger-plus.js`, publié au wiki, transforme le lien « page suivante » en ajout sur place. `infini.html` : même liste chargée automatiquement par un `IntersectionObserver`, liste sans fin.

Attendus écrits avant le passage, dans Chromium, Firefox et WebKit :

1. sans JavaScript, le lien mène à `?page=2` ;
2. au clic : 24 éléments, focus sur le premier ajouté, adresse `?page=2`, annonce « 12 éléments ajoutés » dans la région d'état ;
3. à la dernière page, le lien disparaît et le focus n'est pas perdu ;
4. serveur en erreur 500 : le navigateur suit le lien normalement ;
5. double clic rapide : une seule requête, aucun doublon ;
6. rechargement à `?page=3` : la page 3 seule, avec un lien vers la page précédente ;
7. défilement infini : après dix appuis sur Fin, le pied de page n'est toujours pas atteint ; avec « charger plus », il l'est au premier ;
8. retour depuis une fiche produit : liste allongée et position retrouvées si la page sort du cache arrière (Chromium lancé avec ce cache), perdues sinon.

Le Firefox 1555 de Playwright 1.64.1 ne se lance pas sur le poste (« Could not find profile folder ») : la série utilise le 1572, désigné par `BANC_FIREFOX`.
