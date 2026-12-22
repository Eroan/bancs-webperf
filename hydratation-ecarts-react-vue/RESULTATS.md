# Résultats : écarts d'hydratation, React 19.3.1 et Vue 3.5.48

Relevé du 2026-12-22, Chromium 156.0.8078.4, processeur bridé 4×, liste de 1500 éléments, 15 passages en production, 1 en développement.

## Production

| Bibliothèque | Cas | Liste (1er nœud) | Élément en écart | Texte affiché | Classe | Erreur signalée | Console | Hydratation, médiane (min à max) | Bouton |
|---|---|---|---|---|---|---|---|---|---|
| react | temoin | gardé | gardé | fixe | - | aucune | rien | 133.0 ms (122.2 à 157.9) | 1 |
| react | texte | recréé | recréé | client | - | Minified React error #418; visit https://react.dev/errors/418?args[]=text&args[]= for the  | rien | 206.6 ms (187.6 à 217.7) | 1 |
| react | suspense | gardé | recréé | client | - | Minified React error #418; visit https://react.dev/errors/418?args[]=text&args[]= for the  | rien | 134.2 ms (125.8 à 138.5) | 1 |
| react | supprime | gardé | gardé | serveur | - | aucune | rien | 132.7 ms (121.2 à 148.2) | 1 |
| react | attribut | gardé | gardé | fixe | c-serveur | aucune | rien | 133.7 ms (121.0 à 143.5) | 1 |
| vue | temoin | gardé | gardé | fixe | - | aucune | rien | 17.7 ms (15.8 à 21.1) | 1 |
| vue | texte | gardé | gardé | client | - | aucune | Hydration completed but contains mismatches. | 30.0 ms (27.6 à 33.1) | 1 |
| vue | structure | gardé | recréé | client | - | aucune | Hydration completed but contains mismatches. | 32.1 ms (28.5 à 33.8) | 1 |
| vue | supprime | gardé | gardé | client | - | aucune | rien | 17.3 ms (16.3 à 20.5) | 1 |
| vue | attribut | gardé | gardé | fixe | c-serveur | aucune | rien | 18.0 ms (15.2 à 19.5) | 1 |

## Développement : premier message de console

- react, temoin : liste gardé, élément gardé, texte « fixe », classe «  » ; aucun message
- react, texte : liste recréé, élément recréé, texte « client », classe «  » ; aucun message
- react, suspense : liste gardé, élément recréé, texte « client », classe «  » ; aucun message
- react, supprime : liste gardé, élément gardé, texte « serveur », classe «  » ; aucun message
- react, attribut : liste gardé, élément gardé, texte « fixe », classe « c-serveur » ; `A tree hydrated but some attributes of the server rendered HTML didn't match the client properties. This won't be patched up. This can happen if a SSR-ed Client Component used:  - A server/client branch 'if (typeof windo`
- vue, temoin : liste gardé, élément gardé, texte « fixe », classe «  » ; aucun message
- vue, texte : liste gardé, élément gardé, texte « client », classe «  » ; `[Vue warn]: Hydration text content mismatch on JSHandle@node    - rendered on server: serveur   - expected on client: client    at <App>`
- vue, structure : liste gardé, élément recréé, texte « client », classe «  » ; `[Vue warn]: Hydration node mismatch: - rendered on server: JSHandle@node   - expected on client: section    at <App>`
- vue, supprime : liste gardé, élément gardé, texte « client », classe «  » ; aucun message
- vue, attribut : liste gardé, élément gardé, texte « fixe », classe « c-serveur » ; `[Vue warn]: Hydration class mismatch on JSHandle@node    - rendered on server: class="c-serveur"   - expected on client: class="c-client"   Note: this mismatch is check-only. The DOM will not be rectified in production d`
