# Protocole : mondes d'exécution d'un script d'initialisation posé par le protocole DevTools

Questions :

1. Un script posé par `Page.addScriptToEvaluateOnNewDocument` s'exécute-t-il dans le monde de la page ou dans un
   monde isolé, avec et sans `worldName` ? S'exécute-t-il quand `Page.enable` n'a pas été envoyé sur la session ?
2. Depuis le monde isolé, une balise `<script>` injectée dans le DOM s'exécute-t-elle dans le monde principal, et
   avant le premier script de la page ? Selon que l'attente de `<html>` passe par un `MutationObserver` ou un
   `setTimeout`.
3. Une redéfinition de `CSSStyleDeclaration.prototype.paddingTop` agit-elle sur le code de la page, depuis chaque
   monde ?
4. Sur une page à CSP stricte (`script-src` à nonce, `style-src 'self'`) : script et style injectés, effet de
   `Page.setBypassCSP`, feuille construite (`adoptedStyleSheets`).

## Montage

`banc.mjs` sert une page dont le premier script en ligne note ce qu'il lit sur `window`, et dont un second écrit
`padding-top: 50px` sur `body`. Chrome stable installé, par Playwright 1.65.0, sans fenêtre. Chaque cas ouvre un
contexte neuf et une session CDP à part (`newCDPSession`), sur laquelle `Page.enable` n'est envoyé que si le cas le
demande ; le script d'initialisation est posé avant la navigation.

## Instruments

Valeurs relues dans le monde de la page après chargement : `typeof` de la variable posée, compteur lu par le premier
script de la page puis après chargement, `padding-top` calculé, couleurs calculées du texte et du contour. Témoin :
sans script, `undefined` et `50px`. `synthese.py` sort en erreur si le témoin échoue ou si un relevé varie.

## Limites

- Chrome seulement, et l'appel CDP direct : ce que font Puppeteer ou un serveur MCP par-dessus n'est pas exercé ici.
- La session CDP à part est celle de Playwright ; le pilote envoie de son côté ses propres commandes sur sa session.
- Aucune durée n'est mesurée.

## Rejouer

```bash
npm i && bash run.sh
```
