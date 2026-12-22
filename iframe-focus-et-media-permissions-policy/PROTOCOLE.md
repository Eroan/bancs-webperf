# Protocole : focus et son d'une iframe tierce, bloqués par Permissions-Policy

Banc fonctionnel, sans durée publiée. Deux règles : `focus-without-user-activation` (Chrome et Edge 158) et `media-playback-while-not-visible` (Chrome et Edge 155). Chrome installé, Firefox et WebKit de Playwright 1.65.0, tous sans fenêtre, contexte neuf par cas, trois passages. Page sur `127.0.0.1`, widget sur `localhost` (autre site), ports libres ; Chrome lancé avec `--site-per-process`.

Le widget est une page du banc : aucun widget réel n'est chargé. Son : un fichier WAV quasi muet produit par le serveur.

**Piège du pilote** : `evaluate()` de Playwright accorde une activation au cadre où il s'exécute. Rien n'est donc évalué dans le widget ; il agit sur message de la page ou sur un vrai clic, et rend son état par `postMessage`. Cas de même origine : l'activation de la page s'étend au cadre, la tentative part donc 6,5 s après la dernière frappe (l'activation dure environ 5 s).

Les fichiers de `pages/` sont les blocs publiés tels quels dans le wiki de l'agence.

## Attendus, écrits avant le premier passage

Focus. Le visiteur tape « abc » dans un champ de la page, le widget appelle `focus()` sur son propre champ, le visiteur tape « def ».

1. **Sans règle** (témoin) : « def » part dans le widget, trois moteurs.
2. **`allow` à `'none'`** : « def » reste dans la page sous Chrome ; part dans le widget sous Firefox et WebKit, qui ignorent la règle.
3. **En-tête `(self)`**, widget d'un autre site sans `allow` : bloqué sous Chrome. En-tête `(self)` et widget de même origine : non bloqué. En-tête `(self "origine du widget")` : non bloqué.
4. **`window.focus()`** : bloqué comme `element.focus()`.
5. **`showModal()`** dans le widget : la boîte s'ouvre, le focus reste dans la page.
6. **Clic du visiteur dans le widget**, puis déplacement du focus par le widget 6,5 s plus tard : permis.
7. **Tabulation** : le visiteur entre dans le widget malgré la règle.
8. **Bouton de la page qui ouvre le widget** par `postMessage` : focus du champ refusé au widget. Avec `iframe.focus()` avant le message (`pages/ouvrir-chat.html`) : permis.
9. **`allow` posé après le chargement** du cadre : sans effet.
10. **Widget injecté dans la page**, sans iframe, ou dans une iframe sans `src` écrite par le script de la page, avec l'en-tête `(self)` : non bloqué.

Son. Le visiteur lance la lecture par un clic dans le widget, la page cache l'iframe.

11. **Sans règle**, `display: none` (témoin) : la lecture continue, trois moteurs.
12. **`allow` à `'none'`**, `display: none` sur l'iframe ou sur son conteneur : `paused` vrai sous Chrome ; `play()` refusé tant que l'iframe est cachée ; le script du widget tourne toujours. Réaffichée : lecture toujours en pause, puis reprise par un clic.
13. **`visibility: hidden`, largeur 0, hauteur 0** : pause (documentation de Chrome).
14. **`opacity: 0`, `left: -9999px`, hors de l'écran par défilement** : la lecture continue.
15. **`<dialog>` fermé** : pause (la boîte passe en `display: none`). **`<details>` fermé, `content-visibility: hidden`** : relevé, sans attendu.
16. **Web Audio** : contexte `interrupted` une fois caché, `running` à nouveau une fois réaffiché.
17. **Vidéo sans son** (`muted`) : relevé, sans attendu.
18. **En-tête `(self)`**, widget d'un autre site sans `allow` : pause. Même origine : la lecture continue.
19. **Extrait `controle.js`** (ajouté avant la série) : « permis » sans règle, « bloqué » avec `allow` à `'none'` ou l'en-tête `(self)`, y compris ajouté à la valeur d'en-tête de l'agence.
20. **Extrait `qui-prend-le-focus.js`** (ajouté avant la seconde série) : la console donne l'adresse du widget, trois moteurs.
21. **Panneau glissé hors écran par `transform`** (ajouté avant la seconde série) : seul, la lecture continue ; avec `visibility: hidden` sur le conteneur, pause sous Chrome.

## Lecture des écarts, après la série

- **Relevé corrigé dans la synthèse** : la première synthèse signalait quatre cas variables sous WebKit, pour le seul compteur `script_tourne`. Le minuteur du widget y est parfois immobile pendant les 700 ms du relevé quand l'iframe est hors écran. La lecture, elle, continue à chaque passage. Ce compteur ne sert qu'à dire si le script tourne pendant une pause imposée, donc sous Chrome ; ailleurs il est listé à part dans `RESULTATS.md`. Cause non cherchée.
- **`window.focus()` sous WebKit** : le cadre ne prend pas le focus, règle ou non.
- **Tabulation sous WebKit** : le premier Tab ne mène pas au champ du widget (le bouton n'est pas atteint par défaut). Sans rapport avec la règle.
- **Premier essai à un passage, écarté** : le clic de lecture partait avant que le widget soit prêt, la lecture ne démarrait pas. Le banc exige désormais une lecture constatée avant de cacher l'iframe.

## Limites

Widget de banc, aucun éditeur réel essayé. Firefox 159 et WebKit 27.2 de Playwright, ni le Firefox publié ni Safari. Chrome de bureau seulement, fenêtre absente. `allow` non essayé sur des iframes imbriquées.
