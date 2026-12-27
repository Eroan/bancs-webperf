#!/usr/bin/env python3
"""Synthèse du banc prestashop-isbot-versions : imprime RESULTATS.md depuis brut/serie-*.jsonl."""
import glob, json, os, sys
src = sys.argv[1] if len(sys.argv) > 1 else sorted(glob.glob("brut/serie-*.jsonl"))[-1]
lignes = [json.loads(l) for l in open(src)]
meta, cas = lignes[-1], lignes[:-1]
V = ["8.2.9", "9.2.2", "9.3"]
mot = {"r": "robot", "v": "visiteur"}
L = ["# Résultats : `Connection::isBot()` de PrestaShop 8.2.9, 9.2.2 et 9.3 (non publiée) face aux mêmes agents\n",
     f"Série `{os.path.basename(src)}`, PHP {meta['php']} ; 9.3 lue au commit `b2385f7` de `develop`. Protocole : `PROTOCOLE.md`.\n", "## Témoins\n"]
ok = True
for c in cas:
    if "témoin" in c["nom"]:
        v = c["obtenu"] == c["attendu"]; ok &= v
        L.append(f"- {'OK' if v else 'ÉCHEC'} : {c['nom']}")
if not ok: L.append("\n**Série invalide : un témoin a échoué.**")
L += ["", "## Verdicts\n", "| Agent | 8.2.9 | 9.2.2 | 9.3 | Conforme à l'attendu |", "|---|---|---|---|---|"]
for c in cas:
    L.append(f"| {c['nom']} | " + " | ".join(mot[c["obtenu"][v]] for v in V) + f" | {'oui' if c['obtenu'] == c['attendu'] else 'NON'} |")
n = sum(c["obtenu"][v] == c["attendu"][v] for c in cas for v in V)
L.append(f"\n{n}/{len(cas) * 3} verdicts conformes à l'attendu écrit avant la série.\n")
L += ["## Agents utilisés\n"] + [f"- {c['nom']} : `{c['agent']}`" for c in cas]
open("RESULTATS.md", "w").write("\n".join(L) + "\n")
print("\n".join(L))
