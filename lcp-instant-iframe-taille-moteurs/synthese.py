#!/usr/bin/env python3
"""Synthèse du banc : lit brut/serie-*.json (la plus récente, ou celle passée en argument) et écrit RESULTATS.md.
Chaque nombre repris ailleurs sort d'ici."""
import json
import statistics
import sys
from collections import Counter
from pathlib import Path

ICI = Path(__file__).parent
series = sorted((ICI / "brut").glob("serie-*.json"))
if len(sys.argv) > 1:
    source = Path(sys.argv[1])
elif series:
    source = series[-1]
else:
    sys.exit("aucune série dans brut/")
d = json.loads(source.read_text(encoding="utf-8"))
MOTEURS = list(d["moteurs"])
mesures = d["mesures"]
N = d["passages"]

# Attendus du protocole : '*' = trois moteurs ; un attendu sans taille ne juge que l'élément.
ATTENDUS = {
    "texte-contre-image": {"chrome": "P#grand", "webkit": "P#grand"},
    "iframe-temoin": {"*": "IMG#grande 175000"},
    "plein-viewport": {"*": "P#texte"},
    "presque-plein": {"*": "IMG#presque 472000"},
    "fond-body": {"chrome": "P#texte"},
    "fond-div": {"*": "DIV#fond 120000"},
    "svg-en-ligne": {"*": "P#texte"},
    "svg-img": {"*": "IMG#vec 200000"},
    "svg-image": {"chrome": "image#im 120000"},
    "partiel-seule": {"*": "IMG#coupee 70000"},
    "partiel": {"*": "IMG#entiere 120000"},
    "agrandie-seule": {"*": "IMG#agrandie 10000"},
    "agrandie": {"*": "IMG#native 60000"},
    "agrandie-coupee": {"chrome": "IMG#agrandie 5000"},
    "uni-meme-origine": {"chrome": "P#texte"},
    "uni-autre-origine": {"chrome": "IMG#uni 120000"},
    "uni-autre-origine-cors": {"chrome": "P#texte"},
}
TAILLE = ["texte-contre-image", "plein-viewport", "presque-plein", "fond-body", "fond-div", "svg-en-ligne", "svg-img",
          "svg-image", "partiel-seule", "partiel", "agrandie-seule", "agrandie", "agrandie-coupee", "uni-meme-origine",
          "uni-autre-origine", "uni-autre-origine-cors"]
DESCRIPTIONS = {
    "instant-image": "image 400 × 300 et un mot",
    "instant-texte": "paragraphe de 780 px de large, police de 40 px, plusieurs lignes, sans image",
    "texte-contre-image": "le même paragraphe, suivi d'une image 400 × 300 entière dans le viewport",
    "iframe-temoin": "grande image 500 × 350 dans la page, petit paragraphe",
    "iframe-meme-site": "petit paragraphe ; iframe 600 × 400 de la même origine qui contient la grande image 500 × 350",
    "iframe-autre-site": "idem, iframe servie par un autre site",
    "iframe-autre-site-retard": "idem, image du cadre servie après 300 ms",
    "plein-viewport": "`<img>` 800 × 600 fixe sur tout le viewport, paragraphe par-dessus",
    "presque-plein": "témoin : même image en 800 × 590",
    "fond-body": "fond 400 × 300 non répété sur `body`, petit paragraphe",
    "fond-div": "même fond sur un `div` 400 × 300, petit paragraphe",
    "svg-en-ligne": "`<svg>` en ligne de 500 × 400 fait de formes, petit paragraphe",
    "svg-img": "fichier SVG chargé par `<img>` en 500 × 400, petit paragraphe",
    "svg-image": "`<svg>` contenant un `<image>` 400 × 300, petit paragraphe",
    "partiel-seule": "image 700 × 500 dont 700 × 100 dans le viewport, petit paragraphe",
    "partiel": "la même, plus une image 400 × 300 entière",
    "agrandie-seule": "image de 100 × 100 affichée en 400 × 400, petit paragraphe",
    "agrandie": "la même, plus une image 300 × 200 à sa taille",
    "agrandie-coupee": "image de 100 × 100 affichée en 400 × 400, dont 400 × 200 dans le viewport",
    "uni-meme-origine": "image unie 400 × 300 de la même origine, petit paragraphe",
    "uni-autre-origine": "même image servie par une autre origine, sans CORS",
    "uni-autre-origine-cors": "même image d'une autre origine, avec `crossorigin` et `Access-Control-Allow-Origin`",
}
IFRAMES = ["iframe-temoin", "iframe-meme-site", "iframe-autre-site", "iframe-autre-site-retard"]


