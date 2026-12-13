# Protocole : ce qu'un navigateur télécharge pour un élément masqué

Questions :

1. Quelles ressources un navigateur demande-t-il pour un élément en `display: none`, ou placé dans un parent
   masqué : `<img>` (posée dans le HTML, insérée par script, en `loading="lazy"`), image d'arrière-plan CSS (attribut
   `style`, feuille externe, media query), `@font-face`, `<video>` et son poster selon `preload` et `loading`,
   `<iframe>` et son script ?
2. Une feuille de style liée dont l'attribut `media` ne correspond pas est-elle demandée, bloque-t-elle le premier
   rendu, retarde-t-elle `load`, et à quelle priorité part-elle dans Chrome ?
3. Le recalcul de style parcourt-il les descendants d'un bloc en `display: none` ?
4. Les trois extraits de console de la fiche du wiki, collés en un bloc, donnent-ils trois sorties ?

## Montage

`banc.mjs` sert une page par famille de ressources ; chaque ressource porte un nom propre et le serveur note chaque
requête reçue. Chrome stable installé, Firefox et WebKit de Playwright 1.65.0, sans fenêtre, contexte neuf par page,
fenêtres de 375 et 1280 px de large, lecture du journal 1,2 s après `load`. La feuille lente est servie en 3 s.
Le recalcul est lu dans une trace de Chrome (`elementCount` des événements de recalcul de style) après ajout d'une
classe sur `body` qui active une règle visant les 20 000 `<span>`.

## Instruments

Une ressource est dite téléchargée quand le serveur a reçu sa requête. Témoins : la ressource visible de chaque
famille est demandée par chaque moteur ; le recalcul sous un parent visible porte sur 20 000 éléments ; la feuille
lente est demandée et `load` arrive après 3 s. `synthese.py` sort en erreur si un témoin échoue ou si la liste des
ressources demandées varie d'un passage à l'autre.

## Limites

- WebKit de Playwright, pas Safari ; Firefox de Playwright, pas le Firefox installé.
- Les ressources sont minuscules et servies en local : seul le fait de la requête est établi, pas son coût.
- Les fichiers `.mp4` et `.woff2` servis ne sont pas des médias valides : la requête part, le décodage échoue.
- Une vidéo ou une iframe en `loading="lazy"` n'est observée que 1,2 s après `load`, sans défilement.
- Les durées de la feuille lente sont des médianes de trois passages par largeur, sur un poste non bridé.

## Rejouer

```bash
npm i && npx playwright install firefox webkit && bash run.sh
```
