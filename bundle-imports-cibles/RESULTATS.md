# Résultats : poids livré selon l'import, le découpage et la cible

Relevé du 2026-12-22, Node v26.13.0 ; vite 8.4.5, webpack 5.114.2, lodash 4.18.1, lodash-es 4.18.1, moment 2.31.0, dayjs 1.11.23, core-js 3.52.0, @babel/core 8.1.9, babel-plugin-polyfill-corejs3 1.0.0, browserslist 4.30.0. Octets, gzip niveau 9 ; builds de production, déterministes.

## Façon d'importer

| Import | Vite : brut | Vite : gzip | webpack : brut | webpack : gzip |
|---|---|---|---|---|
| `import _ from 'lodash'` | 70 287 | 24 933 | 72 367 | 24 863 |
| `import { debounce } from 'lodash'` | 69 796 | 24 726 | 72 129 | 24 747 |
| `import debounce from 'lodash/debounce'` | 3 274 | 1 406 | 3 187 | 1 398 |
| `import { debounce } from 'lodash-es'` | 2 172 | 1 046 | 2 427 | 1 108 |
| `import moment from 'moment'` | 61 694 | 19 516 | 310 405 | 77 352 |
| `import dayjs from 'dayjs'` | 7 752 | 3 336 | 7 416 | 3 127 |
| `import moment from 'moment'`, `ContextReplacementPlugin(/moment[/\\]locale$/, /fr/)` |  |  | 66 533 | 20 419 |

## Moment.js importé au démarrage ou au clic

| Import | Outil | Fichiers (gzip) |
|---|---|---|
| statique | vite | 19 534 |
| statique | webpack | 77 368 |
| dynamique | vite | 1 013 ; 19 514 |
| dynamique | webpack | 1 571 ; 1 627 ; 75 484 |

## Cible des navigateurs (preset-env et `babel-plugin-polyfill-corejs3` en `usage-global`, webpack), même code source de 12 lignes

| Requête Browserslist | Modules core-js ajoutés | Brut | Gzip |
|---|---|---|---|
| `> 0.5%, last 2 versions, ie 11` | 35 | 78 143 | 28 385 |
| `defaults` | 6 | 23 625 | 8 728 |
| `baseline widely available` | 6 | 23 625 | 8 728 |
| `sans Babel ni polyfill` | 0 | 365 | 261 |

Modules ajoutés pour `baseline widely available` : `es.iterator.constructor`, `es.iterator.flat-map`, `es.iterator.for-each`, `es.map.get-or-insert`, `es.map.get-or-insert-computed`, `es.object.from-entries`.
