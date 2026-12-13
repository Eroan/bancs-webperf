#!/usr/bin/env python3
"""Synthèse du banc : lit brut/sortie.txt et écrit RESULTATS.md. Témoins : les quatre étapes numérotées du scénario
figurent dans la sortie ; avant chaque passage, chaque article porte le même nombre de révisions (au moins 12) ;
le contenu publié de chaque article est le même avant et après. Sort en erreur sinon."""
import json
import re
import sys
from datetime import date
from pathlib import Path

ICI = Path(__file__).parent
brut = (ICI / "brut" / "sortie.txt").read_text(encoding="utf-8").splitlines()
E = {}
for l in brut:
    if l.startswith("JSON "):
        d = json.loads(l[5:])
        E[d["etape"]] = d
etapes = [l for l in brut if l.startswith("### ")]
prune = [l[6:] for l in brut if l.startswith("PRUNE ") and l[6:].strip()]
sansyes = [l[8:] for l in brut if l.startswith("SANSYES ") and l[8:].strip()]
temoins = [l for l in brut if l.startswith("TÉMOIN")]
echecs = []
if len(etapes) != 4:
    echecs.append(f"{len(etapes)} étapes numérotées sur 4")
attendues = ("cli-avant", "cli-sans-yes", "cli-apres", "sql-avant", "sql-apres-revisions", "sql-apres-metas")
for k in attendues:
    if k not in E:
        echecs.append(f"étape {k} absente")
if echecs:
    sys.exit("série incomplète : " + " ; ".join(echecs))
for k in ("cli-avant", "sql-avant"):
    n = {a["revisions"] for a in E[k]["etat"]}
    if len(n) != 1 or min(n) < 12:
        echecs.append(f"{k} : révisions par article {sorted(n)}")
if [a["ids"] for a in E["cli-sans-yes"]["etat"]] != [a["ids"] for a in E["cli-avant"]["etat"]]:
    echecs.append("sans --yes : des révisions ont été supprimées")
for avant, apres in (("cli-avant", "cli-apres"), ("sql-avant", "sql-apres-metas")):
    if [a["contenu_publie"] for a in E[avant]["etat"]] != [a["contenu_publie"] for a in E[apres]["etat"]]:
        echecs.append(f"{apres} : contenu publié modifié")


def gardees_sont_les_dernieres(avant, apres):
    return all(b["ids"] == a["ids"][: len(b["ids"])] for a, b in zip(E[avant]["etat"], E[apres]["etat"]))


def ligne(k, lib):
    d = E[k]
    return f"| {lib} | {', '.join(str(a['revisions']) for a in d['etat'])} | {sum(a['revisions'] for a in d['etat'])} | {d['crochet_wp_delete_post_revision']} | {d['metas_orphelines']} |"


d0 = E["cli-avant"]
L = ["# Résultats : réduire les révisions à cinq par contenu, `wp post revision prune` contre le SQL", "",
     f"Relevé du {date.today().isoformat()}, WordPress {d0['wordpress']}, PHP {d0['php']}, base {d0['base']} "
     "(images Docker `wordpress:php8.6-apache` et `wordpress:cli-php8.6`). " + " ; ".join(t.replace("TÉMOIN : ", "") for t in temoins) + ".", "",
     "Témoins : " + ("conformes" if not echecs else "EN ÉCHEC : " + " ; ".join(echecs)) + ".", "",
     f"Jeu d'essai, recréé à l'identique avant chaque passage : {len(d0['etat'])} articles publiés, modifiés 12 fois chacun. "
     "Un mu-plugin du banc pose une méta sur chaque révision créée et compte les passages par le crochet `wp_delete_post_revision`.", "",
     "| Étape | Révisions par article | Révisions en tout | Passages par `wp_delete_post_revision` | Métas sans contenu |", "|---|---|---|---|---|",
     ligne("cli-avant", "WP-CLI, avant"), ligne("cli-sans-yes", "WP-CLI, après `wp post revision prune --latest=5` sans `--yes`, entrée standard fermée"),
     ligne("cli-apres", "WP-CLI, après `wp post revision prune --latest=5 --yes`"),
     ligne("sql-avant", "SQL, avant"), ligne("sql-apres-revisions", "SQL, après la première requête (révisions)"),
     ligne("sql-apres-metas", "SQL, après la seconde requête (métas)"), "",
     f"Révisions gardées = les plus récentes de chaque article (identifiants les plus élevés) : WP-CLI {'oui' if gardees_sont_les_dernieres('cli-avant', 'cli-apres') else 'NON'}, "
     f"SQL {'oui' if gardees_sont_les_dernieres('sql-avant', 'sql-apres-metas') else 'NON'}.", "",
     "Sortie de `wp post revision prune --latest=5`, sans `--yes`, entrée standard fermée :", "", "```"] + sansyes + ["```", "",
     "Sortie de `wp post revision prune --latest=5 --yes` :", "", "```"] + prune + ["```", ""]
(ICI / "RESULTATS.md").write_text("\n".join(L), encoding="utf-8")
print("RESULTATS.md écrit : témoins " + ("conformes" if not echecs else "EN ÉCHEC : " + " ; ".join(echecs)))
sys.exit(1 if echecs else 0)
