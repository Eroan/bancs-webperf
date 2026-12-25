# Protocole : quatre écarts d'IndexedDB entre moteurs, et ce que le profil du banc en montre

Questions :

1. Une transaction dont une requête échoue est-elle annulée en entier, avec et sans appel explicite à `commit()` ?
2. Un morceau de `Blob` (`slice()`) enregistré par un worker est-il relu tel quel ? Une copie par `arrayBuffer()`
   suffit-elle à l'éviter ?
3. Un curseur voit-il un enregistrement ajouté pendant le dernier pas, et répète-t-il un enregistrement réécrit ?
4. Ces résultats changent-ils entre un profil sur disque (`launchPersistentContext`) et un contexte ordinaire de
   Playwright (`newContext()`), qui se comporte comme une navigation privée ?

## Montage

`banc.mjs` sert une page et un worker en local, et joue chaque cas dans Chrome installé, Firefox et WebKit de
Playwright 1.65.0, sans fenêtre, sur profil neuf à chaque passage, puis dans un contexte ordinaire. Une base neuve par
cas. Réponse attendue sous 10 s, sinon « sans réponse ».

## Attendus

La colonne de référence est celle de la spécification IndexedDB. Les écarts attendus viennent des tickets et du relevé
de Nolan Lawson (dépôt `nolanlawson/indexeddb-proof`, commit ff36d18). Un banc de tri de la même page, passé avant
celui-ci, avait déjà donné ces résultats.

| Cas | Référence | Écart attendu |
|---|---|---|
| `doublon-puis-valide-commit` | abort [1] | Firefox : complete [1,2] (Mozilla 2108591) |
| `doublon-puis-valide-sans-commit` | abort [1] | aucun |
| `valide-puis-doublon-commit` | abort [1] | aucun |
| `morceau-de-blob` | 234 | WebKit : 0123456789 (WebKit 337402), sur profil disque |
| `morceau-copie` | 234 | aucun sur profil disque |
| `curseur-reecriture` | 1,2,3 | aucun sous macOS (WebKit 337283 : Linux seulement) |
| `curseur-ajout-en-fin` | 1,2,3,4,5 | Chrome : 1,2,3,4 (Chromium 599828640), sur profil disque |

Dans un contexte ordinaire de WebKit, le banc de tri avait vu les cas de `Blob` rester sans réponse : cause non
cherchée, relevé donné tel quel.

## Instruments

Valeurs relues dans la page : événement final de la transaction et clés présentes, taille et contenu du `Blob`, clés
parcourues. `synthese.py` sort en erreur sur un écart aux attendus, un passage manquant ou un relevé qui varie.

## Limites

- Le WebKit de Playwright n'est pas Safari publié, et le Firefox de Playwright n'est pas la dernière version publiée.
- macOS seulement.
- Aucune durée n'est publiée.

## Rejouer

```bash
npm i && npx playwright install firefox webkit && bash run.sh
```
