# Résultats : délégation d'événements, ordre de propagation, annulation et entrées réelles

Série `serie-p10.json` du 2026-12-11 : 10 passages par cas et par moteur, Playwright 1.65.0, chrome 159.0.8154.58, firefox 159.0, webkit 27.2. Attendus : PROTOCOLE.md (écrits avant la série).

## Témoins

- OK : aucune erreur de page ni du banc
- OK : chaque entrée souris ou clavier visait l'élément attendu (élément sous le point, ou focus)
- OK : témoin d'entrée reçu dans chaque cas à entrée (pointerdown, mousedown ou keydown en capture sur window)
- OK : image absente en échec de chargement (complete, naturalWidth 0)
- OK : témoin positif de navigation : `temoin-navigation` navigue dans chaque passage
- OK : série complète : 630 mesures attendues

## Conformité aux attendus (conformes / passages)

| Cas | Attendu | chrome | firefox | webkit |
|---|---|---|---|---|
| `ordre-phases` | ordre capture, cible (capture puis remontée), remontée | 10/10 | 10/10 | 10/10 |
| `ordre-inscription` | `H A B` | 10/10 | 10/10 | 10/10 |
| `stop-html` | capture de `document` seule appelée hors `html` | 10/10 | 10/10 | 10/10 |
| `stop-immediat` | `html-1` seul | 10/10 | 10/10 | 10/10 |
| `stop-simple-meme-noeud` | `html-1 html-2`, pas `document` | 10/10 | 10/10 | 10/10 |
| `ajout-pendant-envoi` | `document-c ajoute-cible ajoute-document-b` | 10/10 | 10/10 | 10/10 |
| `annule-par-ancetre` | `defaultPrevented` vrai sur `html`, pas de navigation | 10/10 | 10/10 | 10/10 |
| `temoin-navigation` | navigation vers `/autre` | 10/10 | 10/10 | 10/10 |
| `clic-milieu` | `auxclick` 1 (bouton 1), `click` 0 | 10/10 | 10/10 | 10/10 |
| `clic-ctrl-meta` | `click` 1, `ctrlKey` ou `metaKey`, bouton 0 | 10/10 | 10/10 | 10/10 |
| `clic-maj` | `click` 1, `shiftKey` | 10/10 | 10/10 | 10/10 |
| `entree-lien` | `click` 1, bouton 0, `detail` 0, `isTrusted` | 10/10 | 0/10 | 10/10 |
| `espace-lien` | `click` 0 | 10/10 | 10/10 | 10/10 |
| `bouton-desactive` | `click` 0 | 10/10 | 10/10 | 10/10 |
| `span-bouton-desactive` | (sans attendu) | constaté : click=0 [] | constaté : click=0 [] | constaté : click=0 [] |
| `focus-ne-remonte-pas` | aucun `focus` du champ en remontée, `focusin` et `focus` en capture du champ | 10/10 | 10/10 | 10/10 |
| `erreur-image` | `error` en capture seulement | 10/10 | 10/10 | 10/10 |
| `shadow-ouvert` | `target` hôte, `composedPath()[0]` bouton interne | 10/10 | 10/10 | 10/10 |
| `shadow-ferme` | `target` et `composedPath()[0]` hôte | 10/10 | 10/10 | 10/10 |
| `lien-svg` | lien trouvé, `href` objet, `new URL` lève, attribut `/svg` | 10/10 | 10/10 | 10/10 |
| `lien-ajoute` | écouteur délégué appelé pour le lien inséré | 10/10 | 10/10 | 10/10 |

## Constats annexes (sans attendu)

- chrome `bouton-desactive` : pointerdown reçu 10/10, mousedown reçu 0/10
- chrome `span-bouton-desactive` : pointerdown reçu 10/10, mousedown reçu 0/10
- firefox `bouton-desactive` : pointerdown reçu 10/10, mousedown reçu 0/10
- firefox `span-bouton-desactive` : pointerdown reçu 10/10, mousedown reçu 0/10
- webkit `bouton-desactive` : pointerdown reçu 10/10, mousedown reçu 0/10
- webkit `span-bouton-desactive` : pointerdown reçu 10/10, mousedown reçu 0/10
- chrome `focus-ne-remonte-pas`, journal : `focus-c focusin-b:champ` 10/10
- firefox `focus-ne-remonte-pas`, journal : `focus-b:document focus-c focusin-b:champ` 10/10
- webkit `focus-ne-remonte-pas`, journal : `focus-c focusin-b:champ` 10/10

## Écarts à l'attendu, passage par passage

- firefox p1 `entree-lien` : click=1 detail=[1]
- firefox p2 `entree-lien` : click=1 detail=[1]
- firefox p3 `entree-lien` : click=1 detail=[1]
- firefox p4 `entree-lien` : click=1 detail=[1]
- firefox p5 `entree-lien` : click=1 detail=[1]
- firefox p6 `entree-lien` : click=1 detail=[1]
- firefox p7 `entree-lien` : click=1 detail=[1]
- firefox p8 `entree-lien` : click=1 detail=[1]
- firefox p9 `entree-lien` : click=1 detail=[1]
- firefox p10 `entree-lien` : click=1 detail=[1]
