# Protocole : plusieurs `@font-face` à source `local()` sous un même nom de repli

Écrit le 2027-01-02, avant la série.

## Question

Un repli calibré déclare deux faces sous un seul nom (police d'Android, puis police de bureau). Une face dont le `local()` ne
résout pas laisse-t-elle les autres en service, laquelle gagne quand les deux résolvent, et une face par graisse sert-elle
bien le texte en 700 ?

## Montage

Sous macOS, Chrome installé, Firefox et WebKit de Playwright, sans fenêtre. Largeur d'une même phrase en 40 px, sur une ligne.
`Times New Roman` tient le rôle de la police présente, `PoliceAbsente` celui d'une police absente ; famille suivante de la
pile : `Courier New`. Références : la police appelée directement par son nom de famille, multipliée par `size-adjust`.

## Attendus (écart à la référence inférieur à 0,1 %)

| Cas | Déclaration, dans l'ordre | Largeur attendue |
|---|---|---|
| android | Times à 110 %, puis face absente | Times × 1,10 |
| aucune | deux faces absentes | Courier New |
| double | Times à 110 %, puis Arial à 120 % | Arial × 1,20 |
| inverse | Arial à 120 %, puis Times à 110 % | Times × 1,10 |
| simple | Arial à 120 % seul | Arial × 1,20 |
| gras | faces 400 et 700 (`Arial`, `Arial Bold`) à 120 %, texte en 700 | Arial gras × 1,20 |
| graisse600 | mêmes faces, texte en 600 | Arial gras × 1,20 |
| graisse500 | mêmes faces, texte en 500 | Arial × 1,20 |

## Limites

macOS seulement : aucun appareil Android, et le WebKit de Playwright n'est pas Safari installé. Largeurs seules, pas les hauteurs.
