#!/usr/bin/env python3
"""brut/* -> RESULTATS.md ; sortie 1 si un témoin échoue."""
import json, statistics as st, sys
from pathlib import Path
I = Path(__file__).parent; D = {}; ech = []; V = (I/"brut/versions.txt").read_text().split("\n"); g = lambda v: f"{v:.1f}".replace(".", ","); f = lambda v: f"{v:,.0f}".replace(",", " ")
for j in map(json.loads, (I/"brut/mesures.jsonl").read_text().splitlines()): D.setdefault((j["src"], j["f"], j["ed"], j.get("borne", 0)), []).append(j)
n = len(D["24mp.jpg", "jpeg", "GD", 0]); m = lambda v, k: st.median(x[k] for x in v)
for k, v in D.items():
    if len(v) != n: ech.append(f"{k} : {len(v)} passages")
    for x in v:
        if "echec" not in x and (len(x["tailles"]) != 7 or x["type"] != "image/" + x["f"]): ech.append(f"{k} : {x['tailles']} {x['type']}")
im = dict(l.split() for l in (I/"brut/images.txt").read_text().splitlines()); nom = lambda e, b: e + (f", borné à {b} Mo" if b else "")
L = ["# Résultats : fabriquer les tailles d'une photo dans WordPress, avec GD ou Imagick", "", f"Série du 2026-12-23, {V[0]}, {V[1]}, GD {V[2]}, {V[3]}, deux cœurs, {n} passages par cas, un processus PHP neuf à chaque fois. Sept images produites (six tailles et l'original réduit à 2 560 px), réglages d'usine de WordPress, `memory_limit` porté à 256 Mo par WordPress.", "", "Témoins : " + ("conformes (sept images, format demandé)." if not ech else "EN ÉCHEC : " + " ; ".join(ech[:3])), ""]
for s, t in (("24mp.jpg", "24 mégapixels"), ("48mp.jpg", "48 mégapixels")):
    L += [f"## Photo de {t} (6 000 × 4 000" + ")" * (s == "24mp.jpg") if s == "24mp.jpg" else f"## Photo de {t} (8 000 × 6 000)", "", f"Fichier d'origine : {f(int(im[s]))} octets.", "", "| Sortie | Bibliothèque | Durée (s) | Mémoire comptée par PHP (Mo) | Mémoire réelle ajoutée au processus (Mo) | Poids des sept images (Ko) |", "|---|---|---|---|---|---|"]
    for (a, fm, e, b), v in D.items():
        if a != s: continue
        L.append(f"| {fm.upper() if fm != 'webp' else 'WebP'} | {nom(e, b)} | " + (f"échec : {v[0]['echec'].split(' (')[0]} | | | |" if "echec" in v[0] else f"{g(m(v, 's'))} | {f(m(v, 'php'))} | {f(m(v, 'ram'))} | {f(sum(v[0]['tailles'].values()) / 1000)} |"))
    L.append("")
(I/"RESULTATS.md").write_text("\n".join(L).rstrip() + "\n"); print("\n".join(L)); sys.exit(bool(ech))
