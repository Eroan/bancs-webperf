#!/usr/bin/env python3
"""Synthèse du banc : lit brut/serie-*.json (la plus récente, ou celle passée en argument) et écrit RESULTATS.md.
Chaque nombre repris ailleurs sort d'ici."""
import json
import sys
from pathlib import Path

ICI = Path(__file__).parent
series = sorted((ICI / "brut").glob("serie-*.json"))
source = Path(sys.argv[1]) if len(sys.argv) > 1 else (series[-1] if series else None)
if source is None:
    sys.exit("aucune série dans brut/")
d = json.loads(source.read_text(encoding="utf-8"))
N = d["passages"]
pages = list(dict.fromkeys(m["page"] for m in d["mesures"]))
if not pages:
    sys.exit("série vide")

def ko(o):
    return f"{o / 1000:.1f}".replace(".", ",")

CHAMPS = ["jsFichiers", "jsTransfert", "jsDecode", "html", "htmlTransfert", "rsc"]
variables, par_page = [], {}
for p in pages:
    runs = [m for m in d["mesures"] if m["page"] == p]
    if len(runs) != N:
        variables.append(f"{p} : {len(runs)} passage(s) au lieu de {N}")
    for c in CHAMPS:
        if len({r[c] for r in runs}) != 1:
            variables.append(f"{p} / {c} : " + ", ".join(str(r[c]) for r in runs))
    par_page[p] = runs[0]
socle = par_page["statique"]
echecs = []
if socle["jsTransfert"] <= 0 or socle["rsc"] <= 0:
    echecs.append("page statique sans JavaScript ou sans charge RSC relevés")
LIB = {"statique": "texte seul, aucun composant client", "ilot": "un bouton en composant client",
       "serveur": "Markdown rendu par un composant serveur (`marked`)", "client": "même rendu dans un composant client",
       "props-serveur": "500 articles rendus par un composant serveur", "props-client": "500 articles en props d'un composant client",
       "image": "deux images `next/image`", "police": "police `next/font/google` (Geist)"}
v = d["versions"]
L = ["# Résultats : socle JavaScript et charge RSC d'une application Next.js App Router", "",
     f"Série `{source.name}` du {d['date'][:10]}, {N} passage(s), Next.js {v['next']} (Turbopack), React {v['react']}, marked {v['marked']}, "
     f"Cache Components et Partial Prefetching activés, `next build` puis `next start` ; Chrome {d['navigateur']} par Playwright {d['playwright']}.", "",
     "Témoins : " + ("conformes" if not echecs else "EN ÉCHEC : " + " ; ".join(echecs)) + ". "
     + ("Chaque valeur est identique d'un passage à l'autre." if not variables else "Valeurs variables : " + " ; ".join(variables) + "."), "",
     "## Poids par page (octets, puis Ko de 1 000 octets)", "",
     "| Page | JS transféré (gzip) | JS décodé | HTML décodé | HTML transféré | Charge RSC en ligne |", "|---|---|---|---|---|---|"]
for p in pages:
    r = par_page[p]
    L.append(f"| `{p}` : {LIB.get(p, '')} | {r['jsTransfert']} o, soit {ko(r['jsTransfert'])} Ko ({r['jsFichiers']} fichiers) | {r['jsDecode']} o, soit {ko(r['jsDecode'])} Ko | "
             f"{r['html']} o, soit {ko(r['html'])} Ko | {r['htmlTransfert']} o, soit {ko(r['htmlTransfert'])} Ko | {r['rsc']} o, soit {ko(r['rsc'])} Ko |")
c, s = par_page["client"], par_page["serveur"]
L += ["", "## Écarts calculés", "",
      f"- Socle (page `statique`) : {ko(socle['jsTransfert'])} Ko gzip, {ko(socle['jsDecode'])} Ko décodés.",
      f"- `marked` dans un composant client plutôt que serveur : {ko(c['jsTransfert'] - s['jsTransfert'])} Ko gzip de plus ({ko(c['jsDecode'] - s['jsDecode'])} Ko décodés).",
      f"- Un bouton en composant client : {c and par_page['ilot']['jsTransfert'] - socle['jsTransfert']} octets gzip de plus que le socle.",
      f"- 500 articles en props : charge RSC de {ko(par_page['props-client']['rsc'])} Ko contre {ko(par_page['props-serveur']['rsc'])} Ko rendus côté serveur ; "
      f"HTML transféré {ko(par_page['props-client']['htmlTransfert'])} Ko contre {ko(par_page['props-serveur']['htmlTransfert'])} Ko.", "",
      "## En-têtes de la réponse HTML et balisage", "",
      "| Page | Cache-Control | x-nextjs-cache | Link | Préchargements du `<head>` après chargement | Police préchargée en balise dans le HTML servi |", "|---|---|---|---|---|---|"]
for p in pages:
    r = par_page[p]; e = r["enTetes"]
    L.append(f"| `{p}` | {e['cache-control']} | {e['x-nextjs-cache']} | {e['link'] or 'absent'} | {' ; '.join(r['prechargements']) or 'aucun'} | {'oui' if r['htmlServi']['prechargementPoliceEnBalise'] else 'non'} |")
L += ["", "## next/image (page `image`)", ""]
for i in par_page["image"]["images"]:
    L.append(f"- « {i['alt']} » : `sizes` {i['sizes'] or 'absent'} ; `srcset` {i['srcset']} ; `loading` {i['loading'] or 'absent'} ; `fetchpriority` {i['fetchpriority'] or 'absent'}.")
L.append(f"- Préchargement de l'image en balise dans le HTML servi : {'oui' if par_page['image']['htmlServi']['preloadImageEnBalise'] else 'non'}.")
L += ["", "## next/font (page `police`)", ""] + [f"- `{x.strip()}`" for x in par_page["police"]["police"]] + [""]
(ICI / "RESULTATS.md").write_text("\n".join(L), encoding="utf-8")
print(f"RESULTATS.md écrit depuis {source.name} : {len(d['mesures'])} chargements, témoins {'conformes' if not echecs else 'EN ÉCHEC'}, {len(variables)} valeur(s) variable(s)")
sys.exit(1 if echecs else 0)
