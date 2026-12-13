# Protocole : `@source` déclaré par une bibliothèque installée sous `node_modules` (Tailwind CSS 4)

Questions :

1. La détection automatique de Tailwind ignore-t-elle `node_modules` ?
2. Une feuille importée depuis `node_modules` qui déclare ses propres `@source` fait-elle générer les utilitaires de
   ses composants, utilisés ou non par le site ?
3. `@import "tailwindcss" source(none)` suivi de `@source` explicites retire-t-il ces sources déclarées par la
   bibliothèque ? Et `@source not "<dossier>"` ?

## Montage

`bibliotheque/` est une bibliothèque fictive : `index.css` (`@source './components'`) et un composant qui emploie
`rotate-[17deg]` et `bg-fuchsia-500`. `banc.py` la copie sous `projet/node_modules/bibliotheque-banc/`, seul endroit
où le projet la voit : laissée dans le dossier analysé, la détection automatique la lirait comme un fichier du site
(premier montage, témoin faux). Le site (`projet/src/page.html`) n'emploie que `underline`. Cinq feuilles d'entrée
sont compilées par la CLI depuis `projet/`.

## Instruments

Présence, dans le CSS produit, de `.underline` (témoin : doit sortir partout) et des deux utilitaires de la
bibliothèque (ne doivent pas sortir quand sa feuille n'est pas importée). `synthese.py` sort en erreur sinon.

## Limites

- CLI `@tailwindcss/cli` seule : les intégrations Vite et PostCSS, et le module Nuxt UI, ne sont pas exercés.
- Une bibliothèque fictive d'un composant ; le poids réel d'une bibliothèque n'est pas mesuré ici.

## Rejouer

```bash
npm i && bash run.sh
```
