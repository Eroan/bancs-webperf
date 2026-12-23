#!/usr/bin/env python3
"""brut/*.tsv -> RESULTATS.md ; sortie 1 si un témoin échoue."""
import statistics as st, sys
from pathlib import Path
I = Path(__file__).parent; lit = lambda n: [l.split("\t") for l in (I/"brut"/n).read_text().splitlines()]; ech = []
C = lit("courts.tsv"); G = lit("longs.tsv"); P = lit("pages.tsv"); f = lambda v, d=0: f"{v:,.{d}f}".replace(",", " ").replace(".", ",")
e = lambda v, d=0: f"{f(st.median(v), d)} ({f(min(v), d)} à {f(max(v), d)})"
att = {"HTTP, un appel": "200", "HTTPS, un appel": "200", "HTTPS, cinq appels à la suite": "5", "HTTPS, cinq appels en parallèle": "5", "transient lu en base": "1"}
for d, c, ms, r in C:
    if r != att[c]: ech.append(f"{c} : {r}")
fin = int((I/"brut/finis.txt").read_text().split(":")[1]);
if fin != 12: ech.append(f"{fin} traitements finis pour 12 demandes")
for c, code, t in P:
    if code != ("301" if "sans appel" in c else "200"): ech.append(f"{c} : {code}")
V = (I/"brut/versions.txt").read_text().split("\n")
L = ["# Résultats : appels HTTP sortants de WordPress", "", f"Série du 2026-12-23, {V[0]}, {V[1]}, service en {V[2].split(': ')[1]}, base et service en conteneurs voisins.", "", "Témoins : " + ("conformes." if not ech else "EN ÉCHEC : " + " ; ".join(sorted(set(ech))[:6])), "", "## Service lent, muet ou absent (ms, trois appels)", "", "| Cas | Durée de l'appel | Résultat |", "|---|---|---|"]
for c in dict.fromkeys(x[1] for x in G):
    r = [x for x in G if x[1] == c]; L.append(f"| {c} | {e([float(x[2]) for x in r])} | {(r[0][3] or 'réponse ignorée').split(' after')[0]} |")
L += ["", f"Les douze demandes de trois secondes ont toutes été menées à terme par le service ({fin} sur 12), y compris celles que WordPress avait abandonnées.", "", "## Service rapide (ms, quinze mesures)", "", "| Cas | Service voisin | Service à 20 ms |", "|---|---|---|"]
for c in att: L.append(f"| {c} | " + " | ".join(e([float(x[2]) for x in C if x[1] == c and x[0] == d], 1) for d in ("0", "20")) + " |")
L += ["", "Le délai de 20 ms est posé sur le service ; le transient est lu dans la base, qui n'est pas retardée.", "", "## Cinq processus Apache, service muet interrogé par la page (ms)", "", "| Page | Durée |", "|---|---|"]
for c in dict.fromkeys(x[0] for x in P): L.append(f"| {c} | {e([float(x[2])*1000 for x in P if x[0] == c])} |")
(I/"RESULTATS.md").write_text("\n".join(L) + "\n"); print("\n".join(L)); sys.exit(bool(ech))
