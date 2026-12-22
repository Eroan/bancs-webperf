#!/usr/bin/env python3
"""Lit brut/serie.json et écrit RESULTATS.md."""
import json, sys
from pathlib import Path
ICI = Path(__file__).parent; d = json.loads((ICI / "brut" / "serie.json").read_text(encoding="utf-8"))
ko = lambda n: f"{n / 1000:.1f}".replace(".", ",")
L = ["# Résultats : poids des bibliothèques d'interface courantes", "", f"Relevé du {d['date']}, fichiers des paquets npm (et de l'archive de WooCommerce), gzip -9, Ko de 1 000 octets.", "",
     "| Famille | Bibliothèque | Version | Fichiers | Ko | Ko gzip |", "|---|---|---|---|---|---|"]
vides = []
for m in d["mesures"]:
    b = sum(x["octets"] for x in m["fichiers"].values()); g = sum(x["gzip"] for x in m["fichiers"].values())
    if not b: vides.append(m["nom"])
    det = " + ".join(f"`{f.split('/')[-1]}` {ko(x['gzip'])}" for f, x in m["fichiers"].items())
    L.append(f"| {m['famille']} | {m['nom']} | {m['version']} | {det} | {ko(b)} | {ko(g)} |")
(ICI / "RESULTATS.md").write_text("\n".join(L) + "\n", encoding="utf-8"); print("RESULTATS.md écrit"); sys.exit(1 if vides else 0)
