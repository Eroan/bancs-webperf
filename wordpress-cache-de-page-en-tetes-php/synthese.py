#!/usr/bin/env python3
"""Lit brut/, écrit RESULTATS.md."""
import json
from pathlib import Path

ICI = Path(__file__).parent
B = ICI / "brut"
j = lambda n: json.loads((B / f"{n}.json").read_text(encoding="utf-8"))
L = ["# Résultats : en-têtes et redirections posés en PHP derrière un cache de page WordPress", "",
     "Versions : " + ", ".join((B / "versions.txt").read_text().split("\n")).strip(", ") + ". PHP 8.4, Apache, MariaDB 11.4.", "",
     "## En-têtes et redirection", "",
     "| Cas | Servi par le cache (2e et 3e lectures) | `X-Banc-Php` 1re / 3e | `Cache-Control` 1re / 3e | Cookie de redirection | Cookie `wordpress_logged_in_` | `Accept: */*` servi par le cache |", "|---|---|---|---|---|---|---|"]
NOMS = {"temoin": "sans extension de cache", "cache-enabler": "Cache Enabler", "surge": "Surge", "surge-max-age-0": "Surge, `Cache-Control: max-age=0, no-transform`", "wpsc-origine": "WP Super Cache, réglages d'origine",
        "wpsc-en-tetes": "WP Super Cache, `wpsc_save_headers` à 1", "wpsc-en-tetes-filtre": "le même, en-tête ajouté par le filtre `wpsc_known_headers`"}
val = lambda v: " ; ".join(v) if v else "absent"
for cle, nom in NOMS.items():
    d = j(cle); a = d["article"]
    cache = a[1]["genere"] == a[2]["genere"]
    red = f"{d['redirection']['statut']}" + (" vers " + d["redirection"]["location"][0].replace("http://banc.test", "") if d["redirection"]["location"] else ", page servie")
    con = "servi par le cache" if d["connecte"]["genere"] == a[2]["genere"] else "régénéré"
    L.append(f"| {nom} | {'oui' if cache else 'non'} | {val(a[0]['x-banc-php'])} / {val(a[2]['x-banc-php'])} | `{val(a[0]['cache-control'])}` / `{val(a[2]['cache-control'])}` | {red} | {con} | {'oui' if d['accept_etoile_servi_par_le_cache'] else 'non'} |")
L += ["", "## Plan de site XML, seconde lecture", "", "| Cas | `X-Banc-Php` | Marqueur du plugin | Type servi | En-têtes du plugin |", "|---|---|---|---|---|"]
for cle, nom in NOMS.items():
    s = j(cle)["plan"]["second"]
    L.append(f"| {nom} | {val(s['x-banc-php'])} | {val(s['marqueurs'])} | {val(s['content-type'])} | {json.dumps(s['autres']) if s['autres'] else 'aucun'} |")
f = j("formulaire")
L += ["", "## Formulaire de WP Super Cache, installation neuve", "", f"Envoi du formulaire « Easy » : statut {f['statut_envoi']}. Cases et boutons de l'onglet « Advanced », avant puis après cette activation :", "",
      "| Champ | Valeur | Avant | Après |", "|---|---|---|---|"]
apres = {(c["nom"], c["valeur"]): c["coché"] for c in f["reglages_apres"]}
for c in f["reglages_avant"]:
    o = lambda x: "coché" if x else "non coché"
    k = (c["nom"], c["valeur"])
    L.append(f"| `{c['nom']}` | `{c['valeur']}` | {o(c['coché'])} | {o(apres[k]) if k in apres else 'absent'} |")
L += ["", "Fichier de configuration après activation :", "", "```", (B / "wpsc-config.txt").read_text().strip(), "```"]
lire = lambda n: dict(l.rsplit(" ", 1) for l in (B / n).read_text().splitlines())
av, ap = lire("wpsc-fichiers-avant.txt"), lire("wpsc-fichiers-apres.txt")
L += ["", "## Fichiers en cache avant et après l'enregistrement de l'article `un` (réglages d'origine, dans la durée de vie)", "", "| Fichier | Après l'enregistrement |", "|---|---|"]
for k in av:
    L.append(f"| `{k}` | {'supprimé' if k not in ap else 'conservé' if ap[k] == av[k] else 'régénéré'} |")
L += ["", "## Feuille mise en ligne par le cœur (`wp_maybe_inline_styles()`)", "", "| Cas | `<link>` | Règle en ligne | Filtres appelés |", "|---|---|---|---|"]
for k, v in j("feuilles").items():
    L.append(f"| {k} | {v['link']} | {v['en_ligne']} | {v['filtres']} |")
t = j("temoin")
if t["article"][1]["genere"] == t["article"][2]["genere"] or t["redirection"]["statut"] != 302 or not t["article"][2]["x-banc-php"]:
    raise SystemExit("TÉMOIN EN ÉCHEC")
(ICI / "RESULTATS.md").write_text("\n".join(L) + "\n", encoding="utf-8")
print("\n".join(L))
