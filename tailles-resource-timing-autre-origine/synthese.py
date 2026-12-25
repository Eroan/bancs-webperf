#!/usr/bin/env python3
"""Lit brut/serie.json, vérifie les témoins, écrit RESULTATS.md."""
import json, sys
d = json.load(open("brut/serie.json", encoding="utf-8"))
LIB = {"meme-origine": "même origine (témoin)", "sans-en-tete": "autre origine, aucun en-tête", "tao": "`Timing-Allow-Origin` seul",
       "cors-sans-attribut": "CORS servi, image sans `crossorigin`", "cors-attribut": "CORS servi, image avec `crossorigin`",
       "tao-cors-sans-attribut": "les deux en-têtes, image sans `crossorigin`", "tao-cors-attribut": "les deux en-têtes, image avec `crossorigin`",
       "fetch-cors": "CORS servi, `fetch()`, sans `Timing-Allow-Origin`"}
moteurs = list(d["versions"]); out = []; varie = 0
def valeurs(m, c):
    v = {(r.get("encode"), r.get("decode"), r.get("transfert")) for r in d["releves"] if r["moteur"] == m and r["cas"] == c}
    return v
for m in moteurs:
    for e, dc, t in valeurs(m, "meme-origine"):
        if not (e == d["octets"]["encode"] and dc == d["octets"]["decode"]):
            sys.exit(f"TÉMOIN NON CONFORME : {m} {e} {dc}")
for c in LIB:
    lig = []
    for m in moteurs:
        v = valeurs(m, c)
        if len(v) > 1: varie += 1
        lig.append(" ou ".join(" / ".join("absent" if x is None else str(x) for x in t) for t in sorted(v, key=str)))
    out.append(f"| {LIB[c]} | " + " | ".join(lig) + " |")
t = f"""# Résultats : tailles de Resource Timing pour une ressource d'une autre origine

Fichier produit par `synthese.py`. Série du {d['date']}, {len(d['releves'])} relevés, trois passages par moteur ; cas dont la valeur varie d'un passage à l'autre : {varie}.

Ressource : {d['octets']['decode']} octets décodés, {d['octets']['encode']} transmis en gzip. Chaque case : `encodedBodySize` / `decodedBodySize` / `transferSize`.

| Cas | """ + " | ".join(f"{m} {d['versions'][m]}" for m in moteurs) + " |\n|---|" + "---|" * len(moteurs) + "\n" + "\n".join(out) + "\n"
open("RESULTATS.md", "w", encoding="utf-8").write(t); print(t)
