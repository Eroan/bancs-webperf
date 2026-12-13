#!/usr/bin/env python3
"""Synthèse du banc : lit brut/serie-*.json (la plus récente, ou celle passée en argument) et écrit RESULTATS.md.
Chaque valeur reprise ailleurs sort d'ici."""
import json
import sys
from collections import OrderedDict
from pathlib import Path

ICI = Path(__file__).parent
series = sorted((ICI / "brut").glob("serie-*.json"))
source = Path(sys.argv[1]) if len(sys.argv) > 1 else (series[-1] if series else None)
if source is None:
    sys.exit("aucune série dans brut/")
d = json.loads(source.read_text(encoding="utf-8"))
MOTEURS = list(d["moteurs"])
N = d["passages"]
if not d["mesures"]:
    sys.exit("série vide")

# valeurs[(famille, cas)][moteur] = liste des valeurs des passages
valeurs = OrderedDict()
for m in d["mesures"]:
    valeurs.setdefault((m["famille"], m["cas"]), {}).setdefault(m["moteur"], []).append(m["valeur"])

def cellule(liste):
    if not liste:
        return "non relevé"
    uniques = list(dict.fromkeys(str(v) for v in liste))
    return uniques[0] if len(uniques) == 1 else "VARIABLE : " + " ; ".join(uniques)

# Témoins : sans eux, un 0 de la colonne « peinture » ne dit rien.
echecs = []
for mo in MOTEURS:
    def v(f, c):
        l = valeurs.get((f, c), {}).get(mo, [])
        return l[0] if l and len(set(map(str, l))) == 1 and len(l) == N else None
    if v("peinture", "temoin-carre") != 1: echecs.append(f"{mo} : témoin carré plein ≠ 1")
    if v("peinture", "temoin-vide") != 0: echecs.append(f"{mo} : témoin vide ≠ 0")
    i = v("peinture", "icone")
    if i is None or not 0.4 < i < 0.6: echecs.append(f"{mo} : icône témoin hors de 0,4 à 0,6 ({i})")
    for c in ("/sans/i-cors.svg", "/avec/i-cors.svg"):
        if v("cors-requete", c) != "mode cors, Origin présent": echecs.append(f"{mo} : requête {c} hors mode cors")
    if v("couleurs-active", "media forced-colors: active") != "true": echecs.append(f"{mo} : couleurs forcées non émulées")
    if v("couleurs-none", "media forced-colors: active") != "false": echecs.append(f"{mo} : témoin sans couleurs forcées")
variables = [f"{f} / {c} / {mo}" for (f, c), par in valeurs.items() for mo, l in par.items() if len(set(map(str, l))) != 1 or len(l) != N]

TITRES = OrderedDict([
    ("flex", ("Taille calculée de `::before` (largeur × hauteur, px)", "`ar` : `width: 1em; aspect-ratio: 1` ; `wh` : `width` et `height` de `1em` ; `fn` : les mêmes avec `flex: none`. Bouton `display: flex` de 120 px, police de 13,3333 px ; libellé court sur une ligne, long sur plusieurs.")),
    ("peinture", ("Part de pixels sombres dans la boîte de 40 px (1 = carré plein, 0 = rien de peint)", "Carré noir masqué par un triangle qui couvre la moitié de la boîte.")),
    ("cors-requete", ("Requêtes reçues par l'autre origine", "")),
    ("marker", ("`summary::marker` : part de pixels sombres dans la boîte du `summary` (60 px de large)", "`temoin` : marqueur par défaut ; `masque` : `width`, `height`, `background-color` et `mask` sur `::marker` ; `vide` : les mêmes avec `content: \"\"` ; `avant` : `list-style: none` et icône masquée sur `summary::before`.")),
    ("url", ("Répertoire où l'icône `url(\"i-….svg\")` est demandée", "Valeur déclarée dans `/css/jetons/`, employée par `mask: var(--i)` dans `/css/composants/`, page sous `/p/`.")),
    ("url-peinture", ("Même page : part de pixels sombres de la cible (l'icône est-elle peinte ?)", "")),
    ("couleurs-none", ("Sans couleurs forcées (témoin)", "")),
    ("couleurs-active", ("Couleurs forcées émulées par Playwright (`forcedColors: 'active'`)", "Bouton `color: #c00` sur fond blanc ; icône `background-color: currentColor`. `ppc-couleur` : `preserve-parent-color` et une `color` déclarée sur le pseudo-élément.")),
])
L = [f"# Résultats : icône masquée sur un pseudo-élément", "",
     f"Série `{source.name}` du {d['date'][:10]}, {N} passage(s) par moteur, Playwright {d['playwright']}.", "",
     "Moteurs lancés : " + ", ".join(f"{m} {v}" for m, v in d["moteurs"].items()) + ".", "",
     f"Relevés : {len(d['mesures'])}. Témoins : " + ("tous conformes" if not echecs else "EN ÉCHEC : " + " ; ".join(echecs)) + ". "
     + ("Chaque valeur est identique d'un passage à l'autre." if not variables else "Valeurs variables d'un passage à l'autre : " + " ; ".join(variables) + "."), ""]
for f, (titre, note) in TITRES.items():
    lignes = [(c, par) for (ff, c), par in valeurs.items() if ff == f]
    if not lignes:
        continue
    L += [f"## {titre}", ""] + ([note, ""] if note else [])
    L += ["| Cas | " + " | ".join(f"{m} {d['moteurs'][m]}" for m in MOTEURS) + " |", "|---|" + "---|" * len(MOTEURS)]
    for c, par in lignes:
        L.append(f"| `{c}` | " + " | ".join(cellule(par.get(m, [])) for m in MOTEURS) + " |")
    L.append("")
(ICI / "RESULTATS.md").write_text("\n".join(L), encoding="utf-8")
print(f"RESULTATS.md écrit depuis {source.name} : {len(d['mesures'])} relevés, témoins {'conformes' if not echecs else 'EN ÉCHEC'}, {len(variables)} valeur(s) variable(s)")
sys.exit(1 if echecs else 0)
