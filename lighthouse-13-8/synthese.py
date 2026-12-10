"""Synthèse du banc lighthouse-13-8. Usage : python3 synthese.py brut/serie-… [brut/serie-…] > RESULTATS.md
Chaque fichier de mesures est lu dans le dernier dossier cité qui le contient."""
import json, statistics, sys
from collections import defaultdict
from pathlib import Path

DOSSIERS = [Path(a) for a in sys.argv[1:]]
assert DOSSIERS, "dossier de série requis"
def charger(nom):
    f = [d / nom for d in DOSSIERS if (d / nom).exists()]
    return json.loads(f[-1].read_text()) if f else None
def med(v):
    v = [x for x in v if x is not None]
    return round(statistics.median(v)) if v else None
def plage(v):
    v = [x for x in v if x is not None]
    return f"{med(v)} [{round(min(v))}, {round(max(v))}]" if v else "—"

print("# Résultats : Lighthouse 13.6.0, 13.7.0 et 13.8.0\n")
print(f"Séries {', '.join(f'`{d.name}`' for d in DOSSIERS)}. Protocole et attendus : `PROTOCOLE.md`.\n")
for d in DOSSIERS:
    m = (d / "machine.txt").read_text().strip().replace("\n", " ; ") if (d / "machine.txt").exists() else "machine.txt absent"
    contenu = ", ".join(sorted(f.name for f in d.glob("*.json")))
    print(f"`{d.name}` ({contenu}) : {m}\n")

