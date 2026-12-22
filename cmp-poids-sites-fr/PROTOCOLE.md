# Protocole : ce que charge chaque CMP sur des sites en .fr, à la première visite

Écrit le 2026-12-22, pendant le relevé (premiers résultats déjà visibles).

## Question

Sur des sites réels, combien de requêtes, d'octets et de nœuds une CMP ajoute-t-elle avant tout clic, et comment sa balise
est-elle posée ?

## Montage

- Sites : pour chaque CMP, les premiers domaines du relevé `releve-tiers-domaines-fr` où son nom figure dans le HTML
  (nombre par CMP dans RESULTATS.md).
- Chrome headless déclaré comme tel, viewport mobile 412 × 823, contexte neuf par site, événement `load` puis 6 s
  d'attente, aucun clic, aucun bridage.
- Requêtes de la page et de ses iframes rattachées à la CMP par expression régulière sur l'URL (`releve.mjs`).
- Nœuds : éléments de la racine du bandeau, shadow DOM ouvert compris.
- Le brut porte un numéro d'ordre par CMP, sans nom de domaine. L'ordre suit celui de `releve-tiers-domaines-fr` : un
  site reste retrouvable.
- `TIERS=marketing` : même relevé pour les outils de marketing et de mesure (`RESULTATS-marketing.md`).

## Limites

- Huit sites au plus par CMP : ordres de grandeur, la configuration de chaque site pèse autant que l'outil.
- Une CMP servie par un fichier regroupé avec d'autres (extension de cache) ou depuis un domaine non reconnu échappe au
  décompte ou y entre avec le reste du fichier.
- Un site qui refuse Chrome headless compte dans « mesurés », pas dans « chargés ».
- Outils de marketing : la plupart n'arrivent qu'après l'accord, que le relevé ne donne pas.

## Relancer

`PUPPETEER=<dossier node_modules> bash run.sh <top-1m.csv> <relevé .jsonl> 8`
