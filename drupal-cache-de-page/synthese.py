"""Écrit RESULTATS.md à partir de brut/serie-<nom>.txt. Les temps de réponse (T2, T4, T6) sont écartés : pris machine occupée."""
import re
from pathlib import Path

TITRES = {"versions": "Versions", "réglages": "Réglages de sortie d'usine", "T0": "Page anonyme, réglages d'usine",
          "T1": "Durée navigateur et proxy à 900 s", "T3": "Fraîcheur après modification d'un contenu",
          "T4": "Visiteur connecté", "T5": "Agrégation des CSS et des JavaScript", "T7": "Commandes d'exploitation",
          "T8": "Commandes publiées dans la fiche", "maintenance": "Maintenance et pages en cache", "T9": "Image d'un article", "robots.txt": "robots.txt, .htaccess et modules Apache"}
o = ["# Résultats : caches de Drupal", "",
     "Site neuf, profil standard, MariaDB 11.8, Apache (image Docker officielle). Relevés tels quels ; temps de réponse non publiés."]
for nom in ("12", "11"):
    f = Path(f"brut/serie-{nom}.txt")
    if not f.exists():
        continue
    S = re.findall(r"^### ([^\n]+)\n(.*?)(?=^### |\Z)", f.read_text(), re.S | re.M)
    o += ["", f"## Drupal {nom}"]
    for k, v in S:
        t = next((x for c, x in TITRES.items() if k.startswith(c)), None)
        if t is None:
            continue
        l = []
        for x in v.strip().split("\n"):
            if "TTFB" in x or re.fullmatch(r"0\.\d+", x):
                continue
            l.append(x.rstrip())
        o += ["", f"### {t}", "", "```text", *l, "```"]
f = Path("brut/complement-12.txt")
if f.exists():
    o += ["", "## Complément, Drupal 12 et Drush 15"]
    for k, v in re.findall(r"^### ([^\n]+)\n(.*?)(?=^### |\Z)", f.read_text(), re.S | re.M):
        o += ["", f"### {k}", "", "```text", v.strip(), "```"]
Path("RESULTATS.md").write_text("\n".join(o) + "\n")
print(len(o), "lignes")
