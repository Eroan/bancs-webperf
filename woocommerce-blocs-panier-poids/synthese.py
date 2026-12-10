#!/usr/bin/env python3
"""Synthèse du banc woocommerce-blocs-panier-poids : imprime RESULTATS.md depuis brut/serie-*/.
Ko = 1 024 octets. Chaque chiffre repris ailleurs vient de ce fichier."""
import glob, json, os, sys
serie = sys.argv[1] if len(sys.argv) > 1 else sorted(glob.glob("brut/serie-*"))[-1]
C = {}
for f in sorted(glob.glob(f"{serie}/*.json")):
    d = json.load(open(f)); C[d["configuration"]] = d
assert C, f"aucune configuration lue dans {serie}"
ko = lambda o: f"{o / 1024:,.0f}".replace(",", " ")
def _uniques(page, prefetch):
    """Scripts exécutés (initiateur autre que link, chemin unique) ou préchargés seulement (link, chemin non exécuté).
    Cache coupé, un script préchargé puis exécuté est téléchargé deux fois : compté une seule fois, côté exécuté."""
    vus, execs = {}, {x["chemin"] for x in page["js"] if x.get("initiateur") != "link"}
    for x in page["js"]:
        lien = x.get("initiateur") == "link"
        if (lien and prefetch and x["chemin"] not in execs) or (not lien and not prefetch):
            vus.setdefault(x["chemin"], x)
    return list(vus.values())
def somme(page, prefetch=False):
    u = _uniques(page, prefetch)
    return len(u), sum(x["encode"] for x in u), sum(x["decode"] for x in u)
def comp(page):
    return [f'{x["decode"]} ({x.get("initiateur", "?")})' for x in page["js"] if x["chemin"].endswith("/components.min.js")]
L = ["# Résultats : poids JavaScript des pages panier et commande de WooCommerce 11.3.1, WordPress 7.1.5 contre 7.2.0\n",
     f"Série `{os.path.basename(serie)}`. Protocole : `PROTOCOLE.md`. Images : " + "; ".join(sorted(set(l.strip() for l in open(f'{serie}/images.txt')))) + ".\n"]
for f in sorted(glob.glob(f"{serie}/installation-*.txt")):
    L.append(f"Installation `{os.path.basename(f)}` :\n\n```\n{open(f).read().strip()}\n```\n")
d0 = next(iter(C.values()))
L.append(f"Navigateur : {d0['navigateur']} (sans affichage), {len(d0['passages'])} passages par configuration, cache coupé. Charge au départ : {d0['charge']}. Ko = 1 024 octets ; « gzip » = `encodedBodySize`, « décodé » = `decodedBodySize` (Resource Timing).\n")
L += ["## Scripts par page (premier passage ; passages identiques : voir « Stabilité »)\n",
      "« Exécutés » : scripts chargés par la page (initiateur autre que `link`), chemins uniques. « Préchargés » : fichiers demandés par un `<link rel=prefetch|preload|modulepreload>` et non exécutés sur la page. Cache coupé, un fichier préchargé puis exécuté sur la même page n'est compté qu'une fois.\n",
      "| WordPress | Thème | Mode | Page | Statut | Exécutés | Ko gzip | Ko décodés | Préchargés | Ko gzip | Ko décodés | `components.min.js` (octets, initiateur) |",
      "|---|---|---|---|---|---|---|---|---|---|---|---|"]
