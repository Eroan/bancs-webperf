# Résultats : poser un attribut sur une image en PHP

Série `serie-2027-01-02T00-13.jsonl`. PHP 8.6.0 (libxml 2.9.13), API HTML de WordPress 7.2.0, 200 appels par passe, 5 passes alternées, processeur inactif à 82.61 % avant la série. Protocole : `PROTOCOLE.md`.

## Un article de 28910 octets

| Méthode | Durée médiane par appel (ms) | De la plus courte à la plus longue | Rapport au Tag Processor | Sortie (octets) | Identique hors attribut | DOCTYPE ajouté | `<body>` ajouté | Accents intacts | Entités | Légende gardée |
|---|---|---|---|---|---|---|---|---|---|---|
| DOMDocument, options par défaut | 0,507 | 0,504 à 0,567 | 40,7 | 43113 | non | oui | oui | non | 2007 | oui |
| DOMDocument, sans DOCTYPE ni html | 0,351 | 0,330 à 0,352 | 28,2 | 43015 | non | non | non | non | 2007 | oui |
| Dom\HTMLDocument (PHP 8.4) | 0,131 | 0,125 à 0,134 | 10,5 | 28931 | non | non | non | oui | 0 | oui |
| WP_HTML_Tag_Processor | 0,012 | 0,012 à 0,015 | 1,0 | 28931 | oui | non | non | oui | 0 | oui |
| WP_HTML_Processor | 0,092 | 0,091 à 0,094 | 7,4 | 28931 | oui | non | non | oui | 0 | oui |

## Image trouvée selon le balisage qui la précède

| Cas | `WP_HTML_Tag_Processor` | `WP_HTML_Processor` | Erreur rendue |
|---|---|---|---|
| image dans une cellule de tableau | oui | oui | aucune |
| image après un tableau | oui | oui | aucune |
| image après un SVG en ligne | oui | oui | aucune |
| image après une vidéo et un iframe | oui | oui | aucune |
| image après un div mal placé dans un tableau | oui | non | unsupported : Foster parenting is not supported. |
| image après des balises de mise en forme croisées | oui | non | unsupported : Cannot reconstruct active formatting elements when advancing and rewinding is required. |
| image après un formulaire à liste | oui | oui | aucune |

`set_modifiable_text()` sur le texte d'un `<b>` : oui, sortie `<p>Ancien <b>5 &lt; 6 &amp; &quot;été&quot;</b></p>`.
