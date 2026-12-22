# Résultats : morceau absent après un déploiement (Vite)

Série du 2026-12-22, Vite 8.4.5, 5 passages par cas ; chrome 159.0.8154.113, firefox 159.0, webkit 27.2.

## chrome

- JavaScript du morceau en 404 : `rejet TypeError : Failed to fetch dynamically imported module: <URL>` 5/5
- événement `vite:preloadError` reçu : 5/5, charge utile `TypeError: Failed to fetch dynamically imported module: <URL>` 5/5
- second `import()` dans la même page, fichier rétabli : `panier ouvert` 5/5
- CSS du morceau en 404 : `rejet Error : Unable to preload CSS for <URL>` 5/5, événement reçu 5/5
- écriture chaînée `import().then(ok, ko)`, JavaScript en 404 : `repli local TypeError` 5/5, événement reçu 0/5 ; CSS en 404 : `rejet non traité Error` 5/5, événement reçu 5/5
- `preventDefault()` seul : l'import rend `module undefined` 5/5
- rechargement sans borne, morceau importé au démarrage : pages demandées en 3 s, 498 au moins, 555 au plus
- rechargement borné (`extrait.js`) : pages demandées `2` 5/5, puis `rejet TypeError : Failed to fetch dynamically imported module: <URL>` 5/5

## firefox

- JavaScript du morceau en 404 : `rejet TypeError : error loading dynamically imported module: <URL>` 5/5
- événement `vite:preloadError` reçu : 5/5, charge utile `TypeError: error loading dynamically imported module: <URL>` 5/5
- second `import()` dans la même page, fichier rétabli : `panier ouvert` 5/5
- CSS du morceau en 404 : `rejet Error : Unable to preload CSS for <URL>` 5/5, événement reçu 5/5
- écriture chaînée `import().then(ok, ko)`, JavaScript en 404 : `repli local TypeError` 5/5, événement reçu 0/5 ; CSS en 404 : `rejet non traité Error` 5/5, événement reçu 5/5
- `preventDefault()` seul : l'import rend `module undefined` 5/5
- rechargement sans borne, morceau importé au démarrage : pages demandées en 3 s, 342 au moins, 370 au plus
- rechargement borné (`extrait.js`) : pages demandées `2` 5/5, puis `rejet TypeError : error loading dynamically imported module: <URL>` 5/5

## webkit

- JavaScript du morceau en 404 : `rejet TypeError : Importing a module script failed.` 5/5
- événement `vite:preloadError` reçu : 5/5, charge utile `TypeError: Importing a module script failed.` 5/5
- second `import()` dans la même page, fichier rétabli : `panier ouvert` 5/5
- CSS du morceau en 404 : `rejet Error : Unable to preload CSS for <URL>` 5/5, événement reçu 5/5
- écriture chaînée `import().then(ok, ko)`, JavaScript en 404 : `repli local TypeError` 5/5, événement reçu 0/5 ; CSS en 404 : `rejet non traité Error` 5/5, événement reçu 5/5
- `preventDefault()` seul : l'import rend `module undefined` 5/5
- rechargement sans borne, morceau importé au démarrage : pages demandées en 3 s, 439 au moins, 536 au plus
- rechargement borné (`extrait.js`) : pages demandées `2` 5/5, puis `rejet TypeError : Importing a module script failed.` 5/5
