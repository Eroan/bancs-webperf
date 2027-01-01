# Protocole : une pause pendant le défilement change-t-elle le verdict de fluidité ?

Promesse jugée : l'extrait de console qui compte les images pendant dix secondes (`requestAnimationFrame`, image longue
au-delà de 25 ms) décrit le défilement. Une image sans défilement est toujours fluide : des pauses devraient diluer la mesure.

## Montage

Page de 200 000 px avec un écouteur `scroll` qui occupe le fil principal 40 ms. Chrome installé, sans fenêtre, molette
pilotée. L'extrait (`extrait.js`) est celui de la fiche du wiki, joué tel quel. Cinq passages par cas, ordre alterné.

| Cas | Molette |
|---|---|
| continu | sans arrêt pendant les dix secondes |
| pauses | une seconde de défilement, une seconde d'arrêt |
| immobile | aucune : témoin de l'instrument, 60 images par seconde et 0 % d'images longues attendus |

## Attendus, écrits avant la série

Part d'images longues : continu > 25 % (classe « critique » de la fiche), pauses entre 10 et 25 % (classe « à améliorer »),
immobile 0 %. Garde de repos avant la série : la cadence dépend de la machine.

## Écart au protocole, écrit avant la série publiée

La garde commune (85 % d'inactivité) a refusé la série pendant une vingtaine de minutes : le service `fseventsd` de macOS
occupe un cœur en continu. Seuil abaissé à 70 % pour ce banc. La question est relative (trois cas de la même série, ordre
alterné) et le témoin `immobile` doit donner 0 % d'images longues à chaque passage, sinon la série est rejetée.
