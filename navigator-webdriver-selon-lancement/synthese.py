#!/usr/bin/env python3
"""Synthèse du banc : lit brut/serie.json et écrit RESULTATS.md. Témoin : le drapeau
--disable-blink-features=AutomationControlled doit rendre navigator.webdriver faux ; sinon la lecture ne distingue rien."""
import json
import re
import sys
from pathlib import Path

ICI = Path(__file__).parent
d = json.loads((ICI / "brut" / "serie.json").read_text(encoding="utf-8"))
M = d["mesures"]
if not M:
    sys.exit("série vide")
temoin = [m for m in M if "AutomationControlled" in m["cas"]]
echecs = [] if temoin and temoin[0]["webdriver"] is False else ["le témoin (AutomationControlled désactivé) ne rend pas navigator.webdriver faux"]
L = ["# Résultats : `navigator.webdriver` dans un Chrome sans fenêtre, selon l'outil qui le lance", "",
     f"Série du {d['date'][:10]}, chrome-launcher {d['chromeLauncher']}, Playwright {d['playwright']}.", "",
     "Témoin : " + ("conforme" if not echecs else "EN ÉCHEC : " + echecs[0]) + ".", "",
     "| Lancement | Navigateur | `navigator.webdriver` | Fenêtre (`outerWidth` × `outerHeight`) | `visibilityState` |", "|---|---|---|---|---|"]
for m in M:
    nav = re.search(r"(Headless)?Chrome/[\d.]+", m["agent"]).group(0)
    L.append(f"| {m['cas']} | {nav} | {'vrai' if m['webdriver'] else 'faux'} | {m['fenetre'][0]} × {m['fenetre'][1]} | {m['visibilite']} |")
L.append("")
(ICI / "RESULTATS.md").write_text("\n".join(L), encoding="utf-8")
print("RESULTATS.md écrit : témoin " + ("conforme" if not echecs else "EN ÉCHEC"))
sys.exit(1 if echecs else 0)
