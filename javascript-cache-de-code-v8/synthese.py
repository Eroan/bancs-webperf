#!/usr/bin/env python3
"""brut/mesures.json -> RESULTATS.md ; sortie 1 si un témoin échoue."""
import json, statistics as st, sys
from pathlib import Path
I = Path(__file__).parent; J = json.loads((I/"brut/mesures.json").read_text()); D = J["out"]; ech = []; f = lambda v: f"{v:.1f}".replace(".", ","); n = lambda v: f"{v:,}".replace(",", " ")
e = lambda v: f"{f(st.median(v))} ({f(min(v))} à {f(max(v))})"
def code(r):
    lu = [d["a"].get("consumedCacheSize") for x in r for d in x["detail"] if d["a"].get("consumedCacheSize")]; pr = [d["a"].get("producedCacheSize") for x in r for d in x["detail"] if d["a"].get("producedCacheSize")]
    s = []
    if lu: s.append(f"lu ({n(round(st.median(lu)/1000))} Ko{', complet' if any(d["a"].get("cacheKind") == "full" for x in r for d in x["detail"]) else ''}, {sum(any(d['a'].get('consumedCacheSize') for d in x['detail']) for x in r)} sur {len(r)})")
    if pr: s.append(f"produit ({n(round(st.median(pr)/1000))} Ko, {sum(any(d['a'].get('producedCacheSize') for d in x['detail']) for x in r)} sur {len(r)})")
    return ", ".join(s) or "aucun"
N = [("stable", "fichier, adresse stable"), ("version", "fichier, `?v=` changé à chaque visite"), ("enligne", "même code en ligne dans le HTML"), ("sw", "fichier mis en cache par un Service Worker à l'installation"), ("swfil", "fichier mis en cache par le Service Worker à la première demande"), ("petit", f"fichier de {J['tailles']['/petit.js']} octets")]
R = lambda c, v: [x for x in D if x["cas"] == c and x["visite"] == v]
L = ["# Résultats : cache de code de V8 et indices de compilation", "", f"Série du 2026-12-23, Chrome {J['version']}, processeur ralenti 4 fois, {len(R('stable', 1))} passages. Paquet : jQuery, Swiper, Chart.js et GSAP minifiés, {n(J['tailles']['/paquet.js'])} octets.", "", "", "## Quatre visites de suite", "", "| Cas | Visite | Évaluation sur le fil principal (ms) | dont compilation (ms) | Code compilé en cache |", "|---|---|---|---|---|"]
for c, nom in N:
    for v in (1, 2, 3, 4):
        r = R(c, v); L.append(f"| {nom} | {v} | {e([x['evalue'] for x in r])} | {f(st.median(x['compile'] for x in r))} | {code(r)} |")
L += ["", f"## Commentaire `//# allFunctionsCalledOnLoad`, première visite, 1 500 fonctions ({n(J['tailles']['/appelees.js'])} octets)", "", "| Fonctions appelées au chargement | Commentaire | Évaluation, fil principal (ms) | Compilation en arrière-plan (ms) |", "|---|---|---|---|"]
for c, a, i in (("appelees", "toutes", "non"), ("appelees-indice", "toutes", "oui"), ("inutiles", "aucune", "non"), ("inutiles-indice", "aucune", "oui")):
    r = R(c, 1); L.append(f"| {a} | {i} | {e([x['evalue'] for x in r])} | {e([x['fond'] for x in r])} |")
if any(d["a"].get("consumedCacheSize") for x in R("stable", 1) for d in x["detail"]): ech.append("code en cache dès la première visite")
if any(x["evalue"] == 0 for x in D): ech.append("évaluation non relevée")
if not any(d["a"].get("consumedCacheSize") for x in R("stable", 4) for d in x["detail"]): ech.append("aucun code lu à la quatrième visite d'une adresse stable")
L[4] = "Témoins : " + ("conformes." if not ech else "EN ÉCHEC : " + " ; ".join(ech)) + "\n"
(I/"RESULTATS.md").write_text("\n".join(L) + "\n"); print("\n".join(L)); sys.exit(bool(ech))
