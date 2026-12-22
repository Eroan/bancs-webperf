# Résultats : focus et son d'une iframe tierce

Série : `serie-2026-12-22T20-03.json` (2026-12-22), 3 passages par cas, verdicts identiques d'un passage à l'autre. Chrome 159.0.8154.113, Firefox 159.0, WebKit 27.2 (Firefox et WebKit de Playwright 1.65.0).

## Où arrive le texte tapé après la tentative du widget

| Cas | Chrome | Firefox | WebKit |
|---|---|---|---|
| sans règle | champ du widget | champ du widget | champ du widget |
| allow 'none' | champ de la page | champ du widget | champ du widget |
| en-tête (self), autre site | champ de la page | champ du widget | champ du widget |
| en-tête (self), même origine | champ du widget | champ du widget | champ du widget |
| allow 'none', même origine | champ de la page | champ du widget | champ du widget |
| en-tête (self + widget) | champ du widget | champ du widget | champ du widget |
| window.focus(), sans règle | cadre du widget, aucun champ | cadre du widget, aucun champ | champ de la page |
| window.focus(), allow 'none' | champ de la page | cadre du widget, aucun champ | champ de la page |
| showModal(), sans règle | champ du widget, boîte ouverte | champ du widget, boîte ouverte | champ du widget, boîte ouverte |
| showModal(), allow 'none' | champ de la page, boîte ouverte | champ du widget, boîte ouverte | champ du widget, boîte ouverte |
| allow posé après le chargement | champ du widget | champ du widget | champ du widget |
| extrait qui-prend-le-focus.js, sans règle | champ du widget, console : adresse du widget | champ du widget, console : adresse du widget | champ du widget, console : adresse du widget |
| clic dans le widget puis déplacement | champ du widget | champ du widget | champ du widget |
| tabulation vers le widget | champ du widget | champ du widget | aucun champ |
| bouton de la page, sans iframe.focus() | aucun champ | champ du widget | champ du widget |
| bouton de la page, avec iframe.focus() | champ du widget | champ du widget | champ du widget |
| bouton de la page, sans règle ni iframe.focus() | champ du widget | champ du widget | champ du widget |
| widget injecté sans iframe, en-tête (self) | champ du widget | champ du widget | champ du widget |
| iframe sans src écrite par la page, en-tête (self) | champ du widget | champ du widget | champ du widget |

## Lecture une fois l'iframe cachée

| Cas | Chrome | Firefox | WebKit |
|---|---|---|---|
| sans règle, display: none | continue | continue | continue |
| sans règle, visibility: hidden | continue | continue | continue |
| display: none sur l'iframe | arrêté ; `play()` : `NotAllowedError` ; reste en pause une fois réaffiché, repart au clic ; script actif | continue | continue |
| display: none sur le conteneur | arrêté ; `play()` : `NotAllowedError` ; reste en pause une fois réaffiché, repart au clic ; script actif | continue | continue |
| visibility: hidden | arrêté ; `play()` : `NotAllowedError` ; reste en pause une fois réaffiché, repart au clic ; script actif | continue | continue |
| largeur 0 | arrêté ; `play()` : `NotAllowedError` ; reste en pause une fois réaffiché, repart au clic ; script actif | continue | continue |
| hauteur 0 | arrêté ; `play()` : `NotAllowedError` ; reste en pause une fois réaffiché, repart au clic ; script actif | continue | continue |
| panneau glissé hors écran, visibility: hidden sur le conteneur | arrêté ; `play()` : `NotAllowedError` ; reste en pause une fois réaffiché, repart au clic ; script actif | continue | continue |
| panneau glissé hors écran seul | continue | continue | continue |
| opacity: 0 | continue | continue | continue |
| left: -9999px | continue | continue | continue |
| hors de l'écran par défilement | continue | continue | continue |
| content-visibility: hidden | continue | continue | continue |
| dialog fermé | arrêté ; `play()` : `NotAllowedError` ; reste en pause une fois réaffiché, repart au clic ; script actif | continue | continue |
| details fermé | continue | continue | continue |
| Web Audio, sans règle | continue | continue | continue |
| Web Audio | arrêté ; contexte `interrupted` ; reprend seul une fois réaffiché ; script actif | continue | continue |
| vidéo sans son | arrêté ; `play()` : `NotAllowedError` ; reste en pause une fois réaffiché, repart au clic ; script actif | continue | continue |
| en-tête (self), autre site | arrêté ; `play()` : `NotAllowedError` ; reste en pause une fois réaffiché, repart au clic ; script actif | continue | continue |
| en-tête (self), même origine | continue | continue | continue |

## Extrait de contrôle (Chrome)

| Cas | Rendu |
|---|---|
| sans règle | `[["http://localhost/widget","focus-without-user-activation : permis","media-playback-while-not-visible : permis"]]` |
| allow 'none' | `[["http://localhost/widget","focus-without-user-activation : bloqué","media-playback-while-not-visible : bloqué"]]` |
| en-tête (self) | `[["http://localhost/widget","focus-without-user-activation : bloqué","media-playback-while-not-visible : bloqué"]]` |
| valeur agence et les deux règles | `[["http://localhost/widget","focus-without-user-activation : bloqué","media-playback-while-not-visible : bloqué"]]` |

## Messages de console

- chrome : Permissions policy violation: focus-without-user-activation is not allowed in this document.
- firefox : [JavaScript Warning: "Permissions Policy: Skipping unsupported feature name “focus-without-user-activation”."
- firefox : [JavaScript Warning: "Permissions Policy: Skipping unsupported feature name “media-playback-while-not-visible”."

## Compteur du widget immobile pendant 700 ms, lecture en cours

- panneau glissé hors écran seul, webkit : 1 passage(s) sur 3
- left: -9999px, webkit : 1 passage(s) sur 3
- details fermé, webkit : 2 passage(s) sur 3
