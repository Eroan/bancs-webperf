#!/usr/bin/env python3
"""Banc : copie la bibliothèque fictive sous projet/node_modules/, compile cinq feuilles d'entrée avec la CLI de Tailwind et
note, pour chacune, si l'utilitaire du site (underline, témoin) et ceux de la bibliothèque sortent dans le CSS."""
import json
import shutil
import subprocess
from datetime import date
from pathlib import Path

ICI = Path(__file__).parent
# La bibliothèque n'existe, côté projet, que sous projet/node_modules/ : sa copie de travail (bibliotheque/) est hors du
# dossier analysé, sinon la détection automatique la lirait comme un fichier du site et le témoin serait faux.
lib = ICI / "projet" / "node_modules" / "bibliotheque-banc"
if lib.exists():
    shutil.rmtree(lib)
shutil.copytree(ICI / "bibliotheque", lib)
ENTREES = {
    "defaut, sans la bibliotheque": '@import "tailwindcss";\n',
    "defaut, feuille de la bibliotheque importee": '@import "tailwindcss";\n@import "bibliotheque-banc/index.css";\n',
    "source(none) et @source du site, feuille de la bibliotheque importee": '@import "tailwindcss" source(none);\n@source "./page.html";\n@import "bibliotheque-banc/index.css";\n',
    "source(none), @source du site et @source not du dossier de la bibliotheque": '@import "tailwindcss" source(none);\n@source "./page.html";\n@import "bibliotheque-banc/index.css";\n@source not "../node_modules/bibliotheque-banc/components";\n',
    "source(none) et @source du site, sans la bibliotheque": '@import "tailwindcss" source(none);\n@source "./page.html";\n',
}
version = json.loads((ICI / "node_modules" / "tailwindcss" / "package.json").read_text())["version"]
mesures = []
for nom, css in ENTREES.items():
    entree = ICI / "projet" / "src" / "entree.css"
    entree.write_text(css, encoding="utf-8")
    r = subprocess.run([str(ICI / "node_modules" / ".bin" / "tailwindcss"), "-i", str(entree), "-o", "-"], capture_output=True, text=True, cwd=ICI / "projet")
    if r.returncode != 0:
        raise SystemExit(f"compilation en échec ({nom}) : {r.stderr[-400:]}")
    mesures.append({"entree": nom, "css": css, "utilitaire_du_site": ".underline" in r.stdout,
                    "utilitaires_de_la_bibliotheque": "rotate-\\[17deg\\]" in r.stdout and "bg-fuchsia-500" in r.stdout, "octets": len(r.stdout.encode())})
    entree.unlink()
(ICI / "brut").mkdir(exist_ok=True)
(ICI / "brut" / "serie.json").write_text(json.dumps({"date": date.today().isoformat(), "tailwindcss": version, "mesures": mesures}, indent=1, ensure_ascii=False), encoding="utf-8")
print(f"écrit brut/serie.json ; tailwindcss {version}")
