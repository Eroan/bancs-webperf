#!/usr/bin/env python3
"""Lit brut/, écrit RESULTATS.md."""
import json
from pathlib import Path

ICI = Path(__file__).parent
B = ICI / "brut"
L = ["# Résultats : `opcache.file_update_protection` et sonde OPcache gardée", "", f"PHP {(B / 'version.txt').read_text().strip()}, image officielle `php:8.4-apache` (mod_php).", "",
     "## Fichier tout juste écrit", "", "| `file_update_protection` | Cas | En cache | Lectures servies par le cache |", "|---|---|---|---|"]
for l in (B / "protection.tsv").read_text(encoding="utf-8").splitlines():
    p, cas, j = l.split("\t")
    d = json.loads(j)
    if d["protection"] != p:
        raise SystemExit(f"RÉGLAGE NON APPLIQUÉ : {p} attendu, {d['protection']} lu")
    L.append(f"| {p} s | {cas} | {'oui' if d['en_cache'] else 'non'} | {d['lectures_servies']} |")
L += ["", "## Sonde gardée (`sonde.php`), seconde lecture", "", "```", (B / "sonde.txt").read_text(encoding="utf-8").strip(), "```"]
(ICI / "RESULTATS.md").write_text("\n".join(L) + "\n", encoding="utf-8")
print("\n".join(L))
