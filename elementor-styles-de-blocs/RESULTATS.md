# Résultats : Elementor et la feuille complète des styles de blocs

Témoins : conformes.

## WordPress 7.1.5 ; PHP 8.4.28 ; GeneratePress 3.6.1 ; Elementor 4.4.4

| État | Page | Tampon, chargement à la demande | Feuille complète des blocs | Feuilles locales | CSS local compressé | CSS local brut |
|---|---|---|---|---|---|---|
| sans-elementor | blocs | `[true,true]` | non | 1 | 4,7 Ko | 19,5 Ko |
| elementor | blocs | `[false,false]` | oui, 19,1 Ko compressés, 140,8 Ko bruts | 2 | 23,8 Ko | 160,3 Ko |
| elementor | elementor | `[false,false]` | non | 7 | 13,8 Ko | 81,0 Ko |
| elementor-correctif | blocs | `[true,true]` | non | 1 | 4,7 Ko | 19,5 Ko |
| elementor-correctif | elementor | `[true,true]` | non | 7 | 13,8 Ko | 81,0 Ko |

Page Elementor : ordre des feuilles identique avec le correctif.

## WordPress 7.2 ; PHP 8.4.29 ; GeneratePress 3.6.1 ; Elementor 4.4.4

| État | Page | Tampon, chargement à la demande | Feuille complète des blocs | Feuilles locales | CSS local compressé | CSS local brut |
|---|---|---|---|---|---|---|
| sans-elementor | blocs | `[true,true]` | non | 1 | 4,7 Ko | 19,5 Ko |
| elementor | blocs | `[false,false]` | oui, 19,5 Ko compressés, 143,2 Ko bruts | 2 | 24,2 Ko | 162,7 Ko |
| elementor | elementor | `[false,false]` | non | 7 | 13,8 Ko | 81,0 Ko |
| elementor-correctif | blocs | `[true,true]` | non | 1 | 4,7 Ko | 19,5 Ko |
| elementor-correctif | elementor | `[true,true]` | non | 7 | 13,8 Ko | 81,0 Ko |

Page Elementor : ordre des feuilles identique avec le correctif.
