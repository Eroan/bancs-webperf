"""Écrit RESULTATS.md à partir de brut/releve.json (curl) et de brut/serie-*.json (Chromium), s'ils existent."""
import glob, json, statistics as st

n = lambda v: f"{v:,.0f}".replace(",", " ")
plage = lambda v: f"{n(st.median(v))} ({n(min(v))} à {n(max(v))})"

d = json.load(open("brut/releve.json"))
familles = list(dict.fromkeys(r["f"] for r in d["R"]))
o = ["# Résultats : poids de modèles publics de constructeurs de sites", "", f"## Sans navigateur (curl), {d['date']}", "",
     "Cinq modèles par constructeur, page d'accueil : médiane (minimum à maximum). Ko = 1 000 octets.", "",
     "| Constructeur | HTML transféré, Ko | HTML décompressé, Ko | Part du HTML en CSS, % | Fichiers JavaScript référencés | JavaScript référencé, transféré, Ko | Images en `lazy` |",
     "|---|---|---|---|---|---|---|"]
for f in familles:
    L = [r for r in d["R"] if r["f"] == f]
    c = [plage([x[k] for x in L]) for k in ("html_ko", "html_brut_ko", "css_pct", "js_n", "js_ko")]
    o.append(f"| {f} | " + " | ".join(c) + f" | {sum(x['img_lazy'] for x in L)} sur {sum(x['img'] for x in L)} |")
tout = [f"{f} {sum(1 for r in d['R'] if r['f'] == f and r['img'] and r['img'] == r['img_lazy'])} sur 5" for f in familles]
o += ["", "Modèles dont toutes les images sont en `lazy`, celle du haut comprise : " + ", ".join(tout) + "."]

entete = False
for g in sorted(glob.glob("brut/serie-*.json")):
    s = json.load(open(g))
    for vue in ("mobile", "bureau"):
        L = [r for r in s["R"] if r["vue"] == vue and not r["err"]]
        if not L:
            continue
        if not entete:
            o += ["", f"## Dans Chromium {s['chromium']}, premier affichage à froid, sans défilement (jusqu'à 5 s après `load`), {s['date']}", "",
                  "Témoins exigés, sans quoi la série est refusée : page locale aux octets connus dans chaque vue, puis, pour chaque modèle, code 200 et fichiers servis par le constructeur.", "",
                  "| Constructeur | Vue | Modèles lus | JavaScript transféré, Ko | JavaScript exécuté, % | Images, Ko | Polices, Ko | Total, Ko | Nœuds DOM | Images du premier écran en `lazy` |",
                  "|---|---|---|---|---|---|---|---|---|---|"]
            entete = True
        k = lambda t: plage([r["octets"].get(t, 0) / 1000 for r in L])
        o.append(f"| {L[0]['f']} | {vue} | {len(L)} | {k('Script')} | {plage([r['jsUtilisePct'] or 0 for r in L])} | {k('Image')} | {k('Font')} | "
                 f"{plage([sum(r['octets'].values()) / 1000 for r in L])} | {plage([r['noeuds'] for r in L])} | {sum(r['hautLazy'] for r in L)} sur {sum(r['hautImg'] for r in L)} |")
lazy = []
for g in sorted(glob.glob("brut/serie-*.json")):
    L = [r for r in json.load(open(g))["R"] if r["vue"] == "mobile"]
    lazy.append(f"{L[0]['f']} {sum(1 for r in L if r['hautLazy'])} sur {len(L)}")
if lazy:
    o += ["", "Modèles ayant au moins une image du premier écran en `lazy` (mobile) : " + ", ".join(lazy) + "."]
open("RESULTATS.md", "w").write("\n".join(o) + "\n")
print("\n".join(o))
