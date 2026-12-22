# Résultats : bouton de partage natif, copie et repli

Série : `serie-2026-12-22T17-48.json`. axe-core 4.14.1. chrome 159.0.8154.113, firefox 159.0, webkit 27.2.

`natif`, `copier`, `champ` : le bouton ou le champ est visible. `selection` : texte sélectionné dans le champ. `sans_geste` : `share()` appelé au chargement ; `geste_perime` : 8 secondes après le clic.

| Relevé | chrome | firefox | webkit |
|---|---|---|---|
| sans_doublure | share oui, canShare oui, securise oui, natif oui, copier oui, champ non, message vide, selection vide, erreurs `0` | share non, canShare non, securise oui, natif non, copier oui, champ non, message vide, selection vide, erreurs `0` | share oui, canShare oui, securise oui, natif oui, copier oui, champ non, message vide, selection vide, erreurs `0` |
| sans_geste | `NotAllowedError` | `absent` | `NotAllowedError` |
| geste_perime | `NotAllowedError` | `absent` | `NotAllowedError` |
| axe | aucun | aucun | aucun |
| partage_accepte | natif oui, copier oui, champ non, message vide, selection vide, recu title `Titre de l'article`, url `https://exemple.com/article/`, erreurs `0` | natif oui, copier oui, champ non, message vide, selection vide, recu title `Titre de l'article`, url `https://exemple.com/article/`, erreurs `0` | natif oui, copier oui, champ non, message vide, selection vide, recu title `Titre de l'article`, url `https://exemple.com/article/`, erreurs `0` |
| partage_annule | natif oui, copier oui, champ non, message vide, selection vide, recu title `Titre de l'article`, url `https://exemple.com/article/`, erreurs `0` | natif oui, copier oui, champ non, message vide, selection vide, recu title `Titre de l'article`, url `https://exemple.com/article/`, erreurs `0` | natif oui, copier oui, champ non, message vide, selection vide, recu title `Titre de l'article`, url `https://exemple.com/article/`, erreurs `0` |
| partage_deja_ouvert | natif oui, copier oui, champ non, message vide, selection vide, recu title `Titre de l'article`, url `https://exemple.com/article/`, erreurs `0` | natif oui, copier oui, champ non, message vide, selection vide, recu title `Titre de l'article`, url `https://exemple.com/article/`, erreurs `0` | natif oui, copier oui, champ non, message vide, selection vide, recu title `Titre de l'article`, url `https://exemple.com/article/`, erreurs `0` |
| partage_refuse | natif oui, copier oui, champ oui, message `Copiez l’adresse affichée.`, selection `https://exemple.com/article/`, recu title `Titre de l'article`, url `https://exemple.com/article/`, erreurs `0` | natif oui, copier oui, champ oui, message `Copiez l’adresse affichée.`, selection `https://exemple.com/article/`, recu title `Titre de l'article`, url `https://exemple.com/article/`, erreurs `0` | natif oui, copier oui, champ oui, message `Copiez l’adresse affichée.`, selection `https://exemple.com/article/`, recu title `Titre de l'article`, url `https://exemple.com/article/`, erreurs `0` |
| copie_acceptee | natif oui, copier oui, champ non, message `Lien copié.`, selection vide, copie `https://exemple.com/article/`, erreurs `0` | natif non, copier oui, champ non, message `Lien copié.`, selection vide, copie `https://exemple.com/article/`, erreurs `0` | natif oui, copier oui, champ non, message `Lien copié.`, selection vide, copie `https://exemple.com/article/`, erreurs `0` |
| copie_refusee | natif oui, copier oui, champ oui, message `Copiez l’adresse affichée.`, selection `https://exemple.com/article/`, copie vide, erreurs `0` | natif non, copier oui, champ oui, message `Copiez l’adresse affichée.`, selection `https://exemple.com/article/`, copie vide, erreurs `0` | natif oui, copier oui, champ oui, message `Copiez l’adresse affichée.`, selection `https://exemple.com/article/`, copie vide, erreurs `0` |
| page_http | securise non, presse_papiers non, natif non, copier oui, champ oui, message `Copiez l’adresse affichée.`, selection `https://exemple.com/article/`, erreurs `0` | securise non, presse_papiers non, natif non, copier oui, champ oui, message `Copiez l’adresse affichée.`, selection `https://exemple.com/article/`, erreurs `0` | securise non, presse_papiers non, natif non, copier oui, champ oui, message `Copiez l’adresse affichée.`, selection `https://exemple.com/article/`, erreurs `0` |
| sans_javascript | liens `3`, boutons `0` | liens `3`, boutons `0` | liens `3`, boutons `0` |
| iframe_sans_allow | non | `absent` | non |
| iframe_avec_allow | oui | `absent` | oui |
| en_tete_ferme | non | `absent` | oui |
