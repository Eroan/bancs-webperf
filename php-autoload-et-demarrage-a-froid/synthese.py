#!/usr/bin/env python3
"""brut/*.tsv -> RESULTATS.md ; sortie 1 si un témoin échoue."""
import statistics as st, sys
from pathlib import Path
I = Path(__file__).parent; ech = []; f = lambda v, d=0: f"{v:,.{d}f}".replace(",", " ").replace(".", ","); e = lambda v, d=0: f"{f(st.median(v), d)} ({f(min(v), d)} à {f(max(v), d)})"
A = [l.split("\t") for l in (I/"brut/autoload.tsv").read_text().splitlines()]; F = [l.split("\t") for l in (I/"brut/froid.tsv").read_text().splitlines()]
V = (I/"brut/versions.txt").read_text().splitlines(); fic = (I/"brut/fichiers.txt").read_text().splitlines()[0].split(" : ")[1]
if {x[2] for x in A} != {"448500"}: ech.append("somme des 300 classes")
if {x[2] for x in F} != {"200"}: ech.append("codes de l'accueil")
if fic.startswith("0 "): ech.append("cache sur disque vide")
L = ["# Résultats : autoload de Composer, préchargement et premier affichage après un redémarrage de PHP", "", f"Série du 2026-12-23, {V[1]} (FPM, un processus), {V[2]}, {V[0]}, disque local rapide, pages de code déjà en mémoire.", "", "Témoins : " + ("conformes." if not ech else "EN ÉCHEC : " + " ; ".join(ech)), "", "## Charger 300 classes sur 3 000 (µs, 150 pages)", "", "| Autoload | Contrôle des dates des fichiers | Durée |", "|---|---|---|"]
for k in dict.fromkeys((x[0], x[1]) for x in A): L.append(f"| {k[0]} | {k[1].split(' : ')[-1].replace('1', 'à chaque page').replace('0', 'jamais') if '2 s' not in k[1] else 'toutes les 2 s'} | {e([float(x[3])*1000 for x in A if (x[0], x[1]) == k])} |")
L += ["", "## Accueil de WordPress après un redémarrage de PHP-FPM (ms, quinze redémarrages)", "", "| OPcache | Première page | Quatrième page |", "|---|---|---|"]
for k in dict.fromkeys(x[0] for x in F): L.append(f"| {k} | " + " | ".join(e([float(x[3])*1000 for x in F if x[0] == k and x[1] == r]) for r in ("première", "quatrième")) + " |")
L += ["", f"Cache sur disque après ces pages : {fic.replace(",", " fichiers,")}."]
R = [l.split("|") for l in (I/"brut/perime.txt").read_text().splitlines()]; D = {(x[0], x[1], x[2]): x[3] for x in R if len(x) == 4}; K = [("1", "/oc", "à chaque page, avec cache sur disque"), ("0", "/oc", "jamais, avec cache sur disque"), ("0", "", "jamais, sans cache sur disque")]
et = ["sans rien faire", "après opcache_reset()", "après redémarrage de PHP-FPM", "dossier vidé, puis redémarrage"]
if D[("1", "/oc", et[0])] != "nouveau" or D[("0", "", et[1])] != "nouveau" or D[("0", "", et[0])] != "ancien": ech.append("péremption")
L += ["", "## Code servi après modification d'un fichier", "", "| Contrôle des dates | " + " | ".join(et) + " |", "|---|---|---|---|---|"] + [f"| {n} | " + " | ".join(D[(a, b, x)] for x in et) + " |" for a, b, n in K]
L += ["", "## Démarrage de PHP-FPM avec `opcache.preload`", "", "| Liste de préchargement | Démarrage |", "|---|---|"] + [f"| {x[1]} | {'réussi' if x[2] == 'code 0' else 'refusé (' + x[2] + ')'} |" for x in R if x[0] == "prechargement"]
L[4] = "Témoins : " + ("conformes." if not ech else "EN ÉCHEC : " + " ; ".join(ech))
(I/"RESULTATS.md").write_text("\n".join(L) + "\n"); print("\n".join(L)); sys.exit(bool(ech))
