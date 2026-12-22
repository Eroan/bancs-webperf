#!/usr/bin/env python3
"""Synthèse : imprime RESULTATS.md depuis les dernières séries de brut/ (scripts, affichage, lcp)."""
import glob, json, os, statistics as st
def dernier(n):
    f = sorted(glob.glob(f"brut/{n}-*.json"))
    return (os.path.basename(f[-1]), json.load(open(f[-1]))) if f else (None, None)
f, s = dernier("scripts"); m = s["meta"]
L = ["# Résultats : scripts de Stripe page par page, webhook et galerie de la fiche produit", "",
     f"WordPress {m['wordpress']}, WooCommerce {m['woocommerce']}, WooCommerce Stripe Gateway {m['stripe']}, Storefront 4.6.2. Protocole : `PROTOCOLE.md`.", "",
     "## Scripts de Stripe", "", f"Série `{f}`. Scripts appelés par le HTML servi.", ""]
pages = list(next(iter(s["etats"].values())))
nom = lambda x: x.split("/")[-1]
L += ["| Réglage | " + " | ".join(pages) + " |", "|---|" + "---|" * len(pages)]
for e, d in s["etats"].items():
    L.append(f"| {e} | " + " | ".join(", ".join(f"`{nom(x)}`" for x in d[p]["scripts"]) or "aucun" for p in pages) + " |")
a, b = s["etats"]["extension désactivée"], s["etats"]["emplacements par défaut"]
L += ["", "HTML ajouté par l'extension, emplacements par défaut (octets, avant compression) : " +
      ", ".join(f"{p} {b[p]['octets_html'] - a[p]['octets_html']}" for p in pages) + ".",
      "Préconnexions et préchargements ajoutés, emplacements par défaut : " + ", ".join(f"{p} {len(b[p]['indices'])}" for p in pages) + ".",
      "", "## Webhook", "", "| Envoi | Réponse |", "|---|---|"] + [f"| {k} | {v} |" for k, v in s["webhook"].items()]
f, s = dernier("affichage")
if s:
    L += ["", "## Affichage de la galerie", "", f"Série `{f}`, {s['navigateur']}, écran de 412 × 823, sans bridage. « bloqué » : `single-product.min.js` n'arrive jamais.", "",
          "| Variante | Script | Opacité | Images affichées | Hauteur (px) | Carrousel | Élément LCP | CLS |", "|---|---|---|---|---|---|---|---|"]
    L += [f"| {c['variante']} | {c['script']} | {c['opacite']} | {c['affichees']} sur {c['images']} | {c['hauteur']} | {'oui' if c['carrousel'] else 'non'} | {c.get('lcp')} | {c['cls']} |" for c in s["cas"]]
f, s = dernier("lcp")
if s:
    L += ["", "## LCP", "", f"Série `{f}`, {s['navigateur']}, processeur inactif à {s['inactif']} % au départ.", "",
          "| Variante | Passages | LCP médian (ms) | Étendue (ms) | FCP médian (ms) | Élément LCP |", "|---|---|---|---|---|---|"]
    for v in dict.fromkeys(p["variante"] for p in s["passages"]):
        q = [p for p in s["passages"] if p["variante"] == v]; t = [p["lcp"][-1]["t"] for p in q]
        L.append(f"| {v} | {len(q)} | {st.median(t):.0f} | {min(t):.0f} à {max(t):.0f} | {st.median(p['fcp'] for p in q):.0f} | {', '.join(sorted({(p['lcp'][-1]['url'] or p['lcp'][-1]['el']) for p in q}))} |")
else:
    L += ["", "## LCP", "", "Série non jouée : aucun temps publié."]
open("RESULTATS.md", "w").write("\n".join(L) + "\n"); print("\n".join(L))
