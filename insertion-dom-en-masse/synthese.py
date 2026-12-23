#!/usr/bin/env python3
"""brut/mesures.json -> RESULTATS.md ; sortie 1 si un témoin échoue."""
import json, statistics as st, sys
from pathlib import Path
I = Path(__file__).parent; J = json.loads((I/"brut/mesures.json").read_text()); D = J["out"]; ech = []
f = lambda v, d=1: f"{v:.{d}f}".replace(".", ","); e = lambda v, d=1: f"{f(st.median(v), d)} ({f(min(v), d)} à {f(max(v), d)})" if v else "absent"
for x in D:
    if x["cartes"] != x["n"] or x["liens"] != x["n"] or not x["iso"]: ech.append(f"{x['nom']} {x['cas']} : {x['cartes']} cartes")
for k in {x["nom"] for x in D}:
    for n in (24, 1000):
        if len({x["ht"] for x in D if x["nom"] == k and x["n"] == n}) != 1: ech.append(f"{k} {n} : hauteurs différentes")
cas = list(dict.fromkeys(x["cas"] for x in D if x["n"] == 1000)); cas = sorted(cas, key=lambda c: st.median(x["script"] + x["rendu"] for x in D if x["cas"] == c and x["n"] == 1000 and x["nom"] == "chrome" and x["taux"] == 1))
N = {"chrome": "Chrome", "firefox": "Firefox", "webkit": "WebKit"}; g = lambda k, c, n, t, q: [q(x) for x in D if x["nom"] == k and x["cas"] == c and x["n"] == n and x["taux"] == t]
tot = lambda x: x["script"] + x["rendu"]; scr = lambda x: x["script"]
L = ["# Résultats : insérer mille cartes dans la page", "", "Série du 2026-12-23, " + ", ".join(f"{N[k]} {v}" for k, v in J["ver"].items()) + ", Mac ARM. Une carte : huit éléments.", "", "Témoins : " + ("conformes." if not ech else "EN ÉCHEC : " + " ; ".join(sorted(set(ech))[:6])), "", "## Mille cartes, script puis style et mise en page (ms, médiane et étendue)", "", "| Écriture | Chrome | Firefox | WebKit | Chrome, processeur ralenti 4 fois |", "|---|---|---|---|---|"]
for c in cas: L.append(f"| `{c}` | " .replace("`", "") + " | ".join(e(g(k, c, 1000, 1, tot)) for k in N) + f" | {e(g('chrome', c, 1000, 4, tot), 0)} |")
L += ["", "## Mille cartes, script seul (ms)", "", "| Écriture | Chrome | Firefox | WebKit |", "|---|---|---|---|"] + [f"| {c} | " + " | ".join(e(g(k, c, 1000, 1, scr)) for k in N) + " |" for c in cas]
L += ["", "## Vingt-quatre cartes, script puis style et mise en page (ms)", "", "| Écriture | Chrome | Firefox | WebKit |", "|---|---|---|---|"] + [f"| {c} | " + " | ".join(e(g(k, c, 24, 1, tot), 2) for k in N) + " |" for c in cas]
L += ["", "## Ce qui survit à l'ajout d'un paragraphe dans un bloc déjà rempli", "", "| Navigateur | Écriture | Écouteur du bouton | Texte saisi | Focus |", "|---|---|---|---|---|"]
for k, v in J["pertes"].items():
    for q, nom in (("plus", "innerHTML +="), ("adjacent", "insertAdjacentHTML")): p = v[q]; L.append(f"| {N[k]} | {nom} | {'conservé' if p['clics'] else 'perdu'} | {'conservé' if p['saisie'] else 'perdu'} | {'conservé' if p['focus'] == 's' else 'perdu'} |")
(I/"RESULTATS.md").write_text("\n".join(L) + "\n"); print("\n".join(L)); sys.exit(bool(ech))