# ---------- Série A
A = charger("mesures-lantern.json")
if A:
    ms = A["mesures"]
    chrome = sorted({x["chrome"] for x in ms}); vers = sorted({x["version"] for x in ms})
    print(f"## Série A : même relevé, audité par chaque version\n\nCollecte 13.8.0, {A['passages']} relevés par page, "
          f"mobile simulé, Chrome {', '.join(chrome)} (agent réduit), versions lues dans les rapports : {', '.join(vers)}. Médianes [min, max], ms.\n")
    par = defaultdict(list)
    for x in ms: par[(x["page"], x["audit"])].append(x)
    pages = list(dict.fromkeys(x["page"] for x in ms))
    print("| Page | Élément LCP observé | Protocoles | Score 13.6 | Score 13.7 | Score 13.8 | FCP 13.6 | FCP 13.7 | LCP 13.6 | LCP 13.7 | LCP 13.8 | SI 13.6 | SI 13.7 | TBT 13.6 | TBT 13.7 |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for p in pages:
        a6, a7, a8 = par[(p, "136")], par[(p, "137")], par[(p, "138")]
        proto = defaultdict(int)
        for x in a8:
            for k, n in x["protocoles"].items(): proto[k] += n
        proto = ", ".join(f"{k} {n // len(a8)}" for k, n in sorted(proto.items(), key=lambda t: -t[1]))
        typ = "image" if med([x["olcp"] for x in a8]) != med([x["ofcp"] for x in a8]) else "texte ou même image que le FCP"
        print(f"| {p} | {typ} | {proto} | {plage([x['score'] for x in a6])} | {plage([x['score'] for x in a7])} | {plage([x['score'] for x in a8])} | "
              f"{plage([x['fcp'] for x in a6])} | {plage([x['fcp'] for x in a7])} | {plage([x['lcp'] for x in a6])} | {plage([x['lcp'] for x in a7])} | {plage([x['lcp'] for x in a8])} | "
              f"{plage([x['si'] for x in a6])} | {plage([x['si'] for x in a7])} | {plage([x['tbt'] for x in a6])} | {plage([x['tbt'] for x in a7])} |")
    print("\n### Écart relevé par relevé (13.7.0 moins 13.6.0)\n")
    print("| Page | Score | FCP | LCP | Score monte | Score baisse | LCP baisse | LCP monte |")
    print("|---|---|---|---|---|---|---|---|")
    idx = {(x["page"], x["i"], x["audit"]): x for x in ms}
    ecarts = {}
    for p in pages:
        e = [(idx[(p, i, "137")], idx[(p, i, "136")]) for i in range(A["passages"]) if (p, i, "137") in idx and (p, i, "136") in idx]
        ds = [b["score"] - a["score"] if None not in (a["score"], b["score"]) else 0 for b, a in e]
        df = [b["fcp"] - a["fcp"] for b, a in e]; dl = [b["lcp"] - a["lcp"] for b, a in e]
        ecarts[p] = (df, dl)
        n = len(e)
        print(f"| {p} | {plage(ds)} | {plage(df)} | {plage(dl)} | {sum(d > 0 for d in ds)}/{n} | {sum(d < 0 for d in ds)}/{n} | "
              f"{sum(d < -0.5 for d in dl)}/{n} | {sum(d > 0.5 for d in dl)}/{n} |")
    print("\n### Attendus de la série A\n")
    def verdict(ok): return "conforme" if ok else "**ÉCART**"
    for p in ["texte-preload", "module-tete", "module-flux", "css-bloquante"]:
        if p in ecarts:
            df, dl = ecarts[p]; print(f"- {p} : 13.6 = 13.7 à 1 ms près : {verdict(all(abs(x) <= 1 for x in df + dl))}")
    if "image-locale" in ecarts:
        df, dl = ecarts["image-locale"]; print(f"- image-locale : écart de LCP nul ou presque (≤ 50 ms) : {verdict(all(abs(x) <= 50 for x in dl))} (médiane {med(dl)} ms)")
    if "image-concurrence" in ecarts:
        df, dl = ecarts["image-concurrence"]
        print(f"- image-concurrence : LCP 13.7 < LCP 13.6 sur chaque relevé : {verdict(all(x < 0 for x in dl))} ; FCP inchangé : {verdict(all(abs(x) <= 1 for x in df))}")
    if "iframe-css" in ecarts:
        df, dl = ecarts["iframe-css"]; print(f"- iframe-css : FCP 13.7 ≤ FCP 13.6 : {verdict(all(x <= 1 for x in df))} (médiane {med(df)} ms)")
    for p in ["awp-accueil", "awp-article", "horizon"]:
        if p in ecarts:
            df, dl = ecarts[p]; print(f"- {p} : LCP 13.7 ≤ LCP 13.6 : {verdict(all(x <= 1 for x in dl))} ({sum(x <= 1 for x in dl)}/{len(dl)})")
    eg = [(idx[k], idx[(k[0], k[1], "138")]) for k in idx if k[2] == "137" and (k[0], k[1], "138") in idx]
    same = sum(all(abs(a[m] - b[m]) <= 1 for m in ("fcp", "lcp", "si", "tbt")) and a["score"] == b["score"] for a, b in eg)
    print(f"- 13.7 = 13.8 sur chaque relevé (FCP, LCP, SI, TBT à 1 ms, score) : {same}/{len(eg)} : {verdict(same == len(eg))}")
    print("\n### Témoins de la série A\n")
    obs = defaultdict(set)
    for x in ms: obs[(x["page"], x["i"])].add((round(x["ofcp"]), round(x["olcp"])))
    print(f"- Instrument : FCP et LCP observés identiques entre audits d'un même relevé : {sum(len(v) == 1 for v in obs.values())}/{len(obs)}")
    bis = [(idx[k], idx[(k[0], k[1], "138bis")]) for k in idx if k[2] == "138" and (k[0], k[1], "138bis") in idx]
    txt = [x for x in ms if x["audit"] == "136" and x["page"] in ("texte-preload", "module-tete", "module-flux", "css-bloquante") and x["lcp"] > x["fcp"] + 1]
    print("- Relevés de texte où le LCP 13.6.0 dépasse son FCP : " + ("; ".join(
        f"{x['page']} n° {x['i']} (FCP observé {round(x['ofcp'], 3)} ms, LCP observé {round(x['olcp'], 3)} ms, LCP simulé {round(x['lcp'])} ms, "
        f"13.7.0 : {round(idx[(x['page'], x['i'], '137')]['lcp'])} ms)" for x in txt) or "aucun"))
    print(f"- Déterminisme : doubles audits 13.8.0 identiques : {sum(a['fcp'] == b['fcp'] and a['lcp'] == b['lcp'] and a['si'] == b['si'] for a, b in bis)}/{len(bis)}\n")

# ---------- Série B
B = charger("mesures-duree.json")
if B:
    ms = B["mesures"]
    print(f"## Série B : durée de collecte\n\n{B['passages']} passages par version, ordre des versions tourné. Durée du processus "
          "(horloge du lanceur) et `timing.total` du rapport, médianes [min, max] en ms ; gain = médiane 13.7.0 moins médiane 13.8.0.\n")
    par = defaultdict(list)
    for x in ms: par[(x["mode"], x["page"], x["collecte"])].append(x)
    print("| Mode | Page | Processus 13.6 | Processus 13.7 | Processus 13.8 | Gain | Gain en % | Navigation 13.7 | Navigation 13.8 | Capture pleine page 13.7 | Capture pleine page 13.8 |")
    print("|---|---|---|---|---|---|---|---|---|---|---|")
    gains = defaultdict(list)
    for mode in dict.fromkeys(x["mode"] for x in ms):
        for p in dict.fromkeys(x["page"] for x in ms):
            g = {v: par[(mode, p, v)] for v in ("136", "137", "138")}
            if not all(g.values()): continue
            p7, p8 = med([x["processus"] for x in g["137"]]), med([x["processus"] for x in g["138"]])
            nav = lambda v: plage([x["etapes"].get("lh:driver:navigate") for x in g[v]])
            fps = lambda v: plage([x["etapes"].get("lh:gather:getArtifact:FullPageScreenshot", 0) for x in g[v]])
            gains[mode].append((p7 - p8, (p7 - p8) / p7 * 100))
            print(f"| {mode} | {p} | {plage([x['processus'] for x in g['136']])} | {plage([x['processus'] for x in g['137']])} | "
                  f"{plage([x['processus'] for x in g['138']])} | {p7 - p8} | {round((p7 - p8) / p7 * 100)} % | {nav('137')} | {nav('138')} | {fps('137')} | {fps('138')} |")
    print("\n`timing.total` du rapport, médianes :\n")
    print("| Mode | Page | 13.6 | 13.7 | 13.8 |")
    print("|---|---|---|---|---|")
    for mode in dict.fromkeys(x["mode"] for x in ms):
        for p in dict.fromkeys(x["page"] for x in ms):
            print(f"| {mode} | {p} | " + " | ".join(str(med([x["total"] for x in par[(mode, p, v)]])) for v in ("136", "137", "138")) + " |")
    print("\n### Attendus de la série B\n")
    for mode, l in gains.items():
        print(f"- {mode} : gain médian par page de {min(a for a, _ in l)} à {max(a for a, _ in l)} ms ({round(min(b for _, b in l))} à {round(max(b for _, b in l))} %)")
    eg = []
    for mode in dict.fromkeys(x["mode"] for x in ms):
        for p in dict.fromkeys(x["page"] for x in ms):
            a, b = med([x["processus"] for x in par[(mode, p, "136")]]), med([x["processus"] for x in par[(mode, p, "137")]])
            if a and b: eg.append(abs(a - b) / a * 100)
    print(f"- 13.6.0 et 13.7.0 à durée égale : écart médian de {round(statistics.median(eg))} % (max {round(max(eg))} %) entre leurs médianes\n")
    print("Durée du processus moins `timing.total` (lancement de Node et de Chrome, sortie du processus), médiane [min, max] en ms, tous modes :\n")
    for v in ("136", "137", "138"):
        print(f"- 13.{v[2]}.0 : {plage([x['processus'] - x['total'] for x in ms if x['collecte'] == v])}")
    print()
    obs = sorted({x["chrome"] for x in ms}); print(f"Chrome lu dans les rapports : {', '.join(obs)}.\n")

# ---------- Série C
C = charger("mesures-fin.json")
if C:
    ms = C["mesures"]
    print(f"## Série C : fin de trace\n\n{C['passages']} passages. « Vu » : CLS > 0 (`cls-tardif`) ou LCP observé postérieur à `load` (`lcp-tardif`). "
          "Fin de trace moins `load` : `observedTraceEnd` moins `observedLoad`, médiane [min, max] en ms.\n")
    ATT = {("simule", 500): ("vu", "vu"), ("simule", 1500): ("vu", "absent"), ("simule", 2500): ("absent", "absent"),
           ("devtools", 3000): ("vu", "vu"), ("devtools", 7000): ("vu", "absent"), ("devtools", 12000): ("absent", "absent")}
    BORNES = {("simule", "136"): (1900, 2700), ("simule", "138"): (900, 1600), ("devtools", "136"): (10000, 11500), ("devtools", "138"): (5000, 6300)}
    par = defaultdict(list)
    for x in ms: par[(x["mode"], x["type"], x["d"], x["collecte"])].append(x)
    print("| Mode | Page | d | Vu 13.6 | Vu 13.8 | Attendu 13.6 / 13.8 | Verdict | Verdict, critère d'origine | CLS 13.6 | CLS 13.8 | LCP observé − load 13.6 | LCP observé − load 13.8 | Fin − load 13.6 | Fin − load 13.8 |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    # Critère d'origine (protocole) : LCP observé postérieur à load. Faux : le texte peint juste après load le remplit.
    # Critère corrigé après la série : LCP observé au moins d ms après load (l'image ne peut pas être peinte avant son insertion).
    vu0 = lambda x, t: (x["cls"] > 0) if t == "cls-tardif" else (x["olcp"] > x["oload"])
    vu = lambda x, t: (x["cls"] > 0) if t == "cls-tardif" else (x["olcp"] - x["oload"] >= x["d"])
    queues = defaultdict(list)
    for (mode, t, d) in dict.fromkeys((x["mode"], x["type"], x["d"]) for x in ms):
        a, b = par[(mode, t, d, "136")], par[(mode, t, d, "138")]
        att = ATT[(mode, d)]
        def juge(f):
            va, vb = sum(f(x, t) for x in a), sum(f(x, t) for x in b)
            return va, vb, (va == len(a)) == (att[0] == "vu") and (va == 0) == (att[0] == "absent") and (vb == len(b)) == (att[1] == "vu") and (vb == 0) == (att[1] == "absent")
        va, vb, ok = juge(vu); _, _, ok0 = juge(vu0)
        for v, l in (("136", a), ("138", b)): queues[(mode, v)] += [x["ofin"] - x["oload"] for x in l]
        print(f"| {mode} | {t} | {d} | {va}/{len(a)} | {vb}/{len(b)} | {att[0]} / {att[1]} | {'conforme' if ok else '**ÉCART**'} | {'conforme' if ok0 else 'écart'} | "
              f"{plage([x['cls'] * 1000 for x in a])} ‰ | {plage([x['cls'] * 1000 for x in b])} ‰ | "
              f"{plage([x['olcp'] - x['oload'] for x in a])} | {plage([x['olcp'] - x['oload'] for x in b])} | {plage([x['ofin'] - x['oload'] for x in a])} | {plage([x['ofin'] - x['oload'] for x in b])} |")
    print("\nFin de trace moins `load`, toutes pages d'un mode, contre les bornes écrites avant la série :\n")
    for (mode, v), l in sorted(queues.items()):
        lo, hi = BORNES[(mode, v)]
        print(f"- {mode}, 13.{v[2]}.0 : {plage(l)} ; dans [{lo}, {hi}] : {sum(lo <= x <= hi for x in l)}/{len(l)}")
    print()

# ---------- Série D
DA = charger("audits.json")
if DA:
    print("## Série D : audits selon la réponse du serveur\n")
    print("| Cas | Version | Code | Audit présent | Score | Explication ou premier message |")
    print("|---|---|---|---|---|---|")
    for r in DA:
        msg = (r.get("explication") or "; ".join(r.get("erreurs", [])) or r.get("erreur", ""))[:160].replace("|", "\\|").replace("\n", " ")
        print(f"| {r['cas']} | {r.get('lhv', r['version'])} | {r['code']} | {r.get('present', '—')} | {r.get('score')} | {msg} |")
    print("\n`--extra-headers` (valeurs fictives) :\n")
    for r in DA:
        if "configExtraHeaders" in r:
            print(f"- {r['lhv']} : `configSettings.extraHeaders` = `{json.dumps(r['configExtraHeaders'], ensure_ascii=False)}` ; valeurs retrouvées "
                  f"dans le JSON : {r['valeursDansJson']}/2, dans le HTML : {r['valeursDansHtml']}/2 ; Cookie reçu par le serveur : {r['cookieRecuParLeServeur']} ; "
                  f"Authorization reçu : {r['authorizationRecue']}")
    print()
