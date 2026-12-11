#!/usr/bin/env python3
"""Synthèse du banc gtm-variables-et-clics : imprime RESULTATS.md (Markdown) à partir d'un dossier de série.
Usage : python3 synthese.py brut/serie-<horodatage> > brut/serie-<horodatage>/RESULTATS.md
Chaque chiffre repris ailleurs (wiki, rapport) doit figurer dans cette sortie."""
import json
import statistics
import sys
from pathlib import Path

d = Path(sys.argv[1])
comptes = json.loads((d / "comptes.json").read_text(encoding="utf-8"))
serie = json.loads((d / "serie.json").read_text(encoding="utf-8"))


def med(v):
    v = sorted(v)
    if not v:
        return "—"
    m = statistics.median(v)
    return f"{m:.0f} [{v[0]:.0f}, {v[-1]:.0f}]"


print(f"# Résultats : {d.name}\n")
print(f"- Partie A : Chrome {comptes['chrome']}, sans bridage, {len({r['passage'] for r in comptes['res']})} passages")
print(f"- Partie B : Chrome {serie['chrome']}, processeur ×{serie['taux']}, {serie['passages']} passages par variante")
cal = d / "calibrage.txt"
if cal.exists():
    for ligne in cal.read_text(encoding="utf-8").splitlines():
        if ligne.startswith("TAUX 460 "):   # « TAUX <cible> <taux> (indice <i>) »
            print(f"- Calibrage du même lancement : cible 460, taux ×{ligne.split()[2]}, {' '.join(ligne.split()[3:]).strip('()')}")
        if ligne.startswith("BI_X1 "):
            print(f"- Indice à ×1 : {ligne.split()[1]}")
print("- Page de la partie B : 1 000 liens, boutons `#action` et `#temoin`")
sha = (d / "SHA256SUMS-gtm")
if sha.exists():
    empreinte = sha.read_text().split()[0]
    print(f"- gtm.js : `{empreinte}`")
    import hashlib
    g = Path(__file__).parent / "vendor" / "tiers" / "gtm.js"
    if g.exists() and hashlib.sha256(g.read_bytes()).hexdigest() == empreinte:
        src = g.read_text(encoding="utf-8")
        res = src[src.index('"tags":'):src.index('"predicates":')]
        print(f"- Conteneur réel (variante `gtm-reel`) : {res.count(chr(34) + 'tag_id' + chr(34))} balises (`tag_id` de `data.resource.tags`)")
    else:
        print("- Conteneur réel : nombre de balises non relu (gtm.js local absent ou différent de celui de la série)")
hotes = sorted({h for r in comptes["res"] + serie["res"] for h in r["hotes_bloques"]})
print(f"- Hôtes externes coupés (aucun appel sorti) : {', '.join(hotes) if hotes else 'aucun'}\n")

print("## Partie A : exécutions d'une variable JavaScript personnalisée\n")
print("| Cas | Après chargement | Après `e1` | Après `e2` | Événements traités (balise du cas) | Constance sur les passages |")
print("|---|---|---|---|---|---|")
par_cas = {}
for r in comptes["res"]:
    par_cas.setdefault(r["cas"], []).append(r)
for cas, lignes in par_cas.items():
    def total(x):
        return sum(x["n"].values())
    sig = {(total(l["apres_chargement"]), total(l["apres_e1"]), total(l["apres_e2"])) for l in lignes}
    a, b, c = sorted(sig)[0]
    ev = lignes[0]["apres_e2"].get("ev")
    print(f"| {cas} | {a} | {b} | {c} | {', '.join(ev) if ev else '—'} | {'identique' if len(sig) == 1 else 'INCONSTANT ' + str(sorted(sig))} |")
lu = {l["cas"]: l["apres_chargement"]["lu"] for l in comptes["res"] if l["apres_chargement"]["lu"]}
print(f"\nTémoin du montage (`window.__lu`) : {json.dumps(lu, ensure_ascii=False)}\n")

print("## Partie B : démarrage et clic\n")
ret = [r for r in serie["res"] if not r["rejets"]]
rej = [r for r in serie["res"] if r["rejets"]]
print(f"Passages retenus : {len(ret)}/{len(serie['res'])}")
for r in rej:
    print(f"- rejeté : passage {r['passage']} {r['variante']} : {' ; '.join(r['rejets'])}")
print()
variantes = list(dict.fromkeys(r["variante"] for r in serie["res"]))
base = statistics.median([r["ScriptDuration"] for r in ret if r["variante"] == "sans-gtm"] or [0])
print("Durées en ms, médiane [min, max] sur les passages retenus.\n")
print("| Variante | n | ScriptDuration | dont au-delà de `sans-gtm` (médiane) | Scripts gtm.js dans les LoAF | Plus longue frame bloquante | Traitement du clic (3 clics) | Durée Event Timing, clics 2 et 3 | Présentation, clics 2 et 3 | Témoin : traitement moins le plus long clic action |")
print("|---|---|---|---|---|---|---|---|---|---|")
for v in variantes:
    L = [r for r in ret if r["variante"] == v]
    if not L:
        print(f"| {v} | 0 | — | — | — | — | — | — | — | — |")
        continue
    sd = [r["ScriptDuration"] for r in L]
    trait = [c["traitement"] for r in L for c in r["clics"][:3]]
    dur = [c["duree"] for r in L for c in r["clics"][1:3]]
    pres = [c["presentation"] for r in L for c in r["clics"][1:3]]
    et = [r["ecartTemoin"] for r in L if r.get("ecartTemoin") is not None]
    print(f"| {v} | {len(L)} | {med(sd)} | {statistics.median(sd) - base:.0f} | {med([r['loafGtm'] for r in L])} | {med([r['loafMaxBlocking'] for r in L])} | {med(trait)} | {med(dur)} | {med(pres)} | {med(et)} |")
ex = {}
for r in ret:
    for k, n in r["executionsVariable"].items():
        ex.setdefault((r["variante"], k), set()).add(n)
print("\nExécutions de la variable par passage (4 clics : 3 `#action` + témoin) : "
      + ", ".join(f"{v}/{k} = {sorted(n)}" for (v, k), n in ex.items()))
vis = sorted({len(l["apres_chargement"]["evenements"]) for l in comptes["res"]})
print(f"Partie A : événements visibles dans `dataLayer` après chargement : {vis}\n")
evts = {r["variante"]: ",".join(r["evenements"]) for r in ret if r["variante"] != "sans-gtm"}
print("\nÉvénements de la couche de données à `load` + 3 s : " + "; ".join(f"{v} : {e}" for v, e in evts.items()))
