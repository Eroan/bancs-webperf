#!/usr/bin/env python3
"""Synthèse du banc : lit brut/serie-cpu1-*.json et brut/serie-cpu4-*.json et écrit RESULTATS.md (médiane [min–max]).
Sort en erreur si un témoin échoue : même nombre de résultats et même premier élément dans les quatre variantes,
second clic pris en compte, aucune tâche longue dans les variantes à worker résident. Les durées ne sont pas
contrôlées d'un passage à l'autre : elles sont données avec leur étendue et la charge du poste."""
import json
import sys
from pathlib import Path

ICI = Path(__file__).parent
VARIANTES = [("principal", "Thread principal"), ("resident", "Worker, données résidentes"), ("clone", "Worker, tableau cloné à chaque clic"), ("comlink", "Worker par Comlink, données résidentes")]
echecs = []


def med(a):
    s = sorted(x for x in a if x is not None)
    return f"{s[(len(s) - 1) // 2]} [{s[0]}–{s[-1]}]" if s else "non relevé"


L = ["# Résultats : filtrer et trier 200 000 objets au clic, thread principal ou Web Worker", ""]
for cpu in (1, 4):
    f = sorted(ICI.glob(f"brut/serie-cpu{cpu}-*.json"))
    if not f:
        sys.exit(f"série cpu{cpu} absente de brut/")
    d = json.loads(f[-1].read_text(encoding="utf-8"))
    B = d["brut"]
    c = d["chargeDuPoste"]
    etats = {(r["etat"], (r["premier"] or "")) for r in B}
    if len(etats) != 1:
        echecs.append(f"cpu x{cpu} : résultats différents selon la variante ou le passage ({len(etats)})")
    if any(r["compteur"] != "1" for r in B):
        echecs.append(f"cpu x{cpu} : second clic non pris en compte")
    if any(r["longtasks"] for r in B if r["variante"] in ("resident", "comlink")):
        echecs.append(f"cpu x{cpu} : tâche longue sur le thread principal avec un worker à données résidentes")
    L += [f"## {'Sans bridage' if cpu == 1 else 'Bridage CPU ×4 du thread principal (protocole DevTools, le worker n’est pas bridé)'}", "",
          f"Série `{f[-1].name}` du {d['date'][:10]}, {d['passages']} passages alternés par variante, Chrome {d['chrome']} sans fenêtre, "
          f"Playwright {d['playwright']}, Comlink {d['comlink']}, {d['n']} objets. Charge du poste au lancement : {c['moyenne1min']:.1f} "
          f"sur {c['coeurs']} cœurs ({c['moyenne1minApres']:.1f} à la fin). Résultat du calcul : {B[0]['etat']}, identique dans les quatre variantes.", "",
          "| Variante | INP du clic de calcul (ms) | INP du second clic (ms) | dont attente (ms) | Calcul (ms) | Clic → affichage (ms) | `postMessage` (ms) | Lecture de la réponse (ms) | Tâche longue max (ms) |", "|---|---|---|---|---|---|---|---|---|"]
    for v, lib in VARIANTES:
        r = [x for x in B if x["variante"] == v]
        L.append(f"| {lib} | {med([x['inpCalc'] and x['inpCalc']['duree'] for x in r])} | {med([x['inpCompteur'] and x['inpCompteur']['duree'] for x in r])} | "
                 f"{med([x['inpCompteur'] and x['inpCompteur']['delai'] for x in r])} | {med([x['calculMs'] for x in r])} | {med([x['clicAffiche'] for x in r])} | "
                 f"{med([x['postMessageMs'] for x in r])} | {med([x['lectureRetourMs'] for x in r])} | {med([max(x['longtasks']) if x['longtasks'] else 0 for x in r])} |")
    L.append("")
g = json.loads((ICI / "brut" / "globaux-worker.json").read_text(encoding="utf-8"))
if not g["globaux"].get("self") or g["globaux"].get("document"):
    echecs.append("globaux du worker : self absent ou document présent (témoins)")
L += ["## Objets globaux dans un worker dédié", "", f"Chrome {g['chrome']}, relevé du {g['date'][:10]} (`globaux-worker.mjs`).", "",
      "Absents : " + ", ".join(f"`{k}`" for k, v in g["globaux"].items() if not v) + ".", "",
      "Présents : " + ", ".join(f"`{k}`" for k, v in g["globaux"].items() if v) + ".", ""]
L.insert(2, "Témoins : " + ("conformes" if not echecs else "EN ÉCHEC : " + " ; ".join(echecs)) + ". « non relevé » : aucune entrée Event Timing de plus de 16 ms pour ce clic.")
L.insert(3, "")
(ICI / "RESULTATS.md").write_text("\n".join(L), encoding="utf-8")
print("RESULTATS.md écrit : témoins " + ("conformes" if not echecs else "EN ÉCHEC"))
for e in echecs:
    print("  -", e)
sys.exit(1 if echecs else 0)
