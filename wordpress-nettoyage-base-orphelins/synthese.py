import re
from pathlib import Path
B = Path(__file__).parent; t = (B / "brut/sortie.txt").read_text()
def bloc(n): return dict(l.split("\t") for l in t.split(f"## {n}\n")[1].splitlines()[1:6])
a, b, c = bloc("avant"), bloc("après WP-CLI"), bloc("après SQL")
L = ["# Résultats", "", t.splitlines()[0] + " ; MariaDB " + re.search(r"from (\S+?)-MariaDB", t)[1] + ".", "",
     "| Lignes | Avant | Après WP-CLI | Après SQL |", "|---|---|---|---|"] + [f"| {k} | {a[k]} | {b[k]} | {c[k]} |" for k in a]
L += ["", "Témoins relus à la fin (statut du contenu, sa méta, statut du commentaire, sa méta, transient valide) : " + t.split("## témoins\n")[1].strip().replace(" | ", ", ") + "."]
(B / "RESULTATS.md").write_text("\n".join(L) + "\n")