stable, temoins = [], []
for cfg, d in C.items():
    wpv, theme, mode = cfg.split()
    P = d["passages"]
    for page in ("panier", "commande", "article"):
        p = P[0][page]; n, e, dd = somme(p); pn, pe, pd = somme(p, True)
        L.append(f"| {wpv} | {theme} | {mode} | {page} (`{p['chemin']}`) | {p['statut']} | {n} | {ko(e)} | {ko(dd)} | {pn} | {ko(pe)} | {ko(pd)} | {', '.join(comp(p)) or 'absent'} |")
        stable.append(all(somme(q[page]) == (n, e, dd) and somme(q[page], True) == (pn, pe, pd) for q in P))
        m = p["marqueurs"]
        if page == "panier":
            temoins.append((f"{cfg} panier", p["statut"] == 200 and m["produit"] and (m["bloc_panier"] if mode == "blocs" else (m["form_panier"] and not m["bloc_panier"]))))
        if page == "commande":
            temoins.append((f"{cfg} commande", p["statut"] == 200 and (m["bloc_commande"] if mode == "blocs" else (m["form_commande"] and not m["bloc_commande"]))))
        if page == "article":
            temoins.append((f"{cfg} article", p["statut"] == 200))
L += ["", f"## Stabilité\n\n{sum(stable)}/{len(stable)} couples configuration-page donnent le même nombre de scripts et les mêmes octets aux {len(d0['passages'])} passages.\n",
      "## Témoins\n", "| Témoin | Verdict |", "|---|---|"]
L += [f"| {t} | {'passé' if v else 'ÉCHEC'} |" for t, v in temoins]
# Écarts 7.2.0 - 7.1.5, même thème, même mode, même page
L += ["", "## Écart WordPress 7.2.0 moins 7.1.5, scripts exécutés\n", "| Thème | Mode | Page | Scripts | Ko gzip | Ko décodés | Écart décodé |", "|---|---|---|---|---|---|---|"]
verdicts = []
for theme in ("storefront", "twentytwentyfive"):
    for mode in ("blocs", "codes-courts"):
        a, b = C.get(f"7.1.5 {theme} {mode}"), C.get(f"7.2.0 {theme} {mode}")
        if not (a and b):
            continue
        for page in ("panier", "commande", "article"):
            (na, ea, da), (nb, eb, db) = somme(a["passages"][0][page]), somme(b["passages"][0][page])
            rel = (db - da) / da * 100 if da else 0
            L.append(f"| {theme} | {mode} | {page} | {na} → {nb} | {ko(ea)} → {ko(eb)} | {ko(da)} → {ko(db)} | {'+' if db >= da else ''}{ko(db - da)} Ko ({rel:+.1f} %) |")
            if mode == "blocs" and page in ("panier", "commande"):
                verdicts.append((f"{theme} {mode} {page} : + 900 Ko décodés au moins", db - da >= 900 * 1024))
            else:
                verdicts.append((f"{theme} {mode} {page} : inchangé à 5 % près", abs(rel) <= 5))
# Détail par fichier : scripts exécutés dont la taille décodée change entre les deux versions (Storefront).
L += ["", "## Scripts exécutés qui changent entre 7.1.5 et 7.2.0 (Storefront)\n", "| Mode | Page | Fichier | Octets décodés 7.1.5 | Octets décodés 7.2.0 |", "|---|---|---|---|---|"]
for mode, page in (("blocs", "panier"), ("codes-courts", "article")):
    a, b = C.get(f"7.1.5 storefront {mode}"), C.get(f"7.2.0 storefront {mode}")
    if not (a and b):
        continue
    ua = {x["chemin"].split("/")[-1]: x["decode"] for x in _uniques(a["passages"][0][page], False)}
    ub = {x["chemin"].split("/")[-1]: x["decode"] for x in _uniques(b["passages"][0][page], False)}
    for f in sorted(set(ua) | set(ub), key=lambda f: -abs(ub.get(f, 0) - ua.get(f, 0))):
        if ua.get(f) != ub.get(f) and abs(ub.get(f, 0) - ua.get(f, 0)) >= 1000:
            L.append(f"| {mode} | {page} | `{f}` | {ua.get(f, 'absent')} | {ub.get(f, 'absent')} |")
L += ["", "## Attendus du protocole\n", "| Attendu | Verdict |", "|---|---|"] + [f"| {t} | {'conforme' if v else 'NON conforme'} |" for t, v in verdicts]
open("RESULTATS.md", "w").write("\n".join(L) + "\n")
print("\n".join(L))
