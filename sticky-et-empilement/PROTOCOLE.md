# Protocole : `position: sticky` qui ne colle pas, `z-index` sans effet

## Questions

1. Quelles déclarations d'un ancêtre ou de l'élément empêchent `position: sticky; top: 0` de coller ?
2. Quelles déclarations d'un parent enferment le `z-index` de son enfant (contexte d'empilement) ?
3. Un popover ouvert sort-il d'un parent isolé ?

## Méthode

- Un document par cas, écrit par `setContent`, fenêtre de 1 000 × 800 px. Chrome stable installé, Firefox et WebKit de Playwright 1.65.0, sans fenêtre.
- Collant : page de plus de 3 500 px, défilement de 600 px, position haute de l'élément lue après deux images. 0 px : il colle.
- Empilement : l'enfant en `z-index: 9999` est recouvert par un voisin en `z-index: 1` ; `elementFromPoint()` dit lequel est au-dessus.
- Aucune durée n'est mesurée.

## Témoins

- Sans déclaration sur l'ancêtre, l'élément colle ; sans déclaration sur le parent, l'enfant passe au-dessus.
- `isolation: isolate` enferme l'enfant dans chaque moteur.

`synthese.py` sort en erreur si l'un d'eux échoue.
