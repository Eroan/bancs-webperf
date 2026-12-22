# Résultats : composants au clavier dans trois moteurs

Série : `serie-2026-12-22T12-48.json`. axe-core 4.14.1. chrome 159.0.8154.113, firefox 159.0, webkit 27.2.

Un point médian : relevé non fait dans ce moteur. Sous WebKit, la touche de parcours est Option+Tab.

## Carte cliquable

| Relevé | chrome | firefox | webkit |
|---|---|---|---|
| p1 | ancre `#t1`, boutons vide | ancre `#t1`, boutons vide | ancre `#t1`, boutons vide |
| c1 | ancre vide, boutons `c1` | ancre vide, boutons `c1` | ancre vide, boutons `c1` |
| p2 | ancre `#t2`, boutons vide | ancre `#t2`, boutons vide | ancre `#t2`, boutons vide |
| c2 | ancre `#t2`, boutons vide | ancre `#t2`, boutons vide | ancre `#t2`, boutons vide |
| p3 | ancre vide, boutons vide | ancre vide, boutons vide | ancre vide, boutons vide |
| milieu_lien_etendu | oui | oui | non |
| milieu_role_link | non | non | non |
| tab | `lien1` → `c1` → `lien2` → `c2` → `s3` → `c3` → `tout` → `c4` → `b1` | `lien1` → `c1` → `lien2` → `c2` → `s3` → `c3` → `tout` → `c4` → `b1` | `lien1` → `c1` → `lien2` → `c2` → `s3` → `c3` → `tout` → `c4` → `b1` |
| entree | `#t1` | `#t1` | `#t1` |
| b1 | actif `b1`, contour `solid rgb(255, 255, 255)`, ombre `none` | actif `b1`, contour `solid rgb(255, 255, 255)`, ombre `none` | actif `b1`, contour `solid rgb(255, 255, 255)`, ombre `none` |
| b2 | actif `b2`, contour `solid rgb(6, 67, 138)`, ombre `none` | actif `b2`, contour `solid rgb(6, 67, 138)`, ombre `none` | actif `b2`, contour `solid rgb(6, 67, 138)`, ombre `none` |
| axe | `label-content-name-mismatch: #tout` | `label-content-name-mismatch: #tout` | `label-content-name-mismatch: #tout` |

## Groupe radio stylé et dialogue

| Relevé | chrome | firefox | webkit |
|---|---|---|---|
| tab1 | `s` | `s` | `s` |
| contour_decor | `solid` | `solid` | `solid` |
| fleche | `m` → oui | `m` → oui | `m` → oui |
| tab2 | `ouvre` | `ouvre` | `ouvre` |
| d1_axe | aucun | aucun | aucun |
| d1_nom | `Votre panier` | · | · |
| d1_retour | `ouvre` | `ouvre` | `body` |
| d2_axe | aucun | aucun | aucun |
| d2_nom | vide | · | · |
| d2_retour | `ouvre2` | `ouvre2` | `button` |

## Lien d'évitement

| Relevé | chrome | firefox | webkit |
|---|---|---|---|
| simple | premier `ev`, visible oui, apres_entree `body`, tab_suivant `m1`, axe aucun | premier `ev`, visible oui, apres_entree `body`, tab_suivant `m1`, axe aucun | premier `ev`, visible oui, apres_entree `body`, tab_suivant `m1`, axe aucun |
| tabindex | premier `ev`, visible oui, apres_entree `contenu`, tab_suivant `m1`, axe aucun | premier `ev`, visible oui, apres_entree `contenu`, tab_suivant `m1`, axe aucun | premier `ev`, visible oui, apres_entree `contenu`, tab_suivant `m1`, axe aucun |
| absente | premier `ev`, visible oui, apres_entree `ev`, tab_suivant `n1`, axe `region: #ev` → `skip-link: #ev` | premier `ev`, visible oui, apres_entree `ev`, tab_suivant `n1`, axe `region: #ev` → `skip-link: #ev` | premier `ev`, visible oui, apres_entree `ev`, tab_suivant `n1`, axe `region: #ev` → `skip-link: #ev` |
| cache | premier `n1`, visible non, axe aucun | premier `n1`, visible non, axe aucun | premier `n1`, visible non, axe aucun |
| tab_nu | · | · | `body` |

## Tiroir de menu fermé

