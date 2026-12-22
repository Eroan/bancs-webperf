# Protocole : accordéon en `<details>` et menu mobile en `popover`, dans trois moteurs

## Questions

1. Un accordéon en `<details name>` s'ouvre-t-il seul par une ancre ou un fragment de texte ? Que fait la page quand l'ouverture d'une question referme la précédente ? Que voit un lecteur d'écran d'un titre placé dans `<summary>` ? Les réponses repliées sortent-elles à l'impression ?
2. Une seule `<nav popover>` peut-elle servir de tiroir sous 64rem et de menu visible au-dessus ? Où va le focus, que fait Échap, la page dessous reste-t-elle atteignable au clavier et défilable ?

## Méthode

- Deux pages locales (`www/`), servies sur `127.0.0.1`, sans dépendance. Chrome stable installé, Firefox et WebKit de Playwright 1.65.0, sans fenêtre.
- Le clavier et la souris sont ceux du pilote. Sous WebKit la touche de parcours est `Alt+Tab` (réglage par défaut de Safari sous macOS).
- L'arbre d'accessibilité se lit par `Accessibility.getFullAXTree`, l'impression par `page.pdf()` puis `pdftotext` : Chrome seulement.
- Aucune durée n'est mesurée : la charge de la machine ne change pas le résultat.

## Témoins

- Un clic ouvre la question 1.
- Une ancre vers un contenu en `hidden` simple ne le révèle pas.
- Le menu s'ouvre au clavier.

`synthese.py` sort en erreur si l'un d'eux échoue.

## Limites

La recherche intégrée du navigateur (Ctrl+F) ne se pilote pas ; le fragment de texte (`#:~:text=`) emprunte le même mécanisme de révélation, sans prouver son comportement. Aucun lecteur d'écran n'a été lancé.
