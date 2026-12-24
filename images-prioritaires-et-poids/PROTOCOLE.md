# Protocole : combien d'images en priorité haute, et quel poids pour l'image principale ?

## Questions

1. `fetchpriority="high"` sur l'image principale : quel gain, et que devient-il quand 1, 2 ou 4 autres images le portent aussi ?
2. Que gagne-t-on à passer en `low` les images d'un menu fermé, placées avant elle dans le HTML ?
3. De combien le poids de l'image principale (50 à 1 000 Ko) déplace-t-il le LCP ?

## Complément joué après la série

La série ne plaçait les autres images en priorité haute qu'après l'image principale. Une seconde série (`-complement`) compare trois cas : aucune priorité, image principale seule, image principale et les trois images du menu fermé, placées avant elle, toutes en `high`. Attendu : le gain disparaît.

## Montage

- Une page : trois images de menu de 30 Ko dans un bloc `display: none` avant l'image principale, puis quatre cartes de 60 Ko visibles dans le premier écran, un script différé, une petite feuille.
- Images de poids exact : octets ajoutés après la fin du JPEG, même décodage partout.
- nginx 1.30.9 en HTTP/2, réseau bridé côté serveur par `tc netem` ; Chrome sans fenêtre, mobile émulé (390 px, densité 2), contexte neuf, ordre tiré au sort.

## Attendus écrits avant la série

Priorité haute sur la seule image principale : gain net. Avec d'autres images en haut : gain réduit d'autant qu'elles partagent le débit.

## Limites

nginx stable n'applique pas les priorités HTTP/2 (banc `nginx-http2-priority`) : seul l'ordre des demandes de Chrome joue ici. Un CDN qui les applique, Cloudflare par exemple, peut creuser les écarts : non mesuré.
Série jouée sur un poste de travail en service, processeur inactif à 70 % au moins avant le départ.

## Rejouer

`ln -s <dossier d'un banc avec Playwright>/node_modules node_modules ; IMAGE=photo.jpg bash run.sh 7 && python3 synthese.py` (Pillow requis), puis `SEULES=p-aucune,p-hero,p-menu-high SUFFIXE=-complement IMAGE=photo.jpg bash run.sh 7`

## Série rejouée le 24 décembre 2026

La première série passait par des paquets de 65 535 octets, MTU d'usine des conteneurs de Docker Desktop : le démarrage lent de TCP n'y était pas reproduit, et une perte emportait un paquet énorme. `run.sh` ramène le MTU à 1 500 ; les résultats de ce dossier viennent de la série rejouée. La première reste lisible au commit `294b1c652882310e29f8ffd929ccad7b95d5ebac`.

## Série rejouée une seconde fois le 24 décembre 2026

`ignoreHTTPSErrors` de Playwright, seul, fait ouvrir à Chrome chaque connexion HTTPS deux fois : la série précédente (commit `cccd8ced74e9630b746b51b6bc8f88b913251818`) donnait des durées trop hautes d'environ deux allers-retours sur la première page. Le certificat est maintenant admis au lancement (`--ignore-certificate-errors`). Écarts entre variantes et conclusions inchangés.
