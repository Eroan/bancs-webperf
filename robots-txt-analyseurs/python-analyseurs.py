#!/usr/bin/env python3
"""Verdicts de urllib.robotparser (fichier de chaque étiquette de CPython, vendor/cpython/) et de Protego sur cas.tsv.
Une ligne JSON par verdict sur la sortie standard."""
import importlib.util, json, sys
from pathlib import Path
from protego import Protego
import protego

ici = Path(__file__).parent
cas = [l.split("\t") for l in (ici / "cas.tsv").read_text().splitlines() if l and not l.startswith("#")]
def sortie(analyseur, f, jeton, chemin, ok):
    print(json.dumps({"analyseur": analyseur, "fichier": f, "jeton": jeton, "chemin": chemin, "verdict": "ALLOWED" if ok else "DISALLOWED"}))
for fichier in sorted((ici / "vendor/cpython").glob("robotparser-*.py"), key=lambda p: tuple(int(x) for x in p.stem.split("-")[1].split("."))):
    v = fichier.stem.split("-")[1]
    spec = importlib.util.spec_from_file_location(f"rp_{v.replace('.', '_')}", fichier); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    for f, jeton, chemin, _ in cas:
        rp = m.RobotFileParser(); rp.parse((ici / "temoins" / f).read_text().splitlines())
        sortie(f"urllib.robotparser {v}", f, jeton, chemin, rp.can_fetch(jeton, "https://exemple.com" + chemin))
vp = getattr(protego, "__version__", None) or __import__("importlib.metadata").metadata.version("protego")
for f, jeton, chemin, _ in cas:
    sortie(f"Protego {vp}", f, jeton, chemin, Protego.parse((ici / "temoins" / f).read_text()).can_fetch("https://exemple.com" + chemin, jeton))
print(json.dumps({"python_hote": sys.version.split()[0]}))
