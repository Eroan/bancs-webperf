#!/usr/bin/env python3
"""brut/* -> RESULTATS.md ; sortie 1 si un témoin échoue."""
import statistics as st, sys
from pathlib import Path
I = Path(__file__).parent; D = {}; ech = []; V = (I/"brut/versions.txt").read_text().split("\n"); g = lambda v: f"{v:.1f}".replace(".", ",")
for l in (I/"brut/mesures.tsv").read_text().splitlines():
    n, ms, o, c, ok = l.split("\t"); D.setdefault(n, []).append(float(ms))
    if c != "200" or (ok == "1") != (not n.startswith("ext") and n != "page d'accueil"): ech.append(f"{n} : {c} {ok}")
E = [n for n in D if not n.startswith("ext")]; E.sort(key=lambda n: st.median(D[n])); a = st.median(D["page d'accueil"]); q = lambda v: sorted(v)[int(len(v) * .9)]
L = ["# Résultats : points d'entrée de WordPress et coût des extensions", "", f"Série du 2026-12-23, {V[0]} (thème par défaut), {V[1]} avec OPcache, MariaDB 11.4 sur le même hôte, {len(D['REST'])} passages par cas, une requête à la fois, ordre tiré au sort.", "", "Témoins : " + ("conformes (même valeur rendue par chaque point d'entrée, réponses 200)." if not ech else "EN ÉCHEC : " + " ; ".join(ech[:3])), "", "## Rendre une option en JSON, selon le point d'entrée (premier octet, ms)", "", "| Point d'entrée | Médiane | 9e décile |", "|---|---|---|"] + [f"| {n} | {g(st.median(D[n]))} | {g(q(D[n]))} |" for n in E]
G = {"vide": "un fichier vide", "crochets": "dix fonctions accrochées qui ne font rien", "options": "une option absente lue à `init`", "classes": "vingt classes chargées et instanciées (500 méthodes)"}
L += ["", "## Temps ajouté à la page d'accueil par des extensions fabriquées (ms, médianes)", "", f"Page d'accueil sans extension : {g(a)} ms.", "", "| Chaque extension contient | 20 extensions | 50 extensions | 100 extensions |", "|---|---|---|---|"] + [f"| {G[k]} | " + " | ".join(f"{st.median(D[f'ext {k} {n}']) - a:+.1f}".replace(".", ",") for n in (20, 50, 100)) + " |" for k in G]
(I/"RESULTATS.md").write_text("\n".join(L) + "\n"); print("\n".join(L)); sys.exit(bool(ech))
