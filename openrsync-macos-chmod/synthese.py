#!/usr/bin/env python3
"""Lit brut/macos.txt et brut/debian.txt, écrit RESULTATS.md."""
from pathlib import Path
I = Path(__file__).parent
lire = lambda n: (I / "brut" / n).read_text().splitlines()
m, d = lire("macos.txt"), lire("debian.txt")
L = ["# Résultats : `rsync --chmod`, openrsync de macOS contre rsync de Debian", "",
     f"macOS {lire('macos-version.txt')[0]} : `{m[0]}`. Debian 13 : `{d[0]}`. Source : fichier en 600, dossier en 700.", "",
     "| Options | `--chmod=` | macOS : sortie | macOS : fichier / dossier | Debian : sortie | Debian : fichier / dossier |", "|---|---|---|---|---|---|"]
for a, b in zip(m[1:], d[1:], strict=True):
    x, y = a.split("|"), b.split("|")
    assert x[:2] == y[:2]
    L.append(f"| `{x[0]}` | `{x[1]}` | {x[2]}{' (' + x[5] + ')' if x[5] else ''} | {x[3]} / {x[4]} | {y[2]} | {y[3]} / {y[4]} |")
if m[1].split("|")[3] != "600" or d[1].split("|")[3] != "600":
    raise SystemExit("TÉMOIN EN ÉCHEC")
(I / "RESULTATS.md").write_text("\n".join(L) + "\n")
print("\n".join(L))
