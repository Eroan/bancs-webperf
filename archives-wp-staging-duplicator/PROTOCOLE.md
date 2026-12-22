# Archives WP Staging (.wpstg) et Duplicator (.daf) : extraction hors WordPress, contenu et manques

Question : quatre scripts Python rendent-ils, sans WordPress ni l'extension, les fichiers et la base d'une sauvegarde
WP Staging ou d'une archive Duplicator, et que manque-t-il dans chaque archive face au site d'origine ?

Montage : `wordpress:7.2-php8.4-apache`, `mariadb:11.4`, WP Staging 4.25.0 et Duplicator 5.3.1 gratuits (WordPress.org).
`remplir.php` pose des fichiers et des lignes connus : nom accentué à apostrophe courbe, fichier vide, un octet, binaire de
3 Mo, texte imitant les balises DupArchive, `.gz`, `.tmp`, zip de 51 Mo, vidéo de 201 Mo, dossier à la racine ; table avec
guillemets, retours à la ligne, faux `INSERT`, NULL et binaire ; dossier `preprod/` et table `wpstg0_options` déclarés comme
préproduction dans l'option de WP Staging (déclaration simulée : la préproduction n'est pas créée par l'extension).

Mesure : sauvegarde complète par l'interface de chaque extension ; SHA-256 de chaque fichier extrait contre la source ;
import des deux SQL dans deux bases, lignes de chaque table comparées à la source.

Restauration : les deux sites extraits sont remontés sur les bases importées (`restaurer.sh`), accueil demandé par HTTP.

Attendu : aucun fichier différent, aucune erreur, tables du site identiques. Écarts admis : transients, tables et options
propres aux deux extensions, écrites pendant la sauvegarde. Archives abîmées (octet changé, fichier tronqué, chemin qui
remonte, préfixe inconnu, drapeaux chiffré et compressé, marqueur SQL inconnu, ligne SQL perdue) : code 1, rien d'écrit
hors du dossier.

Restauration : 200 et document complet des deux côtés.

Limites : versions gratuites, site neuf, un seul site (pas de multisite), aucune durée relevée ; archives réellement
chiffrées ou compressées non essayées (drapeaux simulés).

Lancement : `bash run.sh` (environ 30 s), conteneurs `archwp-` retirés à la fin, puis `python3 synthese.py`.
