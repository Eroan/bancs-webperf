#!/usr/bin/env python3
"""brut/*.jsonl -> RESULTATS.md ; sortie 1 si un témoin échoue."""
import json, re, statistics as st, sys
from pathlib import Path
I = Path(__file__).parent; B = I/"brut"; ech = []; f = lambda v: f"{v:,.0f}".replace(",", " "); N = (1, 6, 25, 100, 300)
C = {"h1": "HTTP/1.1", "h2": "HTTP/2", "h3": "HTTP/3", "h2p": "HTTP/2, 1 % de pertes", "h3p": "HTTP/3, 1 % de pertes"}; D = {}
for c in C:
    for j in map(json.loads, (B/f"{c}.jsonl").read_text().splitlines()):
        D.setdefault((c, j["n"]), []).append(j)
        if j["modules"] != 1800 or j["protos"] != j["proto"] or j["fichiers"] != j["n"]: ech.append(f"{c} {j['n']} : {j}")
T = re.match(r"(\d+) (\d+) (\{.*\})", (B/"tailles.txt").read_text()); Z = eval(T[3]); br = (B/"h1.err").read_text().split()[1]; ng = (B/"versions.txt").read_text().split("/")[1].strip()
L = ["# Résultats : le même code en 1, 6, 25, 100 ou 300 fichiers", "", f"Série du 2026-12-23, Chrome {br}, nginx {ng}, liaison à 10 Mbit/s et 50 ms d'aller-retour, {len(D['h1', 1])} passages à cache vide. {f(int(T[1]))} octets de JavaScript, 1 800 modules ; temps du début de la navigation à l'exécution du dernier script (`defer`).", "", "Témoins : " + ("conformes (protocole de chaque réponse, 1 800 modules exécutés, nombre de fichiers)." if not ech else "EN ÉCHEC : " + " ; ".join(ech[:3])), "", "## Temps médian (ms), minimum et maximum entre parenthèses", "", "| Liaison | " + " | ".join(f"{n} fichier{'s' * (n > 1)}" for n in N) + " |", "|---|" + "---|" * len(N)]
for c in C: L.append(f"| {C[c]} | " + " | ".join(f"{f(st.median(v))} ({f(min(v))} à {f(max(v))})" for v in ([x["dcl"] for x in D[c, n]] for n in N)) + " |")
L += ["", "## Poids (octets)", "", "| | " + " | ".join(f"{n} fichier{'s' * (n > 1)}" for n in N) + " |", "|---|" + "---|" * len(N), "| Total compressé (`gzip -6`) | " + " | ".join(f(Z[n]) for n in N) + " |", "| Retéléchargé si un module change | " + " | ".join(f(Z[n] / n) for n in N) + " |"]
(I/"RESULTATS.md").write_text("\n".join(L) + "\n"); print("\n".join(L)); sys.exit(bool(ech))
