#!/usr/bin/env python3
"""Synthèse du banc fonttools-table-name-defaut : imprime RESULTATS.md depuis brut/serie-*.jsonl."""
import glob, json, os, sys
src = sys.argv[1] if len(sys.argv) > 1 else sorted(g for g in glob.glob("brut/serie-*.jsonl") if "echec" not in g)[-1]
X = [json.loads(l) for l in open(src)]; m, P = X[0], X[1:]
temoins = [("deux sorties identiques octet pour octet pour la même entrée (head.modified figé)", all(p["reproductible"] for p in P)),
           ("ancien défaut : aucun identifiant standard au-delà de 6 (7 à 255) ; ceux de 256 et plus, référencés par fvar et STAT, restent dans les deux cas", all(not any(7 <= i <= 255 for i in p["ancien_ids"]) for p in P))]
L = ["# Résultats : table `name` gardée par défaut par fontTools, poids du woff2\n",
     f"Série `{os.path.basename(src)}`, fontTools {m['fonttools']}, Python {m['python']}. Protocole : `PROTOCOLE.md`.\n", "## Témoins\n"]
L += [f"- {'OK' if v else 'ÉCHEC'} : {n}" for n, v in temoins]
L += ["", "## Par police\n", "| Police | Défaut (octets) | `--name-IDs=0,1,2,3,4,5,6` (octets) | Écart (octets) | Écart (%) | Licence (13, 14) gardée par défaut | Identifiants gardés par défaut |", "|---|---|---|---|---|---|---|"]
ec = []
for p in P:
    d = p["defaut_octets"] - p["ancien_octets"]; ec.append((d, d / p["ancien_octets"] * 100))
    L.append(f"| {p['police']} | {p['defaut_octets']} | {p['ancien_octets']} | {d:+} | {d / p['ancien_octets'] * 100:+.1f} | {'oui' if p['licence_gardee'] else 'non'} | {', '.join(map(str, p['defaut_ids']))} |")
L.append(f"\nÉcart de {min(e for e, _ in ec):+} à {max(e for e, _ in ec):+} octets, {max(abs(x) for _, x in ec):.1f} % au plus en valeur absolue.\n")
open("RESULTATS.md", "w").write("\n".join(L) + "\n")
print("\n".join(L))
