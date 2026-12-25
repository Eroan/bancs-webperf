#!/usr/bin/env python3
"""Lit la série la plus récente de brut/ (ou celle passée en argument) et écrit RESULTATS.md.
Sort en erreur sur un écart aux attendus, un passage manquant ou un relevé qui varie d'un passage à l'autre."""
import json
import sys
from pathlib import Path

ICI = Path(__file__).parent
series = sorted((ICI / "brut").glob("serie-*.json"), key=lambda f: json.loads(f.read_text(encoding="utf-8"))["date"])
if len(sys.argv) < 2 and not series:
    sys.exit("aucune série dans brut/")
source = Path(sys.argv[1]) if len(sys.argv) > 1 else series[-1]
d = json.loads(source.read_text(encoding="utf-8"))
MUET = "sans réponse"
REFERENCE = {"doublon-puis-valide-commit": "abort [1]", "doublon-puis-valide-sans-commit": "abort [1]",
             "valide-puis-doublon-commit": "abort [1]", "morceau-de-blob": "taille 3, contenu 234",
             "morceau-copie": "taille 3, contenu 234", "curseur-reecriture": "1,2,3", "curseur-ajout-en-fin": "1,2,3,4,5"}
ECARTS = {("disque", "firefox", "doublon-puis-valide-commit"): "complete [1,2]",
          ("ordinaire", "firefox", "doublon-puis-valide-commit"): "complete [1,2]",
          ("disque", "webkit", "morceau-de-blob"): "taille 3, contenu 0123456789",
          ("ordinaire", "webkit", "morceau-de-blob"): MUET, ("ordinaire", "webkit", "morceau-copie"): MUET,
          ("disque", "chrome", "curseur-ajout-en-fin"): "1,2,3,4"}
LIBELLE = {"doublon-puis-valide-commit": "clé en double, puis clé valide, puis `commit()`",
           "doublon-puis-valide-sans-commit": "même suite, sans `commit()`",
           "valide-puis-doublon-commit": "clé valide, puis clé en double, puis `commit()`",
           "morceau-de-blob": "`blob.slice(2, 5)` écrit par un worker, relu après sa fin",
           "morceau-copie": "même morceau, copié par `arrayBuffer()` avant l'écriture",
           "curseur-reecriture": "`cursor.update()` sans changement, curseur sur un index",
           "curseur-ajout-en-fin": "enregistrement ajouté au dernier pas du curseur"}
MOTEURS, PROFILS = ("chrome", "firefox", "webkit"), {"disque": "Profil sur disque (`launchPersistentContext`)",
                                                     "ordinaire": "Contexte ordinaire (`newContext()`)"}
par, versions = {}, {}
for m in d["mesures"]:
    par.setdefault((m["profil"], m["moteur"], m["cas"]), []).append(m["valeur"])
    versions[m["moteur"]] = m["version"]
echecs, variables, blocs = [], [], []
for profil, titre in PROFILS.items():
    blocs += [f"## {titre}", "", "| Cas | Spécification | Chrome | Firefox | WebKit |", "|---|---|---|---|---|"]
    for cas, ref in REFERENCE.items():
        cellules = []
        for moteur in MOTEURS:
            v = par.get((profil, moteur, cas), [])
            if len(v) != d["passages"]:
                echecs.append(f"{profil}/{moteur}/{cas} : {len(v)} passage(s) sur {d['passages']}")
            if len(set(v)) > 1:
                variables.append(f"{profil}/{moteur}/{cas}")
            attendu = ECARTS.get((profil, moteur, cas), ref)
            if any(x != attendu for x in v):
                echecs.append(f"{profil}/{moteur}/{cas} : écart à l'attendu")
            lu = " ou ".join(sorted(set(v))) or "absent"
            cellules.append(lu if lu == ref else f"**{lu}**")
        blocs.append(f"| {LIBELLE[cas]} | {ref} | " + " | ".join(cellules) + " |")
    blocs.append("")
bilan = "Tous les relevés sont conformes aux attendus du protocole" if not echecs else "ÉCARTS : " + " ; ".join(echecs)
stable = "identiques d'un passage à l'autre" if not variables else "variables : " + ", ".join(variables)
L = ["# Résultats : quatre écarts d'IndexedDB entre moteurs", "",
     f"Série `{source.name}` du {d['date'][:10]}, {d['passages']} passages par case, Playwright {d['playwright']}, macOS, sans fenêtre : "
     + ", ".join(f"{m} {versions[m]}" for m in MOTEURS) + ".", "",
     f"Fichier produit par `synthese.py`. {bilan}, relevés {stable}. En gras : ce qui s'écarte de la spécification.", "", *blocs]
(ICI / "RESULTATS.md").write_text("\n".join(L), encoding="utf-8")
print(f"RESULTATS.md écrit : {len(echecs)} écart(s), {len(variables)} relevé(s) variable(s)")
sys.exit(1 if echecs or variables else 0)
