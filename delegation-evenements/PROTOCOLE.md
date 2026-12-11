# Protocole : délégation d'événements, ordre de propagation, annulation et entrées réelles

Écrit le 2026-12-11, avant la première série. Point de départ : un écouteur de clic délégué (fenêtre vidéo d'une
extension WordPress) qui doit laisser un script du thème annuler le clic, rendre au navigateur les clics avec
modificateur et le bouton du milieu, voir les liens ajoutés après le chargement, sans perdre la protection que lui
donnait `stopPropagation()` contre les écouteurs de `document`. Le choix de l'emplacement (`document`,
`document.documentElement`, conteneur) dépend de l'ordre dans lequel le navigateur appelle les écouteurs : ce banc
rejoue cet ordre et les cas limites d'un écouteur délégué, sur trois moteurs, en entrées réelles (souris et clavier
du protocole du pilote, `isTrusted` vrai), jamais par `dispatchEvent`.

## Question

Pour chaque cas ci-dessous, le moteur appelle-t-il les écouteurs, dans l'ordre et avec les propriétés que la
spécification DOM (algorithme *dispatch*, *inner invoke*) et HTML (comportement d'activation, contrôles désactivés)
décrivent ?

## Cas et attendus (écrits avant la série)

Page `www/page.html`, servie par `serveur.mjs` (Node, port choisi par le système, marqueur `/__banc`). Chaque cas
part d'un contexte de navigateur neuf, pose ses écouteurs, produit une entrée réelle, puis lit le journal de la page.

| Cas | Entrée | Attendu |
|---|---|---|
| `ordre-phases` | clic souris sur `#cible` ; écouteurs capture et remontée sur `window`, `document`, `html`, `body`, `#parent`, `#cible` (sur la cible, remontée inscrit avant capture) | `window-c document-c html-c body-c parent-c cible-c cible-b parent-b body-b html-b document-b window-b` : à la cible, la capture passe d'abord, quel que soit l'ordre d'inscription (DOM, *dispatch* : passe « capturing » puis passe « bubbling », chacune ne retenant que ses écouteurs) |
| `ordre-inscription` | clic sur `#cible` ; écouteur `document` (remontée) inscrit dans le `<head>` (A), puis, dans un script `defer`, un second sur `document` (B) et un sur `html` (H) | `H A B` : `html` avant `document` quel que soit le moment de l'inscription ; sur un même nœud, ordre d'inscription |
| `stop-html` | clic sur `#cible` ; `stopPropagation()` dans un écouteur de remontée sur `html` ; écouteurs capture et remontée sur `document`, remontée sur `window` | capture de `document` appelée, remontée de `document` et de `window` non appelées |
| `stop-immediat` | clic ; deux écouteurs de remontée sur `html`, le premier appelle `stopImmediatePropagation()` | second écouteur de `html` non appelé, `document` non appelé |
| `stop-simple-meme-noeud` | clic ; deux écouteurs de remontée sur `html`, le premier appelle `stopPropagation()` | second écouteur de `html` appelé (l'arrêt vaut pour les nœuds suivants), `document` non appelé |
| `ajout-pendant-envoi` | clic sur `#cible` ; l'écouteur de capture de `document` inscrit pendant l'envoi : un écouteur sur `#cible`, un second écouteur de capture sur `document`, un écouteur de remontée sur `document` | écouteur de `#cible` appelé ; second écouteur de capture de `document` non appelé (liste du nœud courant copiée avant l'appel) ; écouteur de remontée de `document` appelé (liste copiée de nouveau à la passe de remontée) |
| `annule-par-ancetre` | clic sur le lien `#lien` (`href="/autre"`) ; `preventDefault()` dans un écouteur de remontée sur `#parent` ; écouteur de remontée sur `html` qui lit `defaultPrevented` | `defaultPrevented` vrai sur `html` ; adresse de la page inchangée (pas de navigation) |
| `temoin-navigation` | même lien, sans aucun `preventDefault()` | la page navigue vers `/autre` (témoin positif du cas précédent) |
| `clic-milieu` | bouton du milieu sur `#lien` ; compteurs `click` et `auxclick` sur `document` (capture), `preventDefault()` sur `auxclick` | `auxclick` 1, `click` 0, `button` 1 |
| `clic-ctrl-meta` | clic avec Ctrl (Meta sous macOS) sur `#lien` ; `preventDefault()` en capture sur `document` | `click` 1, `ctrlKey` ou `metaKey` vrai, `button` 0 |
| `clic-maj` | clic avec Maj sur `#lien` ; `preventDefault()` en capture | `click` 1, `shiftKey` vrai |
| `entree-lien` | focus sur `#lien` puis touche Entrée | `click` 1, `button` 0, `detail` 0, `isTrusted` vrai |
| `espace-lien` | focus sur `#lien` puis Espace | `click` 0 (Espace n'active pas un lien) |
| `bouton-desactive` | clic souris sur `<button disabled id="off">` ; compteur `click` en capture sur `document` | `click` 0 (HTML : un contrôle désactivé ne reçoit pas les clics de l'utilisateur) |
| `span-bouton-desactive` | clic souris sur un `<span>` dans `<button disabled>` | non tranché par la spécification : constaté et imprimé, sans attendu |
| `focus-ne-remonte-pas` | clic souris dans `<input id="champ">` ; `focus` et `focusin` en remontée sur `document` (cible journalisée), `focus` en capture sur `document` | aucun `focus` du champ en remontée, `focusin` du champ 1, `focus` du champ en capture 1 |
| `erreur-image` | page chargée avec `<img src="/absente.png">` (404) ; `error` en remontée et en capture sur `document`, inscrits dans le `<head>` | remontée 0, capture 1 |
| `shadow-ouvert` | clic sur un bouton dans une racine fantôme ouverte ; écouteur sur `document` | `target` = hôte, `composedPath()[0]` = bouton interne |
| `shadow-ferme` | même chose dans une racine fermée | `target` = hôte, `composedPath()[0]` = hôte |
| `lien-svg` | clic sur un `<rect>` dans `<svg><a href="/svg">` ; écouteur sur `document` qui `preventDefault()` | `closest('a[href]')` trouve le lien SVG, `typeof lien.href` = `object` (SVGAnimatedString), `new URL(lien.href)` lève, `getAttribute('href')` = `/svg` |
| `lien-ajoute` | clic sur un lien inséré par script après `load` ; écouteur délégué sur `html` posé au chargement | écouteur délégué appelé, `closest` trouve le lien inséré |

## Mesure

Playwright 1.65.0 : Chrome stable installé (`channel: 'chrome'`), Firefox et WebKit de Playwright, sans affichage
(une fenêtre prend le premier plan et casse la série au premier clic de l'utilisateur), contexte neuf par cas et par
passage, aucun bridage. Souris : `page.mouse.click` au centre de l'élément ; clavier : `page.keyboard.press`. Les
écouteurs journalisent dans `window.__j`, lu après l'entrée (attente de 150 ms, puis lecture). Version de chaque moteur
lue par le pilote et écrite avec les résultats.

**10 passages par cas et par moteur**, cas alternés (départ décalé à chaque passage) ; chaque résultat s'écrit en
décompte (« 10/10 conformes »). Un écart à l'attendu sur un passage est imprimé tel quel, jamais remplacé.

## Contrôles

- **Témoin du banc** : `/__banc` répond le nom du banc avant toute mesure.
- **Témoin d'entrée** : dans chaque cas, au moins un écouteur ou compteur témoin doit voir l'entrée (`mousedown`,
  `keydown` ou `focus` selon le cas) ; sinon le passage est « entrée non reçue », compté à part.
- **Témoin positif de navigation** : `temoin-navigation` doit naviguer, sinon `annule-par-ancetre` ne prouve rien.
- **Versions** : version lancée de chaque moteur imprimée.

## Limites connues

- Entrées du pilote : réelles pour le moteur (`isTrusted`), mais sans geste tactile ni lecteur d'écran.
- WebKit de Playwright n'est pas Safari ; un écart propre à WebKit se lit dans le code de WebKit avant d'être écrit
  comme comportement de Safari.
- Les modificateurs empêchés par `preventDefault()` : le banc ne vérifie pas l'ouverture effective d'un onglet.

## Révisions après le pilote (2026-12-11, un passage par moteur, `brut/pilote-p1.json`, avant la série)

- `focus-ne-remonte-pas` : sous Firefox, l'écouteur `focus` en remontée sur `document` a reçu un `focus` sans que
  le journal dise de quelle cible. Le document qui reçoit le focus est lui-même cible d'un `focus`, que l'écouteur
  voit en phase « à la cible ». Le journal porte désormais la cible ; l'attendu vise le `focus` **du champ**.
- `entree-lien` : Firefox 159 donne `detail` 1 au `click` produit par Entrée, Chrome 159 et WebKit 27.2 donnent 0.
  Attendu inchangé (0, d'après la description de `detail` pour une activation sans pointeur) ; l'écart se compte.
- Garde « machine au repos » : sans objet, le banc ne chronomètre rien (ordre, compteurs, propriétés).
- Témoin d'entrée : sur `<button disabled>` (et sur un `<span>` qu'il contient), `mousedown` n'a atteint `window` dans
  aucun moteur ; le témoin accepte désormais `pointerdown` (ajouté en capture sur `window`), et la synthèse imprime,
  sans attendu, la réception de `pointerdown` et de `mousedown` dans ces deux cas.

## Lecture des écarts (après la série `serie-p10`)

- `entree-lien`, Firefox 159 : `detail` 1 aux 10 passages. Le code le porte : sur `keypress` Entrée, un lien appelle
  `Element::DispatchClickEvent`, qui part d'un nombre de clics de 1 (`uint32_t clickCount = 1;`, repris seulement d'un
  événement souris source) ; `dom/base/Element.cpp`, étiquette `FIREFOX_159_0_RELEASE` du dépôt `mozilla-firefox/firefox`,
  lu le 2026-12-11. L'écart vient du moteur, pas du banc : `detail === 0` ne reconnaît pas une activation au clavier
  dans tous les moteurs.
