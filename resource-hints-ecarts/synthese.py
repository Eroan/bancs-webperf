#!/usr/bin/env python3
"""Synthèse du banc resource-hints-ecarts : imprime RESULTATS.md depuis brut/serie-*.json."""
import glob, json, os, sys
src = sys.argv[1] if len(sys.argv) > 1 else sorted(glob.glob("brut/serie-*.json"))[-1]
d = json.load(open(src)); P = d["passages"]; N = len(P)
A, Bo = "http://127.0.0.1:<port A>", "http://localhost:<port B>"
REQ = [("A/r/sans-as.js", "`preload` sans `as` (ressource non utilisée par la page)", 0),
       ("B/r/police.woff2", "police : `preload as=font` sans `crossorigin` + `@font-face`", 2),
       ("B/r/police-ok.woff2", "police : `preload as=font crossorigin` + `@font-face` (témoin)", 1),
       ("A/r/module.js", "module : `preload as=script` + `<script type=module>`", 2),
       ("A/r/async.js", "`preload as=script` + `<script async>`", 1),
       ("A/r/inutile.png", "`preload as=image` jamais utilisé", 1),
       ("A/r/ok.css", "`preload as=style` + feuille de style (témoin)", 1)]
MSG = [("must have a valid `as` value", "« <link rel=preload> must have a valid `as` value »"),
       (f"preload for '{Bo}/r/police.woff2' is found, but is not used because the request credentials mode does not match", "police sans `crossorigin` : « credentials mode does not match »"),
       (f"preload for '{A}/r/module.js' is found, but is not used because the request credentials mode does not match", "module préchargé par `preload` : « credentials mode does not match »"),
       (f"{A}/r/inutile.png was preloaded using link preload but not used within a few seconds", "image inutile : « preloaded using link preload but not used within a few seconds »"),
       (f"{Bo}/r/police.woff2 was preloaded using link preload but not used within a few seconds", "police sans `crossorigin` : même avertissement « not used »"),
       (f"{A}/r/module.js was preloaded using link preload but not used within a few seconds", "module préchargé par `preload` : même avertissement « not used »"),
       (f"{Bo}/r/police-ok.woff2 was preloaded using link preload but not used", "police avec `crossorigin` (témoin) : avertissement « not used »"),
       (f"{A}/r/ok.css was preloaded using link preload but not used", "feuille de style (témoin) : avertissement « not used »")]
EXT = {"preloadSansAs": [f"{A}/r/sans-as.js"], "sansCrossorigin": [f"{Bo}/", f"{Bo}/r/police.woff2"], "nbPreconnect": 1,
       "scriptsPrecharges": [f"module, modulepreload attendu : {A}/r/module.js", f"async ou defer : {A}/r/async.js"],
       "indicesInutiles": ["http://inutile.test/"]}
temoins = [("page servie une fois par passage", all(p["requetes"].get("A/", 0) == 1 for p in P)),
           ("témoins demandés une seule fois (feuille de style, police avec crossorigin)", all(p["requetes"].get("A/r/ok.css") == 1 and p["requetes"].get("B/r/police-ok.woff2") == 1 for p in P)),
           ("extrait exécuté sans exception", all(p["erreur"] is None for p in P))]
L = ["# Résultats : écarts de resource hints, requêtes, avertissements et extrait de contrôle\n",
     f"Série `{os.path.basename(src)}`, {d['date'][:10]}, {d['navigateur']} (sans affichage), {N} passages, navigateur et profil neufs à chaque passage, "
     f"réponses en `no-store` (charge au départ : {d.get('charge')}). Origine A `{A}` (page), origine B `{Bo}` (polices, CORS `*`). Protocole : `PROTOCOLE.md`.\n",
     "## Témoins\n"] + [f"- {'OK' if v else 'ÉCHEC'} : {n}" for n, v in temoins]
L += ["", "## Requêtes reçues par le serveur\n", "| Ressource | Montage | Attendu | Observé (valeurs distinctes) | Conforme |", "|---|---|---|---|---|"]
for cle, txt, att in REQ:
    v = [p["requetes"].get(cle, 0) for p in P]
    L.append(f"| `{cle}` | {txt} | {att} | {', '.join(map(str, sorted(set(v))))} | {sum(x == att for x in v)}/{N} |")
L += ["", "## Avertissements de la console\n", "| Avertissement | Passages où il paraît |", "|---|---|"]
for motif, txt in MSG:
    L.append(f"| {txt} | {sum(any(motif in m for m in p['messages']) for p in P)}/{N} |")
L += ["", "## Extrait de contrôle de la fiche (`extrait.js`), 6 s après `load`\n", "| Clé | Attendu | Conforme |", "|---|---|---|"]
for k, att in EXT.items():
    L.append(f"| `{k}` | `{json.dumps(att, ensure_ascii=False)}` | {sum((p['extrait'] or {}).get(k) == att for p in P)}/{N} |")
L += ["", "Sortie de l'extrait au premier passage :", "", "```json", json.dumps(P[0]["extrait"], ensure_ascii=False, indent=1), "```"]
open("RESULTATS.md", "w").write("\n".join(L) + "\n")
print("\n".join(L))
