#!/usr/bin/env python3
"""Synthèse du banc : lit brut/serie-*.json (la plus récente, ou celle passée en argument) et écrit RESULTATS.md.
Sort en erreur si un témoin n'est pas téléchargé ou si la liste des ressources demandées varie d'un passage à
l'autre. Chaque valeur reprise ailleurs sort d'ici."""
import json
import statistics
import sys
from collections import OrderedDict, defaultdict
from pathlib import Path

ICI = Path(__file__).parent
series = sorted((ICI / "brut").glob("serie-*.json"))
source = Path(sys.argv[1]) if len(sys.argv) > 1 else (series[-1] if series else None)
if source is None:
    sys.exit("aucune série dans brut/")
d = json.loads(source.read_text(encoding="utf-8"))
M = d["mesures"]
if not M:
    sys.exit("série vide")
MOTEURS = list(d["versions"])
LIBELLES = OrderedDict([
    ("images", OrderedDict([("img-temoin-visible.png", "`<img>` visible (témoin)"), ("img-masquee.png", "`<img>` en `display: none`"),
                            ("img-parent-masque.png", "`<img>` dans un parent masqué"), ("img-inseree-par-script-parent-masque.png", "`<img>` insérée par script dans un parent masqué"),
                            ("img-lazy-parent-masque.png", "`<img loading=\"lazy\">` dans un parent masqué")])),
    ("fonds", OrderedDict([("fond-temoin-visible.png", "fond d'un élément visible (témoin)"), ("fond-attribut-style-element-masque.png", "fond en attribut `style`, élément en `display: none`"),
                           ("fond-feuille-externe-element-masque.png", "fond en feuille externe, élément en `display: none`"),
                           ("fond-media-query-correspondante-element-masque.png", "fond dans une media query correspondante, élément en `display: none`"),
                           ("fond-media-query-non-correspondante-element-visible.png", "fond dans une media query `min-width` non correspondante, élément visible"),
                           ("fond-parent-masque.png", "fond d'un élément dont le parent est masqué")])),
    ("police", OrderedDict([("police-temoin-texte-visible.woff2", "`@font-face` utilisée par un texte visible (témoin)"), ("police-texte-masque.woff2", "`@font-face` utilisée par un texte en `display: none`"),
                            ("police-texte-parent-masque.woff2", "`@font-face` utilisée par un texte dans un parent masqué"), ("police-declaree-jamais-utilisee.woff2", "`@font-face` déclarée, jamais utilisée")])),
    ("video", OrderedDict([("poster-temoin-visible.png", "poster, vidéo visible `preload=\"metadata\"` (témoin)"), ("video-temoin-visible.mp4", "flux, vidéo visible `preload=\"metadata\"` (témoin)"),
                           ("poster-masquee-preload-none.png", "poster, vidéo masquée `preload=\"none\"`"), ("video-masquee-preload-none.mp4", "flux, vidéo masquée `preload=\"none\"`"),
                           ("poster-masquee-preload-metadata.png", "poster, vidéo masquée `preload=\"metadata\"`"), ("video-masquee-preload-metadata.mp4", "flux, vidéo masquée `preload=\"metadata\"`"),
                           ("poster-masquee-preload-auto.png", "poster, vidéo masquée `preload=\"auto\"`"), ("video-masquee-preload-auto.mp4", "flux, vidéo masquée `preload=\"auto\"`"),
                           ("poster-masquee-loading-lazy.png", "poster, vidéo masquée `loading=\"lazy\"`"), ("video-masquee-loading-lazy.mp4", "flux, vidéo masquée `loading=\"lazy\"`"),
                           ("poster-hors-ecran-loading-lazy.png", "poster, vidéo hors écran `loading=\"lazy\"`"), ("video-hors-ecran-loading-lazy.mp4", "flux, vidéo hors écran `loading=\"lazy\"`")])),
    ("iframe", OrderedDict([("iframe-temoin-visible", "iframe visible (témoin)"), ("iframe-masquee", "iframe en `display: none`"), ("iframe-masquee-script-execute.txt", "script de l'iframe en `display: none`, exécuté"),
                            ("iframe-parent-masque", "iframe dans un parent masqué"), ("iframe-parent-masque-script-execute.txt", "script de l'iframe dans un parent masqué, exécuté"),
                            ("iframe-lazy-parent-masque", "`<iframe loading=\"lazy\">` dans un parent masqué")])),
])
vues = defaultdict(list)   # (cas, moteur, largeur) -> listes demandées par passage
for m in M:
    vues[(m["cas"], m["moteur"], m["largeur"])].append(tuple(m["demandees"]))
