#!/usr/bin/env python3
"""Lit brut/<image>.txt et écrit RESULTATS.md. Sortie 1 : témoin absent ou état manquant."""
import re, sys
from pathlib import Path
ICI = Path(__file__).parent; ech = []; L = ["# Résultats : Elementor et la feuille complète des styles de blocs", ""]
BLOC = "block-library/style.min.css"; fr = lambda o: f"{o / 1000:.1f}".replace(".", ",")
for image in ("7.1.5-php8.4-apache", "7.2-php8.4-apache"):
    lignes = (ICI / "brut" / f"{image}.txt").read_text(encoding="utf-8").splitlines(); etats = []
    tete = lignes[0].lstrip("# "); elem = next((l for l in lignes if l.startswith("# Elementor")), "")
    if not tete.endswith("témoin 1"): ech.append(f"{image} : page en blocs sans son texte")
    if "ELEMENTOR OK" not in elem: ech.append(f"{image} : page Elementor non enregistrée")
    for l in lignes[1:]:
        if l.startswith("#"): continue
        if "|" in l and not l.startswith(" "):
            e, p, code, v = l.split("|"); etats.append([e, p, v, []])
            if code != "200": ech.append(f"{image} {e} {p} : HTTP {code}")
        elif m := re.match(r"\s+(\d+)\s+(\d+)\s+(\S+)$", l): etats[-1][3].append((int(m[1]), int(m[2]), m[3]))
        else: ech.append(f"{image} : ligne illisible « {l} »")
    if len(etats) != 5: ech.append(f"{image} : {len(etats)} états sur 5")
    L += [f"## {tete.split(' ; adresse')[0]} ; {elem.lstrip('# ').split(' ;')[0]}", "", "| État | Page | Tampon, chargement à la demande | Feuille complète des blocs | Feuilles locales | CSS local compressé | CSS local brut |", "|---|---|---|---|---|---|---|"]
    for e, p, v, f in etats:
        loc = [x for x in f if not x[2].startswith("http")]; b = [x for x in loc if BLOC in x[2]]
        L.append(f"| {e} | {p} | `{v}` | {'oui, ' + fr(b[0][0]) + ' Ko compressés, ' + fr(b[0][1]) + ' Ko bruts' if b else 'non'} | {len(loc)} | {fr(sum(x[0] for x in loc))} Ko | {fr(sum(x[1] for x in loc))} Ko |")
    a, b = ([x[2] for x in s[3]] for s in etats if s[1] == "elementor")
    L += ["", f"Page Elementor : ordre des feuilles {'identique' if a == b else 'changé'} avec le correctif.", ""]
L.insert(2, "Témoins : " + ("conformes." if not ech else "EN ÉCHEC : " + " ; ".join(ech))); L.insert(3, "")
(ICI / "RESULTATS.md").write_text("\n".join(L), encoding="utf-8"); print("\n".join(L)); sys.exit(1 if ech else 0)
