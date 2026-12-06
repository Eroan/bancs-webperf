#!/usr/bin/env python3
"""Synthèse du banc loaf-attribution-crossorigin-iframe : imprime RESULTATS.md depuis deux séries (isolée, non isolée)."""
import json, os, sys
series = [json.load(open(f)) | {"_f": os.path.basename(f)} for f in sys.argv[1:]]

def frames(x):
    return (x or {}).get("frames") or []

def resume(x):
    """(nombre de frames >= 150 ms, scripts de ces frames) d'une lecture LoAF."""
    fs = [f for f in frames(x) if f["duree"] >= 150]
    return len(fs), [s for f in fs for s in f["scripts"]]

def verdict(lecture, script, fonction, position):
    n, sc = resume(lecture)
    if script is None:  # attendu : aucune frame
        return n == 0
    if script == "":    # attendu : frame sans script
        return n >= 1 and sc == []
    return n >= 1 and len(sc) == 1 and sc[0]["sourceURL"].endswith(script) and fonction(sc[0]["sourceFunctionName"]) and position(sc[0]["sourceCharPosition"])

vide, nom = (lambda v: v == ""), (lambda v: v == "traiterClic")
moins1, positif = (lambda v: v == -1), (lambda v: v >= 0)
L = ["# Résultats : attribution Long Animation Frames, script sans `crossorigin` et composant en iframe\n",
     "Protocole : `PROTOCOLE.md`. Clic réel sur un bouton dont l'écouteur `traiterClic` occupe 150 ms le thread principal ; "
     "entrées `long-animation-frame` de 100 ms ou plus lues après le clic. Origines : A `http://127.0.0.1:<port A>` (pages), "
     "B `http://localhost:<port B>` (autre site), C `http://127.0.0.1:<port C>` (même site que A).\n"]
for d in series:
    P = d["passages"]; N = len(P)
    iso = d["isolation"] == "--site-per-process"
    L += [f"## Série `{d['_f']}` : {d['isolation']}\n",
          f"{d['date'][:10]}, {d['navigateur']} (sans affichage), {N} passages, navigateur et profil neufs à chaque passage (charge au départ : {d.get('charge')}).\n",
          "Témoins :\n",
          f"- clic reçu (compteur à 1) : {sum(all((p[k]['page'] or {}).get('clics') == 1 for k in ['/sans', '/avec', '/meme-origine']) and all((p[k].get('iframe') or {}).get('clics') == 1 for k in ['/parent', '/parent-meme-site']) for p in P)}/{N} passages",
          f"- iframe lue par : " + "; ".join(sorted({f'{k} : ' + p[k]['iframe_lue_par'] for p in P for k in ['/parent', '/parent-meme-site']})), "",
          "| Page, contexte lu | Attendu | Conforme |", "|---|---|---|"]
    cas = [("`/sans`, page", "frame attribuée à `tiers.js` de B, fonction vide, position -1", lambda p: verdict(p["/sans"]["page"], "localhost:<port B>/tiers.js", vide, moins1)),
           ("`/avec`, page", "frame attribuée à `tiers.js` de B, `traiterClic`, position ≥ 0", lambda p: verdict(p["/avec"]["page"], "localhost:<port B>/tiers.js", nom, positif)),
           ("`/meme-origine` (témoin), page", "frame attribuée à `tiers.js` de A, `traiterClic`, position ≥ 0", lambda p: verdict(p["/meme-origine"]["page"], "127.0.0.1:<port A>/tiers.js", nom, positif))]
    if iso:
        cas += [("`/parent` (iframe d'un autre site), page parente", "aucune frame", lambda p: verdict(p["/parent"]["page"], None, None, None)),
                ("`/parent` (iframe d'un autre site), iframe", "frame attribuée à `iframe.js` de B, `traiterClic`, position ≥ 0", lambda p: verdict(p["/parent"]["iframe"], "localhost:<port B>/iframe.js", nom, positif))]
    else:
        cas += [("`/parent` (iframe d'un autre site), page parente", "frame sans script", lambda p: verdict(p["/parent"]["page"], "", None, None)),
                ("`/parent` (iframe d'un autre site), iframe", "aucune frame", lambda p: verdict(p["/parent"]["iframe"], None, None, None))]
    cas += [("`/parent-meme-site` (iframe de même site), page parente", "frame sans script", lambda p: verdict(p["/parent-meme-site"]["page"], "", None, None)),
            ("`/parent-meme-site` (iframe de même site), iframe", "aucune frame", lambda p: verdict(p["/parent-meme-site"]["iframe"], None, None, None))]
    for nomc, att, f in cas:
        L.append(f"| {nomc} | {att} | {sum(bool(f(p)) for p in P)}/{N} |")
    p0 = P[0]
    L += ["", "Premier passage, frames de 150 ms ou plus (durée arrondie, scripts) :", "", "```json",
          json.dumps({k: {c: [{"duree": f["duree"], "scripts": [{x: s[x] for x in ("sourceURL", "sourceFunctionName", "sourceCharPosition", "invoker")} for s in f["scripts"]]} for f in frames(p0[k].get(c)) if f["duree"] >= 150]
                          for c in ("page", "iframe") if c in p0[k]} for k in ["/sans", "/avec", "/meme-origine", "/parent", "/parent-meme-site"]}, ensure_ascii=False, indent=1), "```", ""]
open("RESULTATS.md", "w").write("\n".join(L) + "\n")
print("\n".join(L))
