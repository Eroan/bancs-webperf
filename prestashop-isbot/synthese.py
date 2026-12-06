#!/usr/bin/env python3
"""Synthèse du banc prestashop-isbot : imprime RESULTATS.md depuis brut/serie-*.jsonl."""
import glob, json, os, sys
src = sys.argv[1] if len(sys.argv) > 1 else sorted(glob.glob("brut/serie-*.jsonl"))[-1]
lignes = [json.loads(l) for l in open(src)]
meta = lignes[-1]; cas = lignes[:-1]
t = {c["nom"]: c for c in cas}
temoins = [
    ("Googlebot reconnu comme robot (témoin positif)", t["Googlebot (témoin positif)"]["obtenu"] is True),
    ("Chrome ordinaire non reconnu (témoin négatif)", t["Chrome ordinaire (témoin négatif)"]["obtenu"] is False),
    ("agents de Lighthouse lus dans les fichiers de Lighthouse (non vides)", all(c["agent"] for c in cas if c["nom"].startswith("Lighthouse"))),
]
ok = sum(1 for c in cas if c["obtenu"] == c["attendu"])
L = ["# Résultats : `Connection::isBot()` de PrestaShop 9.2.1 face aux agents récents\n",
     f"Série `{os.path.basename(src)}`, PHP {meta['php']}, liste de PrestaShop datée « {meta['commentaire_liste']} » "
     "dans son commentaire. Protocole : `PROTOCOLE.md`.\n", "## Témoins\n"]
L += [f"- {'OK' if v else 'ÉCHEC'} : {n}" for n, v in temoins]
L.append("")
if not all(v for _, v in temoins):
    L.append("**Série invalide : un témoin a échoué.**\n")
L += ["## Verdicts\n", "| Agent | Attendu | `isBot()` | Conforme |", "|---|---|---|---|"]
for c in cas:
    L.append(f"| {c['nom']} | {'robot' if c['attendu'] else 'visiteur'} | {'robot' if c['obtenu'] else 'visiteur'} | {'oui' if c['obtenu'] == c['attendu'] else 'NON'} |")
L.append(f"\n{ok}/{len(cas)} verdicts conformes à l'attendu écrit avant la série.\n")
L += ["## Agents utilisés\n"] + [f"- {c['nom']} : `{c['agent']}`" for c in cas]
open("RESULTATS.md", "w").write("\n".join(L) + "\n")
print("\n".join(L))
