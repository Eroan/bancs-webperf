# Résultats : tableaux, noms accessibles et chargements conditionnels

Série : `serie-2026-12-22T19-01.json` (2026-12-22). axe-core 4.14.1. Chrome 159.0.8154.113, Firefox 159.0, WebKit 27.2 (Firefox et WebKit de Playwright).

| Relevé | Chrome | Firefox | WebKit |
|---|---|---|---|
| image display_none_seul 375 | demandes : `1`, avant_la_fin_du_script : oui, boite : `0` | demandes : `1`, avant_la_fin_du_script : oui, boite : `0` | demandes : `1`, avant_la_fin_du_script : oui, boite : `0` |
| image display_none_seul 1280 | demandes : `1`, avant_la_fin_du_script : oui, boite : `400` | demandes : `1`, avant_la_fin_du_script : oui, boite : `400` | demandes : `1`, avant_la_fin_du_script : oui, boite : `400` |
| image lazy_et_display_none 375 | demandes : `0`, avant_la_fin_du_script : aucun, boite : `0` | demandes : `0`, avant_la_fin_du_script : aucun, boite : `0` | demandes : `0`, avant_la_fin_du_script : aucun, boite : `0` |
| image lazy_et_display_none 1280 | demandes : `1`, avant_la_fin_du_script : non, boite : `400` | demandes : `1`, avant_la_fin_du_script : non, boite : `400` | demandes : `1`, avant_la_fin_du_script : non, boite : `400` |
| image picture_source_vide 375 | demandes : `0`, avant_la_fin_du_script : aucun, boite : `0` | demandes : `0`, avant_la_fin_du_script : aucun, boite : `0` | demandes : `0`, avant_la_fin_du_script : aucun, boite : `0` |
| image picture_source_vide 1280 | demandes : `1`, avant_la_fin_du_script : oui, boite : `400` | demandes : `1`, avant_la_fin_du_script : oui, boite : `400` | demandes : `1`, avant_la_fin_du_script : oui, boite : `400` |
| importmap une_carte | a : `a`, b : `b`, message : non | a : `a`, b : `b`, message : non | a : `a`, b : `b`, message : non |
| importmap deux_cartes | a : `a`, b : `b`, message : non | a : `a`, b : `erreur`, message : oui | a : `a`, b : `b`, message : non |
| importmap meme_nom_deux_fois | a : `a`, b : `b`, message : oui | a : `a`, b : `b`, message : oui | a : `a`, b : `b`, message : oui |
| datalist sans_script | Nice : oui, Lyon : oui, vide : oui | Nice : oui, Lyon : oui, vide : oui | Nice : oui, Lyon : oui, vide : oui |
| datalist avec_script | Nice : non, Lyon : oui, vide : oui | Nice : non, Lyon : oui, vide : oui | Nice : non, Lyon : oui, vide : oui |
| until-found sans_regle | ecran : non, media_print : non, sans_javascript : non, dans_le_pdf : non | ecran : non, media_print : non, sans_javascript : non | ecran : non, media_print : non, sans_javascript : non |
| until-found avec_regle | ecran : non, media_print : oui, sans_javascript : oui, dans_le_pdf : oui | ecran : non, media_print : oui, sans_javascript : oui | ecran : non, media_print : oui, sans_javascript : oui |
| text-box | applique : oui, rogne : `38.7`, repli : `38.4` | applique : oui, rogne : `38.7`, repli : `38.4` | applique : oui, rogne : `38.6`, repli : `38.4` |
| :heading | non | non | oui |
| controle tableaux | titre : `Délais et prix de livraison en France, décembre 2026`, entetes : `6`, sansScope : `0`, fusionnees : `0`, affichage : `table` ; titre : `Ventes par branche`, entetes : `5`, sansScope : `0`, fusionnees : `0`, affichage : `table` ; titre : `(sans titre)`, entetes : `0`, sansScope : `0`, fusionnees : `0`, affichage : `table` ; titre : `(sans titre)`, entetes : `3`, sansScope : `2`, fusionnees : `0`, affichage : `table` ; titre : `Prix de livraison`, entetes : `3`, sansScope : `2`, fusionnees : `0`, affichage : `table` | titre : `Délais et prix de livraison en France, décembre 2026`, entetes : `6`, sansScope : `0`, fusionnees : `0`, affichage : `table` ; titre : `Ventes par branche`, entetes : `5`, sansScope : `0`, fusionnees : `0`, affichage : `table` ; titre : `(sans titre)`, entetes : `0`, sansScope : `0`, fusionnees : `0`, affichage : `table` ; titre : `(sans titre)`, entetes : `3`, sansScope : `2`, fusionnees : `0`, affichage : `table` ; titre : `Prix de livraison`, entetes : `3`, sansScope : `2`, fusionnees : `0`, affichage : `table` | titre : `Délais et prix de livraison en France, décembre 2026`, entetes : `6`, sansScope : `0`, fusionnees : `0`, affichage : `table` ; titre : `Ventes par branche`, entetes : `5`, sansScope : `0`, fusionnees : `0`, affichage : `table` ; titre : `(sans titre)`, entetes : `0`, sansScope : `0`, fusionnees : `0`, affichage : `table` ; titre : `(sans titre)`, entetes : `3`, sansScope : `2`, fusionnees : `0`, affichage : `table` ; titre : `Prix de livraison`, entetes : `3`, sansScope : `2`, fusionnees : `0`, affichage : `table` |
| axe tableaux | aucun | aucun | aucun |
| viewport avec_initial_scale 0 | echelle : `1`, largeur_vue : `390`, mise_en_page : `390` | non relevé | echelle : `1`, largeur_vue : `390`, mise_en_page : `390` |
| viewport avec_initial_scale 600 | echelle : `1`, largeur_vue : `390`, mise_en_page : `390` | non relevé | echelle : `1`, largeur_vue : `390`, mise_en_page : `390` |
| viewport avec_initial_scale 1000 | echelle : `1`, largeur_vue : `390`, mise_en_page : `390` | non relevé | echelle : `1`, largeur_vue : `390`, mise_en_page : `390` |
| viewport sans_initial_scale 0 | echelle : `1`, largeur_vue : `390`, mise_en_page : `390` | non relevé | echelle : `1`, largeur_vue : `390`, mise_en_page : `390` |
| viewport sans_initial_scale 600 | echelle : `0.65`, largeur_vue : `600`, mise_en_page : `390` | non relevé | echelle : `1`, largeur_vue : `390`, mise_en_page : `390` |
| viewport sans_initial_scale 1000 | echelle : `0.39`, largeur_vue : `1000`, mise_en_page : `390` | non relevé | echelle : `1`, largeur_vue : `390`, mise_en_page : `390` |
| tableau simple | table : `1`, row : `4`, columnheader : `3`, rowheader : `3`, cell : `6`, nom : `Délais et prix de livraison en France, décembre 2026`, axe : aucun | non relevé | non relevé |
| tableau libelles_complets | table : `1`, row : `3`, columnheader : `3`, rowheader : `2`, cell : `7`, nom : `Ventes par branche`, axe : aucun | non relevé | non relevé |
| tableau wordpress_bloc_d_origine | table : `1`, row : `2`, columnheader : `2`, rowheader : `1`, cell : `1`, nom : vide, axe : aucun | non relevé | non relevé |
| tableau wordpress_bloc_filtre | table : `1`, row : `2`, columnheader : `2`, rowheader : `1`, cell : `1`, nom : `Prix de livraison`, axe : aucun | non relevé | non relevé |
| tableau grille_sans_role | table : `0`, row : `0`, columnheader : `0`, rowheader : `0`, cell : `0`, nom : aucun, axe : aucun | non relevé | non relevé |
| tableau grille_avec_roles | table : `1`, row : `0`, columnheader : `2`, rowheader : `0`, cell : `2`, nom : vide, axe : `aria-required-children` ; `aria-required-parent` | non relevé | non relevé |
| tableau table_display_grid | table : `1`, row : `4`, columnheader : `3`, rowheader : `3`, cell : `6`, nom : `Délais et prix de livraison en France, décembre 2026`, axe : aucun | non relevé | non relevé |
| tableau table_tout_en_block | table : `1`, row : `4`, columnheader : `3`, rowheader : `3`, cell : `6`, nom : `Délais et prix de livraison en France, décembre 2026`, axe : aucun | non relevé | non relevé |
| nom button > div | nom : `Offre exemple`, axe : aucun | non relevé | non relevé |
| nom button > section | nom : `Offre exemple`, axe : aucun | non relevé | non relevé |
| nom button > figure | nom : vide, axe : aucun | non relevé | non relevé |
| nom button > article | nom : vide, axe : aucun | non relevé | non relevé |
| nom button > aside | nom : vide, axe : aucun | non relevé | non relevé |
| nom button > blockquote | nom : vide, axe : aucun | non relevé | non relevé |
| nom button > nav | nom : vide, axe : aucun | non relevé | non relevé |
| nom a > div | nom : `Offre exemple`, axe : aucun | non relevé | non relevé |
| nom a > section | nom : `Offre exemple`, axe : aucun | non relevé | non relevé |
| nom a > figure | nom : vide, axe : aucun | non relevé | non relevé |
| nom a > article | nom : vide, axe : aucun | non relevé | non relevé |
| nom a > aside | nom : vide, axe : aucun | non relevé | non relevé |
| nom a > blockquote | nom : vide, axe : aucun | non relevé | non relevé |
| nom a > nav | nom : vide, axe : aucun | non relevé | non relevé |
| nom temoin bouton vide | nom : vide, axe : `button-name` | non relevé | non relevé |
| nom temoin lien vide | nom : vide, axe : `link-name` | non relevé | non relevé |
| nom button > figure, image et legende | nom : vide, axe : aucun | non relevé | non relevé |
| nom a > figure, image et legende | nom : vide, axe : aucun | non relevé | non relevé |
| nom a > article, titre et texte | nom : vide, axe : aucun | non relevé | non relevé |
| nom lien dans la legende | nom : `Offre exemple`, axe : aucun | non relevé | non relevé |
| zones body | banner : `1`, contentinfo : `1`, sectionheader : `0`, sectionfooter : `0` | non relevé | non relevé |
| zones main | banner : `0`, contentinfo : `0`, sectionheader : `1`, sectionfooter : `1` | non relevé | non relevé |
| zones section | banner : `0`, contentinfo : `0`, sectionheader : `1`, sectionfooter : `1` | non relevé | non relevé |
| zones article | banner : `0`, contentinfo : `0`, sectionheader : `1`, sectionfooter : `1` | non relevé | non relevé |
| zones aside | banner : `0`, contentinfo : `0`, sectionheader : `1`, sectionfooter : `1` | non relevé | non relevé |
| zones nav | banner : `0`, contentinfo : `0`, sectionheader : `1`, sectionfooter : `1` | non relevé | non relevé |
| zones div | banner : `1`, contentinfo : `1`, sectionheader : `0`, sectionfooter : `0` | non relevé | non relevé |
| select personnalisable | nom : `Coupe`, valeur_ferme : `Droite`, options : `Droite , près du corps` ; `Large` | non relevé | non relevé |

Attendus : tous conformes.