def de(moteur, cas):
    return [m for m in mesures if m["moteur"] == moteur and m["cas"] == cas]


def dernier(entrees):
    return entrees[-1] if entrees else None


def libelle(e, avec_taille=True):
    if e is None:
        return "aucune entrée"
    return f"{e['el']} {e['size']}" if avec_taille else str(e["el"])


def decompte(valeurs):
    c = Counter(valeurs)
    return " ; ".join(f"{v} {n}/{len(valeurs)}" for v, n in c.most_common())


def med(v):
    return f"{statistics.median(v):.1f} [{min(v):.1f}, {max(v):.1f}]"


def texte_ou_taille(e):
    """Élément seul pour un texte (taille variable selon le moteur), élément et taille pour une image."""
    if e is None:
        return "aucune entrée"
    return str(e["el"]) if str(e["el"]).startswith("P#") else f"{e['el']} {e['size']}"


L = []
L.append("# Résultats : LCP, instant rapporté, iframes et taille comptée selon le moteur")
L.append("")
L.append(f"Série `{source.name}` du {d['date'][:10]}, {N} passages par cas, Playwright {d['playwright']}, "
         f"web-vitals {d['webVitals']}, navigateurs sans fenêtre.")
L.append("")
L.append("| Moteur | Version lancée | Chargements | Échecs | Viewport 800 × 600 | Images non chargées | Erreurs de page |")
L.append("|---|---|---|---|---|---|---|")
for mo in MOTEURS:
    ms = [m for m in mesures if m["moteur"] == mo]
    ok = [m for m in ms if "echec" not in m]
    L.append(f"| {mo} | {d['moteurs'][mo]} | {len(ms)} | {len(ms) - len(ok)} | "
             f"{sum(1 for m in ok if m['iw'] == 800 and m['ih'] == 600 and m['cw'] == 800)}/{len(ok)} | "
             f"{sum(1 for m in ok for i in m['images'] if i['nw'] == 0)} | "
             f"{sum(1 for m in ok if m['erreurs'] or m['erreursPage'])} |")
L.append("")
L.append(f"Total : {len(mesures)} chargements, {sum(1 for m in mesures if 'echec' in m)} échec. Machine au départ : "
         f"{(ICI / 'brut' / 'machine.txt').read_text(encoding='utf-8').strip().splitlines()[-1]}.")
L.append("")
L.append(f"Poids des images produites par le serveur : image unie 400 × 300, {d['poids']['uni']} octets ; "
         f"image de bruit 400 × 300, {d['poids']['bruit']} octets ; `vecteur.svg`, {d['poids']['vecteur']} octets.")
L.append("")

L.append("## Cas")
L.append("")
L.append("Viewport 800 × 600, densité 1. Le « petit paragraphe » est un mot en 12 px.")
L.append("")
L.append("| Cas | Page |")
L.append("|---|---|")
for cas, texte in DESCRIPTIONS.items():
    L.append(f"| `{cas}` | {texte} |")
L.append("")

