#!/usr/bin/env python3
"""brut/* -> RESULTATS.md ; sortie 1 si un témoin échoue."""
import statistics as st, sys
from pathlib import Path
I = Path(__file__).parent; D = {}; T = {}; ech = []; B = (I/"brut/boutique.txt").read_text().splitlines()[0]; g = lambda v: f"{v:.1f}".replace(".", ",")
V = [l.split("\t") for l in (I/"brut/versions.txt").read_text().splitlines()]
for l in (I/"brut/mesures.tsv").read_text().splitlines():
    v, p, ms, c, o, ok = l.split("\t"); D.setdefault((v, p), []).append(float(ms)); T.setdefault((v, p), set()).add(int(o))
    if c != "200" or ok != "1": ech.append(f"{v} {p} : {c} {ok}")
if (I/"brut/temoin-panier.txt").read_text() != "sans cookie 0, avec cookie 1": ech.append("panier : " + (I/"brut/temoin-panier.txt").read_text())
P = {"article": "Article", "boutique": "Boutique (16 produits)", "produit": "Produit variable", "panier": "Panier"}; m = {k: st.median(v) for k, v in D.items()}; q = lambda x: sorted(x)[int(len(x) * .9)]
for p in P:
    a = [min(T[v, p]) for v, *_ in V]
    if max(a) - min(a) > .02 * max(a): ech.append(f"{p} : tailles {a}")
L = ["# Résultats : WooCommerce de PHP 8.1 à 8.6", "", f"Série du 2026-12-23, {B}, Storefront, sans autre extension, Apache et mod_php (images officielles), OPcache de 256 Mo, JIT coupé, MariaDB 11.4 en mémoire. {len(D['8.4', 'panier'])} passages par page et par version, versions alternées à chaque requête. Premier octet, en ms.", "", "Témoins : " + ("conformes (réponses 200, mêmes pages à 2 % près, produit présent dans le panier du client et absent sans son cookie)." if not ech else "EN ÉCHEC : " + " ; ".join(sorted(set(ech))[:4])), "", "| Version | " + " | ".join(P.values()) + " | Somme | Écart avec 8.1 |", "|---|" + "---|" * 6]
s = {v: sum(m[v, p] for p in P) for v, *_ in V}
for v, c, z in V: L.append(f"| {c}" + (" (compilée en ZTS)" if z == "ZTS" else "") + " | " + " | ".join(g(m[v, p]) for p in P) + f" | {g(s[v])} | " + f"{(s[v] / s['8.1'] - 1) * 100:+.1f} %".replace(".", ",") + " |")
L += ["", "9e décile :", "", "| Version | " + " | ".join(P.values()) + " |", "|---|" + "---|" * 4] + [f"| {c} | " + " | ".join(g(q(D[v, p])) for p in P) + " |" for v, c, z in V]
(I/"RESULTATS.md").write_text("\n".join(L) + "\n"); print("\n".join(L)); sys.exit(bool(ech))
