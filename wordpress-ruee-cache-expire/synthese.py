#!/usr/bin/env python3
"""brut/* -> RESULTATS.md ; sortie 1 si un témoin échoue."""
import json, statistics as st, sys
from pathlib import Path
I = Path(__file__).parent; D = {j["m"]: j["L"] for j in map(json.loads, (I/"brut/charge.jsonl").read_text().splitlines())}; R = {a: int(b) for a, b in (l.split("\t") for l in (I/"brut/recalculs.tsv").read_text().splitlines())}; ech = []
f = lambda v: f"{v:,.0f}".replace(",", " "); V = (I/"brut/versions.txt").read_text().split("\n")
N = {"temoin": "témoin : page sans le bloc", "simple": "`get_transient()`, sinon calcul", "attente": "un seul calcule, les autres attendent", "ancien": "un seul calcule après sa réponse, les autres reçoivent l'ancienne valeur", "fonction": "le même principe par la fonction `awp_valeur_tenue()` (verrou `GET_LOCK()`)", "tache": "une tâche planifiée calcule toutes les 3 s, les pages lisent"}
for m, L in D.items():
    if any(x[1] != 200 for x in L): ech.append(f"{m} : {sum(x[1] != 200 for x in L)} réponses en erreur")
if R["temoin"] or not R["simple"]: ech.append("recalculs du témoin")
q = lambda L, p: sorted(x[0] for x in L)[min(len(L) - 1, int(len(L) * p))]
T = ["# Résultats : bloc coûteux dont le cache expire sous vingt visiteurs", "", f"Série du 2026-12-23, {V[0]}, {V[1]} (FPM, vingt processus, deux cœurs), transients en base. Bloc de 400 ms de processeur gardé 3 s ; vingt visiteurs pendant 12 s, 100 ms entre deux pages.", "", "Témoins : " + ("conformes." if not ech else "EN ÉCHEC : " + " ; ".join(ech)), "", "| Écriture | Calculs en 12 s | Pages servies | Médiane (ms) | 95e centile (ms) | Plus longue (ms) | Âge maximal de la valeur (s) |", "|---|---|---|---|---|---|---|"]
for m in N: L = D[m]; T.append(f"| {N[m]} | {R[m]} | {f(len(L))} | {f(q(L, .5))} | {f(q(L, .95))} | {f(max(x[0] for x in L))} | " + ("sans objet" if m == "temoin" else f"{max(x[2] for x in L):.1f}".replace(".", ",")) + " |")
T += ["", "## Aucune valeur en base, vingt visiteurs en même temps", "", f"`awp_valeur_tenue()` : {R['froid']} calcul, attente la plus longue {f(max(x[0] for x in D['froid']))} ms."]
(I/"RESULTATS.md").write_text("\n".join(T) + "\n"); print("\n".join(T)); sys.exit(bool(ech))