variables = [f"{c} {mo} {la}" for (c, mo, la), l in vues.items() if len(set(l)) != 1 or len(l) != d["passages"]]
echecs = []
L = ["# Résultats : ce qu'un navigateur télécharge pour un élément masqué", "",
     f"Série `{source.name}` du {d['date'][:10]}, {d['passages']} passage(s), fenêtres de 375 et 1280 px de large, Playwright {d['playwright']} : "
     + ", ".join(f"{k} {v}" for k, v in d["versions"].items()) + " (Chrome stable installé, Firefox et WebKit de Playwright).", ""]
corps = []
for cas, res in LIBELLES.items():
    corps += [f"## {cas}", "", "| Ressource | " + " | ".join(MOTEURS) + " |", "|---|" + "---|" * len(MOTEURS)]
    for nom, lib in res.items():
        cellules = []
        for mo in MOTEURS:
            par_largeur = {la: all(nom in l for l in vues[(cas, mo, la)]) for la in (375, 1280)}
            if "témoin" in lib and not all(par_largeur.values()):
                echecs.append(f"{nom} non demandé par {mo}")
            cellules.append("téléchargée" if all(par_largeur.values()) else "non téléchargée" if not any(par_largeur.values())
                            else " ; ".join(f"{la} px : {'téléchargée' if v else 'non téléchargée'}" for la, v in par_largeur.items()))
        corps.append(f"| {lib} | " + " | ".join(cellules) + " |")
    corps.append("")
fm = [m for m in M if m["cas"] == "feuille-media"]
corps += ["## Feuille de style à `media` non correspondant, servie en 3 s", "",
          "| Moteur | Feuille demandée | Premier rendu, médiane (ms) | `load`, médiane (ms) | Règle de la feuille appliquée | Priorité initiale (Chrome) |", "|---|---|---|---|---|---|"]
for mo in MOTEURS:
    l = [m for m in fm if m["moteur"] == mo]
    dem = all("lente.css" in m["demandees"] for m in l)
    prio = sorted({m.get("prioriteChrome") or "" for m in l} - {""})
    if not dem or statistics.median(m["loadMs"] for m in l) < 3000 or statistics.median(m["premierRenduMs"] for m in l) >= 3000 or statistics.median(m["premierRenduMs"] for m in l) < 0:
        echecs.append(f"feuille-media {mo} : feuille non demandée, load avant 3 s ou premier rendu retenu")
    corps.append(f"| {mo} | {'oui' if dem else 'non'} | {statistics.median(m['premierRenduMs'] for m in l):.0f} | {statistics.median(m['loadMs'] for m in l):.0f} | "
                 f"{'non' if all(m['couleur'] == 'rgb(0, 0, 0)' for m in l) else 'oui'} | {', '.join(prio) or 'non relevée'} |")
rc = {c: sorted({m["elementsRecalcules"] for m in M if m["cas"] == c}) for c in ("recalcul-masque", "recalcul-visible")}
if rc["recalcul-visible"] != [20000]:
    echecs.append(f"recalcul-visible : {rc['recalcul-visible']} au lieu de 20000 (témoin)")
corps += ["", "## Recalcul de style, 20 000 `<span>` visés par une règle activée par une classe sur `body` (Chrome, trace)", "",
          "| Cas | Éléments recalculés |", "|---|---|",
          f"| `<span>` sous un parent en `display: none` | {', '.join(map(str, rc['recalcul-masque']))} |",
          f"| `<span>` sous un parent visible (témoin) | {', '.join(map(str, rc['recalcul-visible']))} |", "",
          "## Extraits de console de la fiche, collés en un seul bloc (`extraits-console.js`)", "",
          "| Moteur | Largeur | Sorties | Première sortie | Images masquées chargées | Iframes masquées chargées |", "|---|---|---|---|---|---|"]
for mo in MOTEURS:
    for la in (375, 1280):
        s = sorted({tuple(m["sorties"]) for m in M if m["cas"] == "console" and m["moteur"] == mo and m["largeur"] == la})
        if len(s) != 1 or len(s[0]) != 3:
            echecs.append(f"console {mo} {la} : {s}")
            continue
        corps.append(f"| {mo} | {la} | {len(s[0])} | {json.loads(s[0][0])} | {len(json.loads(s[0][1]))} | {len(json.loads(s[0][2]))} |")
L += ["Témoins : " + ("conformes" if not echecs else "EN ÉCHEC : " + " ; ".join(echecs)) + ". "
      + ("La liste des ressources demandées est identique d'un passage à l'autre." if not variables else "Listes variables : " + " ; ".join(variables) + "."), ""] + corps + [""]
(ICI / "RESULTATS.md").write_text("\n".join(L), encoding="utf-8")
print(f"RESULTATS.md écrit depuis {source.name} : témoins {'conformes' if not echecs else 'EN ÉCHEC'}, {len(variables)} liste(s) variable(s)")
for e in echecs + variables:
    print("  -", e)
sys.exit(1 if echecs or variables else 0)
