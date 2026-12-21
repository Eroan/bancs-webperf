#!/usr/bin/env python3
"""Synthèse du banc : lit brut/<version>.json et écrit RESULTATS.md. Sort en erreur si un témoin manque."""
import json
import sys
from datetime import date
from pathlib import Path

ICI = Path(__file__).parent
V = ("0.8.1", "0.9.0", "0.10.0")
D = {v: json.loads((ICI / "brut" / f"{v}.json").read_text(encoding="utf-8")) for v in V}
cas = list(D[V[0]]["cas"])
echecs = [f"{v} : cas différents" for v in V if list(D[v]["cas"]) != cas]
for nom, attendu in (("liste d'hôtes par défaut, hôte public", 403), ("liste réglée, sans Origin", 200),
                     ("liste réglée, Origin d'un autre site", 403)):
    echecs += [f"{v} : {nom} rend {D[v]['cas'][nom]['statut']}" for v in V if D[v]["cas"][nom]["statut"] != attendu]


def cellule(c):
    s = f"`{c['statut']}`" if c["statut"] else "exception"
    if c["session"]:
        s += ", `Mcp-Session-Id` posé"
    if c["allow"]:
        s += f", `Allow: {c['allow']}`"
    if c["statut"] != 200 and c["corps"]:
        s += " : " + c["corps"].replace("|", "\\|").replace("\n", " ")
    elif c["statut"] == 200 and '"error"' in c["corps"]:
        s += ", erreur JSON-RPC : " + c["corps"].replace("|", "\\|").replace("\n", " ")
    return s


p = D[V[0]]
L = ["# Résultats : transport HTTP du SDK MCP PHP, de 0.8.1 à 0.10.0", "",
     f"Relevé du {date.today().isoformat()}, PHP {p['php']}, " + " ; ".join(
         f"{v} : classe `{D[v]['classe']}`, nyholm/psr7 {D[v]['psr7']}, nyholm/psr7-server {D[v]['psr7_server']}" for v in V) + ".", "",
     "Témoins : " + ("conformes" if not echecs else "EN ÉCHEC : " + " ; ".join(echecs)) + ".", "",
     "| Cas | " + " | ".join(V) + " |", "|---|---|---|---|"]
L += [f"| {n} | " + " | ".join(cellule(D[v]["cas"][n]) for v in V) + " |" for n in cas]
h = [n for n in cas if "host" in D[V[0]]["cas"][n]]
L += ["", "En-tête `Host` reçu par le transport : " + " ; ".join(f"{n} : `{D[V[0]]['cas'][n]['host']}`" for n in h) + ".", ""]
(ICI / "RESULTATS.md").write_text("\n".join(L), encoding="utf-8")
print("RESULTATS.md écrit : témoins " + ("conformes" if not echecs else "EN ÉCHEC"))
sys.exit(1 if echecs else 0)
