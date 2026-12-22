"""Lit brut/journal.txt et écrit RESULTATS.md : une ligne par visite, les lignes « # » en commentaire."""
from pathlib import Path

R = Path(__file__).resolve().parent
L = (R / "brut/journal.txt").read_text().splitlines()
o = ["# Résultats", "", "Produit par `synthese.py` depuis `brut/journal.txt`.", ""]
o += ["- " + l for l in L if l.startswith("TÉMOIN")]
o += ["", "| Extension | Visite | Code HTTP | Page entière (`</html>`) | Témoin de l'extrait sain dans la page |", "|---|---|---|---|---|"]
o += [l for l in L if l.startswith("| ")]
o += ["", "## Messages et relevés", "", "```"] + [l for l in L if l.startswith(("#", "TÉMOIN"))] + ["```"]
(R / "RESULTATS.md").write_text("\n".join(o) + "\n")
print("\n".join(o))
