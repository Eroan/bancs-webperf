#!/usr/bin/env python3
"""Lit la dernière brut/serie-*.json (ou l'argument), juge les témoins, écrit RESULTATS.md. Code 1 : témoin en échec."""
import json, sys
from pathlib import Path
ICI = Path(__file__).parent
src = Path(sys.argv[1]) if len(sys.argv) > 1 else sorted((ICI / "brut").glob("serie-*.json"))[-1]
d = json.loads(src.read_text(encoding="utf-8")); M = d["mesures"]; S = d["survol"]
pl = lambda l: f"{min(l)} à {max(l)}" if min(l) != max(l) else f"{l[0]}"
def col(nom, champ, T=None): return [x[champ] for x in M[nom] if T is None or x["T"] == T]
def tache(nom): return [x["tache"]["fin"] - x["tache"]["debut"] for x in M[nom]]
ecart = [x["attente"] - (x["tache"]["fin"] - x["recuA"]) for x in M["boucle"] if x["T"] == 1100]
E = []
def att(n, ok):
    if not ok: E.append(n)
att("cible touchée à chaque tap", all(x["cibleTouchee"] for l in M.values() for x in l))
att("tâche connue de 400 ms", all(395 <= t <= 430 for t in tache("boucle")))
med = lambda l: sorted(l)[len(l) // 2]
att("attente confirmée par l'horloge de la page, à 5 ms près", all(x["evenement"] == "pointerdown" for x in M["boucle"] if x["T"] == 1100) and all(abs(x["attente"] - x["attenteVueParLaPage"]) <= 5 for l in M.values() for x in l if x["evenement"] == "pointerdown"))
att("attente jamais plus courte que le reste de la tâche (5 ms de tolérance)", all(e >= -5 for e in ecart))
att("attente égale au reste de la tâche en médiane, à 40 ms près", abs(med(ecart)) <= 40)
att("page au repos : attente sous 60 ms", all(a < 60 for a in col("boucle", "attente", 3000)))
att("infobulles créées au démarrage : 30, 30, 0", [set(x["tache"]["infobulles"] for x in M[k]) for k in ("defaut", "observateurCoupe", "differe")] == [{30}, {30}, {0}])
att("survol : infobulle visible dans les deux cas", S["defaut"]["apres"]["visibles"] == S["differe"]["apres"]["visibles"] == 1 and S["differe"]["avant"]["creees"] == 0)
n = len(M["defaut"])
L = ["# Résultats : INP d'un tap pendant le chargement, protip", "", f"Série `{src.name}` du {d['date'][:10]}, {n} passages par cas ({sum(x['T'] == 1100 for x in M['boucle'])} pour l'instrument), {d['chrome']}, processeur ralenti ×8. Charge du poste : {d['charge']['debut']:.1f} au départ, {d['charge']['fin']:.1f} à la fin.", "",
 "Témoins : " + ("conformes." if not E else "EN ÉCHEC : " + " ; ".join(E) + "."), "",
 "## Instrument, sur une tâche connue de 400 ms lancée à 1 000 ms", "", "| Tap | Retard d'horodatage (ms) | Attente (ms) | INP du tap (ms) |", "|---|---|---|---|",
 f"| `Input.dispatchTouchEvent` à 1 100 ms | {pl(col('boucle','retardHorodatage',1100))} | {pl(col('boucle','attente',1100))} | {pl(col('boucle','inp',1100))} |",
 f"| `Input.synthesizeTapGesture` à 1 100 ms | {pl(col('boucleGesteSynthetise','retardHorodatage'))} | {pl(col('boucleGesteSynthetise','attente'))} | {pl(col('boucleGesteSynthetise','inp'))} |",
 f"| `Input.dispatchTouchEvent` à 3 000 ms | {pl(col('boucle','retardHorodatage',3000))} | {pl(col('boucle','attente',3000))} | {pl(col('boucle','inp',3000))} |", "",
 f"Attente moins reste de la tâche, à 1 100 ms : {pl(sorted(ecart))} ms sur {len(ecart)} passages.", "",
 "## protip 1.4.21, 30 infobulles, page de 1 000 cartes", "", "| Démarrage | Infobulles créées au démarrage | Durée de la tâche (ms) |", "|---|---|---|"]
for k, t in (("defaut", "`$.protip()`"), ("observateurCoupe", "`$.protip({ observer: false })`"), ("differe", "`differe.js` (observateur coupé, création à la demande)")):
    L.append(f"| {t} | {M[k][0]['tache']['infobulles']} | {pl(tache(k))} |")
L += ["", f"Survol d'une infobulle : visible par défaut comme avec `differe.js` ({S['differe']['avant']['creees']} créée avant le survol, {S['differe']['apres']['creees']} après).", ""]
(ICI / "RESULTATS.md").write_text("\n".join(L), encoding="utf-8")
print(src.name, "témoins", "conformes" if not E else "EN ÉCHEC : " + " ; ".join(E)); sys.exit(1 if E else 0)
