#!/usr/bin/env python3
"""Banc fonttools-table-name-defaut : poids du woff2 produit par la recette du wiki (instance wght 300 à 800 dans les
limites de la police, opsz figé à 14, plage occidentale large, liste de fonctionnalités de la recette) avec le défaut
de fontTools pour la table name (identifiants 0 à 255 depuis 4.69.0) et avec --name-IDs=0,1,2,3,4,5,6 (ancien défaut).
head.modified figé, et non recalculé à l'enregistrement (recalcTimestamp), pour écarter le bruit d'horodatage. Une ligne JSON par police."""
import io, json, os, sys
import fontTools
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools import subset

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "vendor", "polices")
U = "U+0020-007E,U+00A0-00FF,U+0100-017F,U+0301,U+1E9E,U+2010,U+2013-2014,U+2018-201A,U+201C-201E,U+2022,U+2026,U+2039-203A,U+20AC,U+2122"
FEAT = "kern,liga,clig,calt,rlig,frac,ccmp,locl,rvrn,mark"

def woff2(nom, name_ids):
    f = TTFont(os.path.join(D, nom + ".ttf"))
    axes = {a.axisTag: (a.minValue, a.maxValue) for a in f["fvar"].axes}
    lim = {"wght": (max(300, axes["wght"][0]), min(800, axes["wght"][1]))}
    if "opsz" in axes: lim["opsz"] = 14
    f = instancer.instantiateVariableFont(f, lim)
    b = io.BytesIO(); f.save(b); b.seek(0); f = TTFont(b)
    o = subset.Options(); o.layout_features = FEAT.split(","); o.flavor = "woff2"
    if name_ids is not None: o.name_IDs = name_ids
    s = subset.Subsetter(options=o); s.populate(unicodes=subset.parse_unicodes(U)); s.subset(f)
    f["head"].modified = 0x0
    f.recalcTimestamp = False          # sans cela, l'enregistrement réécrit head.modified à l'heure courante
    ids = sorted({r.nameID for r in f["name"].names})
    out = io.BytesIO(); subset.save_font(f, out, o)
    return len(out.getvalue()), ids, out.getvalue()

print(json.dumps({"fonttools": fontTools.version, "python": sys.version.split()[0]}))
for nom in ("Oswald", "Lora", "Bitter", "Montserrat", "Inter"):
    a, ida, ba = woff2(nom, None)
    a2, _, ba2 = woff2(nom, None)          # témoin de reproductibilité : même entrée, mêmes octets
    b, idb, _ = woff2(nom, [0, 1, 2, 3, 4, 5, 6])
    print(json.dumps({"police": nom, "defaut_octets": a, "defaut_ids": ida, "ancien_octets": b, "ancien_ids": idb,
                      "reproductible": ba == ba2, "licence_gardee": 13 in ida and 14 in ida}))
