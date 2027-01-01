# Protocole : poser un attribut sur une image, `DOMDocument`, `Dom\HTMLDocument` ou l'API HTML de WordPress

Écrit le 2027-01-02, avant la série.

## Questions

1. Que coûte chaque méthode, et que change-t-elle d'autre que l'attribut visé, sur un article français au format de l'éditeur de blocs ?
2. L'analyseur HTML5 de PHP 8.4 (`Dom\HTMLDocument`) supprime-t-il les défauts de `DOMDocument` ?
3. Quel balisage arrête `WP_HTML_Processor` avant l'image cherchée, là où `WP_HTML_Tag_Processor` continue ?

## Montage

- `run.sh` télécharge l'API HTML de WordPress à l'étiquette 7.2.0 dans `vendor/` (non versionné) ; `banc.php` la charge seule, avec les
  quelques fonctions de WordPress qu'elle appelle, réduites à des équivalents simples.
- Article fabriqué : 91 paragraphes accentués et une figure (image dans un lien, légende), commentaires de blocs compris.
- 200 appels par passe, 5 passes, méthodes alternées ; médiane des passes. Le repos du processeur est relevé avant la série.
- Attribut posé : `fetchpriority="high"` sur la première image. « Identique hors attribut » : la sortie est, octet pour octet,
  l'entrée plus l'attribut.

## Attendus

- `DOMDocument` par défaut : DOCTYPE et `<body>` ajoutés, accents en entités. Avec les options : ni DOCTYPE ni `<body>`.
- `Dom\HTMLDocument` : accents intacts, ni DOCTYPE ni `<body>` dans `innerHTML`, sortie proche de l'entrée.
- `WP_HTML_Tag_Processor` : sortie identique hors attribut, le plus rapide.
- `WP_HTML_Processor` : sortie identique hors attribut, plus lent que le Tag Processor ; arrêté par un élément déplacé hors d'un tableau.

## Limites

Hors WordPress : ni filtres, ni cache. Durées propres au poste : seuls les rapports se transposent. Un seul article.
