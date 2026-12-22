# Résultats : défauts plantés relevés par trois outils

Série : `serie-2026-12-22T12-48.json`. chrome 159.0.8154.113, axe-core 4.14.1, pa11y 10.0.0, lighthouse 13.9.1, axe-core de Lighthouse 4.14.1.

Score d'accessibilité de Lighthouse sur la page : 52.

| Défaut planté | axe-core | HTML_CodeSniffer (Pa11y) | Lighthouse |
|---|---|---|---|
| Langue de la page absente | oui (`html-has-lang`) | oui (`3.3_1_1.H57.2`) | oui (`html-has-lang`) |
| Niveau de titre sauté (h1 puis h4) | oui (`heading-order`) | à vérifier (`1.1_3_1_A.G141`) | oui (`heading-order`) |
| Titre visuel sans balise de titre | non | non | non |
| Image sans attribut alt | oui (`image-alt`) | oui (`1.1_1_1.H37`) | oui (`image-alt`) |
| alt égal au nom du fichier | non | non | non |
| alt qui décrit autre chose que l'image | non | non | non |
| Texte gris #999 sur blanc | oui (`color-contrast`) | oui (`1.1_4_3.G18.Fail`) | oui (`color-contrast`) |
| Icône d'un bouton à 1,6:1 | non | non | non |
| Contour de champ à 1,4:1 | non | non | non |
| Bouton à icône sans nom | oui (`button-name`) | oui (`4.4_1_2.H91.Button.Name`) | oui (`button-name`) |
| Lien sans texte | oui (`link-name`) | oui (`4.4_1_2.H91.A.NoContent`) | oui (`link-name`) |
| Lien « Cliquez ici » | non | non | non |
| Lien dans un texte distingué par la seule couleur | oui (`link-in-text-block`) | à vérifier (`1.1_4_3_F24.F24.FGColour`) | oui (`link-in-text-block`) |
| div cliquable, hors du clavier | non | à vérifier (`2.2_1_1.G90`) | non |
| Champ sans étiquette | oui (`label`) | oui (`4.4_1_2.H91.InputText.Name`, `1.1_3_1.F68`) | oui (`label`) |
| Champ étiqueté par son seul placeholder | non | oui (`4.4_1_2.H91.InputEmail.Name`) | non |
| Message d'erreur non relié au champ | non | non | non |
| tabindex positif | oui (`tabindex`) | non | oui (`tabindex`) |
| Lien focalisable sous aria-hidden | oui (`aria-hidden-focus`) | non | oui (`aria-hidden-focus`) |
| Rôle ARIA mal écrit | oui (`aria-roles`) | non | oui (`aria-roles`) |
| Tableau de données sans en-têtes | non | non | non |
| iframe sans title | oui (`frame-title`) | oui (`2.2_4_1.H64.1`) | oui (`frame-title`) |
| id en double | non | oui (`4.4_1_1.F77`) | non |
| Tiroir hors écran dont les liens gardent le focus | non | à vérifier (`1.1_4_10.C32,C31,C33,C38,SCR34,G206`) | non |
| Contour de focus supprimé (outline: none) | non | non | non |
| Pas de lien d'évitement | non | non | non |

## Comptes

- Défauts plantés : 26.
- axe : 12 relevés en erreur sur 26.
- htmlcs : 9 relevés en erreur sur 26.
- lighthouse : 12 relevés en erreur sur 26.
- Les trois réunis : 14 sur 26. Aucun ne relève en erreur : Titre visuel sans balise de titre, alt égal au nom du fichier, alt qui décrit autre chose que l'image, Icône d'un bouton à 1,6:1, Contour de champ à 1,4:1, Lien « Cliquez ici », div cliquable, hors du clavier, Message d'erreur non relié au champ, Tableau de données sans en-têtes, Tiroir hors écran dont les liens gardent le focus, Contour de focus supprimé (outline: none), Pas de lien d'évitement.

## Signalements hors des défauts plantés

- axe : aucun.
- axe_a_verifier : aucun.
- htmlcs : 3.3_2_2.H32.2 @ html > body > main > form.
- htmlcs_avertissement : 1.1_4_3_F24.F24.FGColour @ html > body > main > form > span.
- lighthouse : aucun.

## Sortie de `plan-de-page.js` sur la même page

```
titre : Page d'essai
langue : (absente)
h1 : 1
main visibles : 1
nav sans nom : 0 sur 2
h1 Boutique
      h4 Sélection  <- saut de niveau
```
