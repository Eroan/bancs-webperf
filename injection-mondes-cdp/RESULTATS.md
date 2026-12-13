# Résultats : mondes d'exécution d'un script d'initialisation posé par le protocole DevTools

Série `serie-p3.json` du 2026-12-13, 3 passage(s), Chrome 159.0.8154.58 par Playwright 1.65.0.

Témoins : conformes. Chaque relevé est identique d'un passage à l'autre.

| Cas | `typeof` de la variable, lu par le premier script de la page | Compteur lu par le premier script de la page | Compteur après chargement | `padding-top` calculé après l'écriture de 50px par la page | Couleur du texte (style injecté : rgb(1, 2, 3)) | Couleur du contour (feuille construite : rgb(4, 5, 6)) |
|---|---|---|---|---|---|---|
| temoin sans script | undefined | None | None | 50px | rgb(0, 0, 0) | rgb(0, 0, 0) |
| variable posée, sans worldName | number | None | None | 50px | rgb(0, 0, 0) | rgb(0, 0, 0) |
| variable posée, worldName | undefined | None | None | 50px | rgb(0, 0, 0) | rgb(0, 0, 0) |
| variable posée, sans worldName, sans Page.enable | undefined | None | None | 50px | rgb(0, 0, 0) | rgb(0, 0, 0) |
| variable posée, worldName, sans Page.enable | undefined | None | None | 50px | rgb(0, 0, 0) | rgb(0, 0, 0) |
| script injecté depuis le monde isolé, attente par MutationObserver | undefined | 1 | 1 | 50px | rgb(0, 0, 0) | rgb(0, 0, 0) |
| script injecté depuis le monde isolé, attente par setTimeout | undefined | None | 1 | 50px | rgb(0, 0, 0) | rgb(0, 0, 0) |
| prototype redéfini dans le monde isolé | undefined | None | None | 50px | rgb(0, 0, 0) | rgb(0, 0, 0) |
| prototype redéfini dans le monde principal | undefined | None | None | 0px | rgb(0, 0, 0) | rgb(0, 0, 0) |
| CSP stricte, script injecté | undefined | None | None | 50px | rgb(0, 0, 0) | rgb(0, 0, 0) |
| CSP stricte, script injecté, Page.setBypassCSP | undefined | 1 | 1 | 50px | rgb(0, 0, 0) | rgb(0, 0, 0) |
| CSP stricte, style injecté et feuille construite | undefined | None | None | 50px | rgb(0, 0, 0) | rgb(4, 5, 6) |