| Relevé | chrome | firefox | webkit |
|---|---|---|---|
| transform | tab `menu` → `t1` → `t2` → `t3` → `fin`, axe aucun | tab `menu` → `t1` → `t2` → `t3` → `fin`, axe aucun | tab `menu` → `t1` → `t2` → `t3` → `fin`, axe aucun |
| aria-hidden | tab `menu` → `t1` → `t2` → `t3` → `fin`, axe `aria-hidden-focus: #tiroir` | tab `menu` → `t1` → `t2` → `t3` → `fin`, axe `aria-hidden-focus: #tiroir` | tab `menu` → `t1` → `t2` → `t3` → `fin`, axe `aria-hidden-focus: #tiroir` |
| visibility | tab `menu` → `fin` → `body` → `menu` → `fin`, axe aucun | tab `menu` → `fin` → `body` → `menu` → `fin`, axe aucun | tab `menu` → `fin` → `body` → `menu` → `fin`, axe aucun |
| inert | tab `menu` → `fin` → `menu` → `fin` → `body`, axe aucun | tab `menu` → `fin` → `fin` → `body` → `menu`, axe aucun | tab `menu` → `fin` → `body` → `menu` → `fin`, axe aucun |

## Contour, ordre et piège

| Relevé | chrome | firefox | webkit |
|---|---|---|---|
| defaut | actif `defaut`, contour `auto rgb(0, 95, 204)`, ombre `none` | actif `defaut`, contour `auto rgb(17, 17, 17)`, ombre `none` | actif `defaut`, contour `auto rgb(17, 17, 17)`, ombre `none` |
| sans | actif `sans`, contour `none rgb(17, 17, 17)`, ombre `none` | actif `sans`, contour `none rgb(17, 17, 17)`, ombre `none` | actif `sans`, contour `none rgb(17, 17, 17)`, ombre `none` |
| ombre | actif `ombre`, contour `none rgb(17, 17, 17)`, ombre `rgb(6, 67, 138) 0px 0px 0px 3px` | actif `ombre`, contour `none rgb(17, 17, 17)`, ombre `rgb(6, 67, 138) 0px 0px 0px 3px` | actif `ombre`, contour `none rgb(17, 17, 17)`, ombre `rgb(6, 67, 138) 0px 0px 0px 3px` |
| secours | actif `secours`, contour `solid rgba(0, 0, 0, 0)`, ombre `rgb(6, 67, 138) 0px 0px 0px 3px` | actif `secours`, contour `solid rgba(0, 0, 0, 0)`, ombre `rgb(6, 67, 138) 0px 0px 0px 3px` | actif `secours`, contour `solid rgba(0, 0, 0, 0)`, ombre `rgb(6, 67, 138) 0px 0px 0px 3px` |
| double | actif `double`, contour `solid rgb(255, 255, 255)`, ombre `rgb(6, 67, 138) 0px 0px 0px 4px` | actif `double`, contour `solid rgb(255, 255, 255)`, ombre `rgb(6, 67, 138) 0px 0px 0px 4px` | actif `double`, contour `solid rgb(255, 255, 255)`, ombre `rgb(6, 67, 138) 0px 0px 0px 4px` |
| axe | `tabindex: #o3` | `tabindex: #o3` | `tabindex: #o3` |
| ordre | `o3` → `defaut` → `sans` → `ombre` → `secours` → `double` → `o1` → `o2` → `piege` | `o3` → `defaut` → `sans` → `ombre` → `secours` → `double` → `o1` → `o2` → `piege` | `o3` → `defaut` → `sans` → `ombre` → `secours` → `double` → `o1` → `o2` → `piege` |
| piege | `piege` → `piege` → `piege` → `piege` | `piege` → `piege` → `piege` → `piege` | `piege` → `piege` → `piege` → `piege` |
| force_ombre | actif `ombre`, contour `none rgba(5, 0, 73, 0.8)`, ombre `none` | actif `ombre`, contour `none rgb(0, 0, 0)`, ombre `none` | · |
| force_secours | actif `secours`, contour `solid rgba(5, 0, 73, 0.8)`, ombre `none` | actif `secours`, contour `solid rgb(0, 0, 0)`, ombre `none` | · |

## Messages de statut

| Relevé | chrome | firefox | webkit |
|---|---|---|---|
| actif | `ajout` | `ajout` | `ajout` |
| mutations | `Tasse ajoutée au panier, 1 article` → vide → `Tasse ajoutée au panier, 1 article` | `Tasse ajoutée au panier, 1 article` → vide → `Tasse ajoutée au panier, 1 article` | `Tasse ajoutée au panier, 1 article` → vide → `Tasse ajoutée au panier, 1 article` |
| annonce | role `status`, live `polite`, atomic oui, relevant `additions text` | · | · |
| erreur | role `alert`, live `assertive`, atomic oui, relevant `additions text` | · | · |
| poli | role `generic`, live `polite`, atomic non, relevant `additions text` | · | · |
| sortie | role `status`, live `polite`, atomic oui, relevant `additions text` | · | · |
| muet | `ignoré` | · | · |
