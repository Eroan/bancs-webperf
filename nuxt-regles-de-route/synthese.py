"""Écrit RESULTATS.md à partir de brut/serie.txt et brut/exemples.txt."""
import re
from pathlib import Path

t = Path("brut/serie.txt").read_text()
S = dict(re.findall(r"^## ([^\n]+)\n(.*?)(?=^## |\Z)", t, re.S | re.M))
u = lambda m, x, d="absent": (re.search(m, x, re.M | re.I) or [None, d])[1].strip()
o = ["# Résultats : règles de route de Nuxt sous un serveur Node", "", t.split("\n")[0] + ". Durée de `swr` et `isr` : 5 s.", "",
     "## En-tête et fraîcheur", "",
     "| Page | `Cache-Control` | Heure rendue, 1 s après | 6 s après la 1re lecture | Lecture suivante |", "|---|---|---|---|---|"]
P = {k: v for k, v in S.items() if "heure rendue" in v}
for k, v in P.items():
    sans = "absente du HTML" in v
    x = ["sans objet"] * 3 if sans else [u(r"1 s après (\S+)", v), u(r"6 s après : (\S+)", v), u(r"lecture suivante : (\S+)", v)]
    o.append(f"| `{k}` | {u(r'^cache-control: (.+)$', v)} | " + " | ".join(x) + " |")
o += ["", "« identique » : même heure que la lecture de référence, la page vient d'un cache ou du build.", "", "## HTML et JavaScript servis", "",
      "| Page | HTML (octets) | `<h1>` dans le HTML | Fichiers JavaScript référencés | Octets | gzip -6 |", "|---|---|---|---|---|---|"]
for k, v in P.items():
    m = re.search(r"HTML (\d+) octets ; JavaScript référencé : (\d+) fichier\(s\), (\d+) octets, (\d+) en gzip -6 ; h1 dans le HTML : (\d+)", v)
    o.append(f"| `{k}` | {m[1]} | {m[5]} | {m[2]} | {m[3]} | {m[4]} |")
for k in ("fichier /_nuxt/", "/_payload.json"):
    o += ["", f"## {k}", "", "```text", S[k].strip(), "```"]
e = Path("brut/exemples.txt")
if e.exists():
    o += ["", "## Exemples publiés dans la fiche", "", "`app-exemples/`, versions dans `package-lock.json`.", "", "```text", e.read_text().strip(), "```"]
Path("RESULTATS.md").write_text("\n".join(o) + "\n")
print("\n".join(o))