# 1. Instant
L.append("## 1. Instant rapporté")
L.append("")
L.append("Dernière entrée LCP de la page. Égalités à 0,05 ms près. Durées en ms, médiane [min, max].")
L.append("")
L.append("| Moteur | Cas | `presentationTime` | `renderTime` = `presentationTime` | `renderTime` = `paintTime` | "
         "`startTime` = `renderTime` | `presentationTime` − `paintTime` | `presentationTime` multiple de 4 ms |")
L.append("|---|---|---|---|---|---|---|---|")
ecarts_chrome = []
for mo in MOTEURS:
    for cas in ["instant-image", "instant-texte"]:
        es = [dernier(m.get("lcp") or []) for m in de(mo, cas)]
        es = [e for e in es if e]
        n = len(es)
        genre = decompte(["nombre" if isinstance(e["presentationTime"], (int, float)) else str(e["presentationTime"]) for e in es])
        num = [e for e in es if isinstance(e["presentationTime"], (int, float))]
        eq_pres = sum(1 for e in num if abs(e["renderTime"] - e["presentationTime"]) < 0.05)
        eq_paint = sum(1 for e in es if isinstance(e["paintTime"], (int, float)) and abs(e["renderTime"] - e["paintTime"]) < 0.05)
        eq_start = sum(1 for e in es if abs(e["startTime"] - e["renderTime"]) < 0.05)
        ec = [e["presentationTime"] - e["paintTime"] for e in num if isinstance(e["paintTime"], (int, float))]
        if mo == "chrome":
            ecarts_chrome += ec
        mult = sum(1 for e in num if abs(e["presentationTime"] / 4 - round(e["presentationTime"] / 4)) < 1e-6)
        L.append(f"| {mo} | `{cas}` | {genre.replace('None', '`null`')} | {eq_pres}/{n} | {eq_paint}/{n} | {eq_start}/{n} | "
                 f"{med(ec) if ec else 'sans objet'} | {f'{mult}/{len(num)}' if num else 'sans objet'} |")
L.append("")
if ecarts_chrome:
    L.append(f"Chrome, les deux cas réunis ({len(ecarts_chrome)} chargements) : `presentationTime` − `paintTime` = "
             f"{med(ecarts_chrome)} ms. Relevé du poste, sans fenêtre et sans bridage : l'instant de présentation y vient "
             "d'un compositeur sans écran.")
    L.append("")
L.append("Entrée `first-contentful-paint` de la page, mêmes champs :")
L.append("")
L.append("| Moteur | `paintTime` | `presentationTime` | `startTime` = `presentationTime` | `startTime` = `paintTime` |")
L.append("|---|---|---|---|---|")
for mo in MOTEURS:
    fs = [p for cas in ["instant-image", "instant-texte"] for m in de(mo, cas) for p in (m.get("paint") or []) if p["name"] == "first-contentful-paint"]
    n = len(fs)
    g = lambda nom: decompte(["nombre" if isinstance(f[nom], (int, float)) else str(f[nom]) for f in fs]).replace("None", "`null`")
    num = [f for f in fs if isinstance(f["presentationTime"], (int, float))]
    eqp = sum(1 for f in num if abs(f["startTime"] - f["presentationTime"]) < 0.05)
    eqa = sum(1 for f in fs if isinstance(f["paintTime"], (int, float)) and abs(f["startTime"] - f["paintTime"]) < 0.05)
    L.append(f"| {mo} | {g('paintTime') if n else 'aucune entrée'} | {g('presentationTime') if n else 'aucune entrée'} | {eqp}/{n} | {eqa}/{n} |")
L.append("")

