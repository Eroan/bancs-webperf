#!/usr/bin/env python3
"""Imprime RESULTATS.md depuis brut/serie-*.jsonl."""
import glob, json, os, statistics as st, sys
src = sys.argv[1] if len(sys.argv) > 1 else sorted(glob.glob("brut/serie-*.jsonl"))[-1]
l = [json.loads(x) for x in open(src)]
m, tem, l = l[0], [x for x in l if "temoin" in x], [x for x in l if "ttfb_ms" in x]
pages, var = list(m["pages"]), list(dict.fromkeys(x["variante"] for x in l))
assert len(tem) == 2 * len(var), "témoins manquants"
v = lambda k, n, p: [x[k] for x in l if x["variante"] == n and x["page"] == p]
med = lambda k, n, p: st.median(v(k, n, p))
p90 = lambda k, n, p: sorted(v(k, n, p))[max(0, int(.9 * len(v(k, n, p))) - 1)]
L = ["# Résultats : TTFB d'une boutique PrestaShop selon ses réglages\n",
     f"Série `{os.path.basename(src)}` : PrestaShop {m['prestashop']}, PHP {m['php']}, MariaDB {m['mariadb'].split('-')[0]}, {m['n']} mesures par page et par variante, "
     f"processeur inactif à {m['inactif']:.0f} % au départ. Millisecondes : médiane (90e centile). Protocole : `PROTOCOLE.md`."]
for k, titre in (("ttfb_ms", "Premier octet (TTFB)"), ("total_ms", "Page HTML entière")):
    L += ["", f"## {titre}", "", "| Variante | " + " | ".join(pages) + " |", "|---|" + "---|" * len(pages)]
    for n in var:
        L.append(f"| {n} | " + " | ".join(f"{med(k, n, p):.0f} ({p90(k, n, p):.0f})" for p in pages) + " |")
L += ["", "## Page entière, rapport au témoin du début (médianes)", "", "| Variante | " + " | ".join(pages) + " |", "|---|" + "---|" * len(pages)]
for n in var[1:]:
    L.append(f"| {n} | " + " | ".join(f"×{med('total_ms', n, p) / med('total_ms', var[0], p):.1f}" for p in pages) + " |")
L += ["", "Taille du HTML, accueil (Ko) : " + ", ".join(f"{n} {med('octets', n, 'accueil') / 1000:.0f}" for n in var) + ".",
      "", f"Témoins positifs réussis : {len(tem)} sur {2 * len(var)} (avant et après chaque variante). Réponses autres que 200 : {sum(x['code'] != 200 for x in l)} sur {len(l)}."]
L += ["", "Constaté pendant l'essai à blanc, série `2026-12-22T13-07` non gardée : avec `opcache.enable=0`, un script qui appelle `opcache_get_status()` "
      "faisait planter le processus Apache (« Segmentation fault »), sans réponse ; la boutique, elle, répondait. D'où le `ini_get()` préalable du témoin."]
open("RESULTATS.md", "w").write("\n".join(L) + "\n"); print("\n".join(L))
