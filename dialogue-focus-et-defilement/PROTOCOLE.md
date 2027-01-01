# Protocole : retour du focus et défilement de la page sous un `<dialog>` modal, trois moteurs

Écrit le 2027-01-02, avant la série.

## Questions

1. À la fermeture d'un dialogue ouvert par `showModal()`, le navigateur rend-il le focus au bouton d'ouverture, selon que ce
   bouton a été cliqué à la souris ou activé au clavier ?
2. `html:has(dialog:modal) { overflow: hidden }` bloque-t-il le défilement de la page, à la molette et au clavier ?

## Montage

- Chrome installé, Firefox et WebKit de Playwright, sans fenêtre, page de 4 000 px de haut, fenêtre de 1 000 × 800.
- Ouverture par clic puis par Entrée ; fermeture par Échap puis par le bouton Fermer (même mode que l'ouverture).
  Relevé : `document.activeElement` 150 ms après la fermeture. Variante : à l'événement `close`, le script rend lui-même
  le focus au bouton.
- Défilement : dialogue ouvert, molette de 600 px sur le voile, puis Page suivante ; relevé de `scrollY`. Témoin sans règle CSS.

## Attendus

| Cas | Chrome | Firefox | WebKit |
|---|---|---|---|
| ouverture au clavier | bouton | bouton | bouton |
| ouverture au clic | bouton | bouton | `body` (un bouton n'y prend pas le focus au clic) |
| clic, focus rendu par le script | bouton | bouton | bouton |
| défilement, témoin | la page défile | la page défile | la page défile |
| défilement, règle `:has()` | 0 | 0 | 0 |

## Limites

Firefox et WebKit de Playwright ne sont pas Firefox et Safari installés ; le geste tactile n'est pas joué.
