#!/usr/bin/env python3
"""Synthèse du banc woocommerce-mini-cart-boucle : imprime RESULTATS.md depuis brut/serie-*/."""
import glob, json, os, re, sys
serie = sys.argv[1] if len(sys.argv) > 1 else sorted(glob.glob("brut/serie-*"))[-1]
V = {}
for f in sorted(glob.glob(f"{serie}/woocommerce-*.json")):
    d = json.load(open(f)); V[d["woocommerce"]] = d
PAGES = ["/cart/", "/checkout/"]
boucle = lambda x: [r for r in x["store"] if "undefinedwc" in r["url"]]
def double(ts):
    iv = [b - a for a, b in zip(ts, ts[1:])]
    return len(iv) >= 3 and all(b >= 1.5 * a for a, b in zip(iv[1:], iv[2:]))
def relance(ts):
    # Critère corrigé après la série (PROTOCOLE.md, Écarts) : cart.ts relance chaque échec après refreshTimeout (3 s), puis
    # le double ; les deux appels en échec du chargement entrelacent leurs relances, la k-ième requête (k >= 2) part donc
    # 3 × 2^(k-2) s après la (k-2)-ième, à 0,5 s près.
    return len(ts) >= 5 and all(abs(ts[k] - ts[k - 2] - 3 * 2 ** (k - 2)) <= 0.5 for k in range(2, len(ts)))
L = ["# Résultats : boucle de requêtes du Mini-Cart sur panier et commande, WooCommerce 11.2.1 contre 11.3.1\n",
     f"Série `{os.path.basename(serie)}`. Protocole : `PROTOCOLE.md`. Images : " + "; ".join(l.strip() for l in open(f'{serie}/images.txt')) + ".\n"]
for v, d in V.items():
    # installation-<v>.txt : « <WooCommerce> <page panier> <page commande> », « hooked_blocks_version=… coming_soon=… »,
    # « <WordPress> <thème> », une ligne chacune ; la série du 2026-12-06T18-15 n'a ni la deuxième ligne ni de séparateur.
    t = open(f"{serie}/installation-{v}.txt").read()
    m = re.match(r"(\S+) (\S+) (\D+?)\n?(?:hooked_blocks_version=(\S*) coming_soon=(\S*)\n)?(\d+\.\d+(?:\.\d+)?) (\S+)", t.strip())
    inst = list(m.groups())
    hk = f", option `woocommerce_hooked_blocks_version` = {inst[3] or 'absente'}, `woocommerce_coming_soon` = {inst[4] or 'absente'}" if inst[3] is not None else ", options `woocommerce_hooked_blocks_version` et `woocommerce_coming_soon` non relevées"
    inst = inst[:3] + inst[5:]
    P = d["passages"]; N = len(P)
    L += [f"## WooCommerce {v}\n",
          f"{d['date'][:10]}, {d['navigateur']} (sans affichage), {N} passages, pages ouvertes {d['duree_s']} s, navigateur et profil neufs à chaque passage "
          f"(charge au départ : {d.get('charge')}). Installation relevée : WooCommerce {inst[0]}, pages `{inst[1]}` et `{inst[2]}`, WordPress {inst[3]}, Twenty Twenty-Five {inst[4]}{hk}.\n",
          "| Page | Document | Mini-Cart dans le HTML | Requêtes `undefinedwc/…` (statuts) | Intervalle doublé d'une requête à l'autre | Délai de relance doublé à chaque échec | Modules `mini-cart` chargés | `restUrl` posé |", "|---|---|---|---|---|---|---|---|"]
    for p in P:
        for c in PAGES:
            x = p[c]; b = boucle(x); ts = [r["t"] for r in b]
            L.append(f"| {c} (passage {p['passage']}) | {x['statut_document']} | {'oui' if x['page']['mini_cart_dans_html'] else 'non'} | {len(b)} ({', '.join(sorted({str(r['statut']) for r in b})) or '—'}) | {'oui' if double(ts) else 'non'} | {'oui' if relance(ts) else 'non'} | {len(x['page']['modules_mini_cart'])} | {'oui' if x['page']['restUrl_pose'] else 'non'} |")
    p0 = P[0]["/cart/"]
    L += ["", f"Premier passage, `/cart/` : instants des requêtes `undefinedwc/…` (s depuis la réponse du document) : "
          + (", ".join(str(r["t"]) for r in boucle(p0)) or "aucune") + " ; autres requêtes `store/v1` : "
          + (", ".join(f"{r['t']} s {r['statut']} {r['url'].split('?')[0]}" for r in p0["store"] if "undefinedwc" not in r["url"]) or "aucune") + ".", ""]
anc, nouv = V.get("11.2.1"), V.get("11.3.1")
ok = lambda d, f: sum(all(f(p[c]) for c in PAGES) for p in d["passages"]) if d else 0
L += ["## Verdicts\n", "| Cas | Conforme |", "|---|---|",
      f"| Témoin tel qu'écrit avant la série : 11.2.1 reproduit la boucle (5 requêtes ou plus en échec, intervalle doublé d'une requête à l'autre), panier et commande | {ok(anc, lambda x: len(boucle(x)) >= 5 and all(r['statut'] >= 400 or r['statut'] in (301, 302) for r in boucle(x)) and double([r['t'] for r in boucle(x)]))}/{len(anc['passages']) if anc else 0} |",
      f"| Témoin, critère d'intervalle corrigé après la série (PROTOCOLE.md, Écarts) : 5 requêtes ou plus en échec, délai de relance doublé à chaque échec (3, 6, 12, 24 s), panier et commande | {ok(anc, lambda x: len(boucle(x)) >= 5 and all(r['statut'] >= 400 or r['statut'] in (301, 302) for r in boucle(x)) and relance([r['t'] for r in boucle(x)]))}/{len(anc['passages']) if anc else 0} |",
      f"| Témoin : document en 200 et Mini-Cart dans le HTML, les deux versions | {ok(anc, lambda x: x['statut_document'] == 200 and x['page']['mini_cart_dans_html']) + ok(nouv, lambda x: x['statut_document'] == 200 and x['page']['mini_cart_dans_html'])}/{(len(anc['passages']) if anc else 0) + (len(nouv['passages']) if nouv else 0)} |",
      f"| 11.2.1 : module `mini-cart` chargé sur panier et commande | {ok(anc, lambda x: len(x['page']['modules_mini_cart']) >= 1)}/{len(anc['passages']) if anc else 0} |",
      f"| 11.3.1 : aucune requête `undefinedwc/…` | {ok(nouv, lambda x: len(boucle(x)) == 0)}/{len(nouv['passages']) if nouv else 0} |",
      f"| 11.3.1 : aucun module `mini-cart` sur panier et commande | {ok(nouv, lambda x: len(x['page']['modules_mini_cart']) == 0)}/{len(nouv['passages']) if nouv else 0} |"]
open("RESULTATS.md", "w").write("\n".join(L) + "\n")
print("\n".join(L))
