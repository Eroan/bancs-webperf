# Carte SVG cliquable : ce que le clavier et l'arbre d'accessibilité en gardent

Cinq façons d'écrire la même carte de quatre régions :

- `liens` : SVG en ligne, chaque région est un `<a href>` avec `aria-label`, `<svg>` sans rôle, dans un `<nav>` nommé (version publiée) ;
- `role-img` : la même, avec `role="img"` sur le `<svg>` ;
- `onclick` : des `<path>` avec un gestionnaire `onclick` ;
- `image` : le fichier SVG appelé par `<img>` ;
- `image-map` : `<img usemap>` et des `<area href>`.

Relevés dans Chromium, Firefox et WebKit : noms des liens vus par l'arbre d'accessibilité (`ariaSnapshot`), éléments atteints par Tab, violations axe-core, ordre des régions, contour de focus calculé.

Attendus écrits avant le passage : `liens` expose quatre liens nommés, tous atteints au clavier ; `role-img` les fait disparaître de l'arbre alors que Tab les atteint encore ; `onclick` et `image` n'exposent ni lien ni arrêt au clavier ; `image-map` se comporte comme `liens`, mais ses zones ne suivent pas une image redimensionnée. WebKit ne s'arrête sur les liens qu'avec Alt+Tab (réglage de Safari) : le relevé utilise Alt+Tab pour lui.

Taille des cibles : une région de 14 px de large est signalée par la règle `target-size` d'axe ; le lien de la liste sous la carte sert d'équivalent.

Le Firefox 1555 de Playwright 1.64.1 ne se lance pas sur le poste (« Could not find profile folder ») : la série utilise le 1572, désigné par `BANC_FIREFOX`.

Premier passage du 2026-12-22 : `ariaSnapshot` est calculé par Playwright, pas par le navigateur, et ignorait les zones d'une image map. L'arbre de Chromium est donc aussi lu par le protocole DevTools, et la taille des cibles relevée à 320 px.
