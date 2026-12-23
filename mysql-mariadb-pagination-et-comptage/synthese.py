#!/usr/bin/env python3
"""brut/*.tsv -> RESULTATS.md ; sortie 1 si un témoin échoue."""
import sys
from pathlib import Path
I = Path(__file__).parent; B = I/"brut"; ech = []; S = {"mysql": "MySQL", "mariadb": "MariaDB"}; D = {}; V = {}
g = lambda v: (f"{v:.1f}" if v < 100 else f"{v:,.0f}").replace(",", " ").replace(".", ",")
for s in S:
    a, b = (B/f"{s}-table.tsv").read_text().split("\t"); V[s] = (a.split("-")[0], b.strip())
    for l in (B/f"{s}.tsv").read_text().splitlines(): c, o, t, h, n = l.split("\t"); D[s, c, o] = (float(t), h, int(n))
O = ["0", "1000", "10000", "100000", "890000"]; f = lambda n: f"{int(n):,}".replace(",", " ")
for s in S:
    for o in O:
        if len({D[s, c, o][1] for c in ("OFFSET", "identifiants puis lignes", "repère", "repère en couple") if (s, c, o) in D}) != 1: ech.append(f"{s} {o} : pages différentes")
if any(D["mysql", c, ""][1] != D["mariadb", c, ""][1] for c in ("COUNT table", "COUNT index", "COUNT sans index", "CALC")): ech.append("comptages différents")
L = ["# Résultats : pagination profonde et comptage sur un million de lignes", "", "Série du 2026-12-23, " + ", ".join(f"{S[s]} {V[s][0]} (table de {V[s][1]} Mo)" for s in S) + ", tout en mémoire (buffer pool de 2 Go), 900 000 lignes répondent au filtre. Médiane de sept exécutions, en ms, temps vu par PHP.", "", "Témoins : " + ("conformes (chaque écriture rend les mêmes dix lignes)." if not ech else "EN ÉCHEC : " + " ; ".join(ech))]
N = {"OFFSET": "`LIMIT 10 OFFSET n`", "identifiants puis lignes": "identifiants d'abord, lignes ensuite (jointure)", "repère": "repère : `cree <= ? AND (cree < ? OR id < ?)`", "repère en couple": "repère : `(cree, id) < (?, ?)`"}
for s in S: L += ["", f"## Dix lignes, {S[s]} {V[s][0]} (ms)", "", "| Écriture | " + " | ".join(f"après {f(o)} lignes" if o != "0" else "première page" for o in O) + " |", "|---|" + "---|" * 5] + [f"| {N[c]} | " + " | ".join(g(D[s, c, o][0]) if (s, c, o) in D else "sans objet" for o in O) + " |" for c in N]
C = {"COUNT table": "`COUNT(*)` de toute la table", "COUNT index": "`COUNT(*)` filtré sur une colonne indexée (900 000 lignes)", "COUNT sans index": "`COUNT(*)` filtré sur une colonne sans index", "COUNT borné": "comptage arrêté à 1 001 lignes", "CALC": "`SQL_CALC_FOUND_ROWS` et la première page"}
L += ["", "## Compter (ms)", "", "| Requête | " + " | ".join(f"{S[s]} {V[s][0]}" for s in S) + " |", "|---|---|---|"] + [f"| {t} | " + " | ".join(g(D[s, c, ""][0]) for s in S) + " |" for c, t in C.items()] + ["", "Lignes annoncées par `information_schema.tables` pour 1 000 000 réelles : " + ", ".join(f"{S[s]} {f(D[s, 'estimation', ''][1])}" for s in S) + "."]
L += ["", "## Plans des deux écritures du repère (`plans.sh`, 100 000 lignes)", "", "```", (B/"plans.txt").read_text().strip(), "```", "", "`key_len` à 87 octets : statut et date servent à se placer dans l'index ; à 82, le statut seul."]
(I/"RESULTATS.md").write_text("\n".join(L) + "\n"); print("\n".join(L)); sys.exit(bool(ech))
