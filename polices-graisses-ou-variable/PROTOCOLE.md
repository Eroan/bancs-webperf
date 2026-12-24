# Fichiers par graisse ou police variable : à partir de combien de graisses ?

Question : à partir de combien de graisses employées au premier écran la police variable l'emporte-t-elle, en octets et en délai avant le texte définitif ?

Client : Chrome 159 sans fenêtre, mobile 390 × 844 (densité 2), contexte neuf à chaque visite, ordre tiré au sort, médianes. Serveur : nginx 1.30.9 en HTTP/2 dans un conteneur, réseau façonné par `tc netem` à la sortie du serveur : « lent » (1,6 Mbit/s, 150 ms) et « rapide » (9 Mbit/s, 60 ms). Avant chaque visite, deux requêtes témoins doivent répondre en moins de 1,2 fois la durée au repos. Série lancée processeur au repos à 70 % au moins. Les deux réseaux se jouent en même temps, chacun dans son Chrome et son conteneur, sur un poste de 14 cœurs.

Même famille (Manrope, 218 caractères) sous trois formes tirées de la même source par fontTools : un fichier par graisse, le fichier variable entier (200 à 800), le variable réduit à 400-700. Pages qui emploient 1, 2, 3, 4 ou 6 graisses, `font-display: swap`, premier fichier préchargé (et, à 2, 3 et 4 graisses, tous les fichiers préchargés), photo de premier écran. Texte définitif : réception du dernier fichier.

Attentes : Un passage pilote a servi à régler le banc ; ces attentes ont été écrites avant la série, après la lecture du pilote.

1. En octets, le variable l'emporte dès deux graisses (il pèse moins que deux fichiers).
2. En délai, il l'emporte dès deux graisses : un seul fichier, préchargé, contre un second découvert à la mise en page.
3. Réduire l'axe rapporte peu.

`familles.sh` relève en plus le poids des fichiers de douze familles courantes de Fontsource (jeu latin, en-tête `content-length` lu sur jsDelivr, aucun fichier gardé), car le rapport entre variable et graisse seule change d'une famille à l'autre.

Limites : une seule famille jouée dans le navigateur, au jeu de caractères réduit. Chrome seul.

## Série rejouée le 24 décembre 2026

La première série passait par des paquets de 65 535 octets, MTU d'usine des conteneurs de Docker Desktop : le démarrage lent de TCP n'y était pas reproduit, et une perte emportait un paquet énorme. `run.sh` ramène le MTU à 1 500 ; les résultats de ce dossier viennent de la série rejouée. La première reste lisible au commit `294b1c652882310e29f8ffd929ccad7b95d5ebac`.