# 2. Iframe
L.append("## 2. LCP dans une iframe")
L.append("")
L.append("| Moteur | Cas | Entrées de la page qui désignent l'image | LCP de la page | `web-vitals` dans la page | LCP lu dans le cadre | Entrée `paint` dans le cadre |")
L.append("|---|---|---|---|---|---|---|")
for mo in MOTEURS:
    for cas in IFRAMES:
        ms = [m for m in de(mo, cas) if "echec" not in m]
        n = len(ms)
        vue = sum(1 for m in ms if any(e["el"] == "IMG#grande" for e in m["lcp"]))
        page = decompte([libelle(dernier(m["lcp"]), False) for m in ms])
        wv = decompte([(m["wv"][-1]["el"] if m.get("wv") else "aucun rappel") for m in ms])
        if cas == "iframe-temoin":
            cadre, paint = "sans objet", "sans objet"
        else:
            cadre = decompte([libelle(dernier(m["cadre"]["lcp"]), False) if m.get("cadre") else "cadre introuvable" for m in ms])
            paint = f"{sum(1 for m in ms if m.get('cadre') and m['cadre']['paint'])}/{n}"
        L.append(f"| {mo} | `{cas}` | {vue}/{n} | {page} | {wv} | {cadre} | {paint} |")
L.append("")

# 3. Taille et exclusions
L.append("## 3. Taille comptée et exclusions")
L.append("")
L.append("LCP = dernière entrée de la page (élément, et taille en px² pour une image). « Attendu » : celui du protocole ; "
         "« relevé » : pas d'attendu ferme.")
L.append("")
L.append("| Cas | Moteur | LCP obtenu | Attendu | Conforme |")
L.append("|---|---|---|---|---|")
bilan = Counter()
for cas in ["iframe-temoin"] + TAILLE:
    for mo in MOTEURS:
        ms = [m for m in de(mo, cas) if "echec" not in m]
        n = len(ms)
        obtenus = [texte_ou_taille(dernier(m["lcp"])) for m in ms]
        att = ATTENDUS.get(cas, {}).get(mo) or ATTENDUS.get(cas, {}).get("*")
        if att:
            conf = sum(1 for o in obtenus if o == att)
            bilan[(mo, "conforme" if conf == n else "écart")] += 1
            L.append(f"| `{cas}` | {mo} | {decompte(obtenus)} | {att} | {conf}/{n} |")
        else:
            bilan[(mo, "relevé")] += 1
            L.append(f"| `{cas}` | {mo} | {decompte(obtenus)} | relevé | sans objet |")
L.append("")
L.append("Bilan des attendus fermes (cas entièrement conformes sur les passages, cas avec écart, relevés) : "
         + " ; ".join(f"{mo} {bilan[(mo, 'conforme')]} conformes, {bilan[(mo, 'écart')]} avec écart, {bilan[(mo, 'relevé')]} relevés" for mo in MOTEURS) + ".")
L.append("")
L.append("Taille comptée pour le paragraphe `P#grand` (780 px de large, police de 40 px, plusieurs lignes), en px², médiane [min, max] :")
L.append("")
L.append("| Moteur | `instant-texte` | `texte-contre-image` : entrée du paragraphe | Hauteur de la boîte du paragraphe (px) | Bas de l'image (px) |")
L.append("|---|---|---|---|---|")
for mo in MOTEURS:
    t1 = [e["size"] for m in de(mo, "instant-texte") for e in (m.get("lcp") or []) if e["el"] == "P#grand"]
    t2 = [e["size"] for m in de(mo, "texte-contre-image") for e in (m.get("lcp") or []) if e["el"] == "P#grand"]
    h = [b["bas"] - b["haut"] for m in de(mo, "texte-contre-image") for b in m.get("boites", []) if b["id"] == "grand"]
    bas = [b["bas"] for m in de(mo, "texte-contre-image") for b in m.get("boites", []) if b["id"] == "image"]
    L.append(f"| {mo} | {med(t1) if t1 else 'aucune entrée'} | {med(t2) if t2 else 'aucune entrée'} | {med(h) if h else '?'} | {med(bas) if bas else '?'} |")
L.append("")

(ICI / "RESULTATS.md").write_text("\n".join(L) + "\n", encoding="utf-8")
print(f"RESULTATS.md écrit depuis {source.name} : {len(mesures)} chargements, {sum(1 for m in mesures if 'echec' in m)} échec(s)")
