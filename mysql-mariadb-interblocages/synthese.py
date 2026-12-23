#!/usr/bin/env python3
"""brut/*.tsv -> RESULTATS.md ; sortie 1 si un témoin échoue."""
import sys
from pathlib import Path
I = Path(__file__).parent; B = I/"brut"; ech = []; S = {"mysql": "MySQL", "mariadb": "MariaDB"}; f = lambda v: f"{v:,}".replace(",", " ")
lit = lambda n: [l.split("\t") for l in (B/n).read_text().splitlines()]; C = {s: dict(lit(f"{s}-cas.tsv")) for s in S}
v = {s: C[s]["version"].split("-")[0] for s in S}; T = {"desordre": "produits pris dans l'ordre du panier", "ordre": "produits triés par identifiant", "reprise": "ordre du panier, transaction rejouée après l'erreur 1213"}
L = ["# Résultats : interblocages et attentes de verrou", "", f"Série du 2026-12-23, MySQL {v['mysql']}, MariaDB {v['mariadb']}, réglages d'usine. Vingt clients, soixante commandes chacun, trois produits sur dix par commande.", "", "@T", "", "## 1 200 commandes simultanées sur dix produits", "", "| Base | Écriture | Commandes passées | Erreurs 1213 | Commandes perdues | Plus longue commande (ms) |", "|---|---|---|---|---|---|"]
for s in S:
    X = lit(f"{s}-charge.tsv")
    for m in T:
        r = [x for x in X if x[0] == m and x[1] != "vendus"]; vd = int([x for x in X if x[0] == m and x[1] == "vendus"][0][2]); ok, dl, p = (sum(int(x[i]) for x in r) for i in (1, 2, 3))
        if len(r) != 20 or ok + p != 1200 or vd != 3 * ok: ech.append(f"{s} {m} : {len(r)} clients, {ok}+{p}, {vd} vendus")
        L.append(f"| {S[s]} | {T[m]} | {f(ok)} | {f(dl)} | {f(p)} | {f(max(int(x[5]) for x in r))} |")
L += ["", "## Deux connexions, la première garde une transaction ouverte (attente réglée à 2 s)", "", "| Essai de la seconde | " + " | ".join(f"{S[s]} {v[s]}" for s in S) + " |", "|---|---|---|"] + [f"| {k} | " + " | ".join(C[s].get(k, "absent") for s in S) + " |" for k in C["mysql"] if k != "version"]
if not C["mysql"]["autre ligne, écriture"].startswith("réussi"): ech.append("autre ligne bloquée")
L[4] = "Témoins : " + ("conformes (stock final égal à trois fois les commandes passées)." if not ech else "EN ÉCHEC : " + " ; ".join(ech))
(I/"RESULTATS.md").write_text("\n".join(L) + "\n"); print("\n".join(L)); sys.exit(bool(ech))
