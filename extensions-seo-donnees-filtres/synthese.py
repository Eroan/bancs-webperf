"""Lit brut/ et écrit RESULTATS.md."""
import html
import json
import re
from pathlib import Path

R = Path(__file__).resolve().parent
B = R / "brut"
EXT = [("wordpress-seo", "Yoast SEO 29.1"), ("seo-by-rank-math", "Rank Math 1.0.285"),
       ("all-in-one-seo-pack", "AIOSEO 5.0.7"), ("wp-seopress", "SEOPress 10.5.2"),
       ("autodescription", "The SEO Framework 5.2.3")]
PASSAGES = [("brut-a", "page A, extension activée, ni connectée ni passée"), ("temoin-a", "page A, avant écriture"), ("cles-a", "page A, clés écrites par WP-CLI"),
            ("table-a", "page A, table écrite par le modèle"), ("sans-a", "page A, extension désactivée"),
            ("temoin-n", "page N, avant écriture"), ("cles-n", "page N, noindex par clé"),
            ("table-n", "page N, noindex par la table"), ("sans-n", "page N, extension désactivée"),
            ("filtres-c", "page C, filtres sauf robots"), ("robots-c", "page C, filtre robots seul")]
COEUR = r"wp_(commentmeta|comments|links|options|postmeta|posts|term_relationships|term_taxonomy|termmeta|terms|usermeta|users)"


def lire(nom):
    f = B / nom
    return f.read_text(errors="replace") if f.exists() else ""


def attribut(balise, nom):
    m = re.search(nom + r"""=(["'])(.*?)\1""", balise, re.S)
    return html.unescape(m.group(2)) if m else ""


def tete(h):
    titre = re.search(r"<title[^>]*>(.*?)</title>", h, re.S)
    metas = re.findall(r"<meta\b[^>]*>", h)

    def meta(nom):
        v = [attribut(b, "content") for b in metas if attribut(b, "name").lower() == nom]
        return " / ".join(v) or "(absente)"

    canon = [attribut(b, "href") for b in re.findall(r"<link\b[^>]*>", h) if attribut(b, "rel") == "canonical"]
    types = []
    for s in re.findall(r"<script[^>]*ld\+json[^>]*>(.*?)</script>", h, re.S):
        try:
            d = json.loads(s)
        except ValueError:
            types.append("ILLISIBLE")
            continue
        for n in (d.get("@graph") or [d]) if isinstance(d, dict) else d:
            y = n.get("@type")
            types.append(y if isinstance(y, str) else "+".join(y or ["?"]))
    return [html.unescape(titre.group(1)).strip() if titre else "(absent)", meta("description"), meta("robots"),
            " / ".join(canon) or "(absente)", ", ".join(types) or "(aucun)"]


def plan(nom):
    locs = re.findall(r"<loc>\s*(?:<!\[CDATA\[)?(.*?)(?:\]\]>)?\s*</loc>", lire(nom), re.S)
    return ", ".join(sorted({u.rstrip("/").split("/")[-1].replace("127.0.0.1:8080", "accueil") for u in locs})) or "(vide)"


o = ["# Résultats", "", "Produit par `synthese.py` depuis `brut/`.", ""]
o += ["- " + l for l in lire("journal.txt").splitlines() if l.startswith("TÉMOIN")] + [""]
for e, nom in EXT:
    o += ["## " + nom, "", "| Passage | Titre | Description | Robots | Canonique | Types du graphe |", "|---|---|---|---|---|---|"]
    for k, lib in PASSAGES:
        h = lire(f"{e}-{k}.html")
        if h:
            o.append("| " + " | ".join([lib] + [v.replace("|", "\\|") for v in tete(h)]) + " |")
    tables = [x for x in lire(f"{e}-tables.txt").split() if not re.fullmatch(COEUR, x)]
    o += ["", "- plan de site des pages, noindex écrit sur la page N : " + plan(f"{e}-plan.html"),
          *(["- plan de site, filtre d'exclusion de la page C, cache de l'extension non vidé : " + plan(f"{e}-filtres-plan-cache.html")] if e == "seo-by-rank-math" else []),
          "- plan de site, filtre d'exclusion de la page C : " + plan(f"{e}-filtres-plan.html"),
          "- tables ajoutées : " + (", ".join(tables) or "aucune"), ""]
(R / "RESULTATS.md").write_text("\n".join(o) + "\n")
print("\n".join(o))
