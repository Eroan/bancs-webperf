# Protocole : morceau JavaScript absent après un déploiement (Vite)

Question : quand un morceau chargé par `import()` répond 404, que voit la page dans chaque moteur (message, événement
`vite:preloadError`), le second `import()` réussit-il une fois le fichier rétabli, et un rechargement automatique
boucle-t-il ? `extrait.js` est le code publié au wiki, exécuté tel quel.

Le gestionnaire d'échec écrit dans la chaîne (`import().then(ok, ko)`) est mesuré à part : le premier essai a montré que la
construction le déplace à l'intérieur du préchargeur de Vite.

Construction Vite réelle, serveur local qui répond 404 au morceau (JavaScript ou CSS), `Cache-Control: no-store`.
Attendus : événement reçu dans les trois moteurs ; boucle sans borne quand le morceau est importé au démarrage ; deux
pages demandées avec la borne. Limites : 404 seulement, pas de panne réseau. Rejouer : `npm i && bash run.sh`.
