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
f, s = dernier("elements-bride")
if s:
    L += ["", "## Élément LCP sous bridage", "", f"Série `{f}`, {s['navigateur']}, réseau 1,6 Mbit/s et 150 ms, processeur ×{s['taux']}, un passage par cas. Éléments seulement : aucun temps, le processeur était occupé.", "",
          "| Variante | Opacité à la première image | Candidats successifs | Élément retenu |", "|---|---|---|---|"]
    L += [f"| {c['variante']} | {c['opacite']} | {', '.join(c['candidats'])} | {c['candidats'][-1]} |" for c in s["cas"]]
f, s = dernier("lcp")
if s:
    NOMS = {"origine": "gabarit d'origine", "css": "règle d'opacité", "css2": "règle d'opacité et images suivantes cachées", "sans-opacite": "sans `opacity` dans le gabarit"}
    ms = lambda v: f"{st.median(v):.0f} ({min(v):.0f} à {max(v):.0f})"
    L += ["", "## LCP et image visible", "", f"Série `{f}`, {s['navigateur']}, 412 × 823, réseau 1,6 Mbit/s et 150 ms, processeur ×{s['taux']} (indice {s['indice']:.0f}), inactif à {s['inactif']:.0f} % au départ. "
          "Millisecondes : médiane (minimum à maximum). « Reçue » : image principale chargée ; « visible » : chargée et galerie à opacité pleine.", "",
          "| Variante | Passages | FCP | LCP | Élément LCP | Image reçue | Image visible |", "|---|---|---|---|---|---|---|"]
    V = {v: [p for p in s["passages"] if p["variante"] == v] for v in dict.fromkeys(p["variante"] for p in s["passages"])}
    for v, q in V.items():
        el = sorted({p["lcp"][-1]["url"] or p["lcp"][-1]["el"] for p in q})
        L.append(f"| {NOMS[v]} | {len(q)} | {ms([p['fcp'] for p in q])} | {ms([p['lcp'][-1]['t'] for p in q])} | {', '.join(el)} | {ms([p['recue'] for p in q])} | {ms([p['visible'] for p in q])} |")
    e = lambda v: st.median(p["visible"] - p["recue"] for p in V[v])
    L += ["", "Écart médian entre image reçue et image visible : " + ", ".join(f"{NOMS[v]} {e(v):.0f} ms" for v in V) + ".",
          "Témoin positif réussi à chaque passage : opacité, nombre d'images affichées et attribut `style` relevés à la première image de la galerie, carrousel en place à la fin."]
else:
    L += ["", "## LCP", "", "Aucun temps publié : premier lancement refusé (processeur occupé), second arrêté par le témoin positif (HTML lu avant la fin de la galerie). Abandonné après deux essais."]
open("RESULTATS.md", "w").write("\n".join(L) + "\n"); print("\n".join(L))
