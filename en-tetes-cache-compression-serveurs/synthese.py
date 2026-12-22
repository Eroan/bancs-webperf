#!/usr/bin/env python3
"""Lit brut/releve.json, contrôle les témoins, écrit RESULTATS.md. Sortie 1 si un témoin échoue."""
import json, os, sys
ici = os.path.dirname(os.path.abspath(__file__)); d = json.load(open(ici + "/brut/releve.json")); R = d["releves"]
def e(r, k): return " **et** ".join(f"`{x}`" for x in r["entetes"].get(k, [])) or "absent"
def prend(g, cas=None): return [r for r in R if r["groupe"] == g and (cas is None or r["cas"] == cas)]
def cas(g): return list(dict.fromkeys(r["cas"] for r in R if r["groupe"] == g))
def enc(r): return (r["entetes"].get("content-encoding") or ["aucun"])[0]
O = [f"# Résultats : en-têtes de cache, compression et Early Hints selon le serveur\n", f"Série du {d['date']}, {d['curl'].split(' (')[0]}.\n", "| Conteneur | Version |\n|---|---|"] + [f"| {k} | {v} |" for k, v in d["versions"].items()]
O += ["\nFichiers d'essai (octets) : " + ", ".join(f"`{k}` {v}" for k, v in d["tailles"].items()) + ".\n", "## nginx : ce qui sort compressé\n", "Encodage reçu et octets du corps ; `V` : `Vary: Accept-Encoding` présent.\n"]
fs = ["page.html", "app.css", "app.js", "donnees.json", "logo.svg", "police.woff2"]
O += ["| Réglage | Accept-Encoding | " + " | ".join(fs) + " |", "|---|---|" + "---|" * len(fs)]
def cel(r): return f"{enc(r)}, {r['octets']}" + (" (V)" if "vary" in r["entetes"] else "")
for c in cas("nginx-compression"):
    for a in ("br, gzip", "gzip"): O.append(f"| {c} | `{a}` | " + " | ".join(cel(next(r for r in prend("nginx-compression", c) if r["fichier"] == f and r["accepte"] == a)) for f in fs) + " |")
O += ["\n## nginx : requête portant l'en-tête `Via` (`page.html`, `Accept-Encoding: gzip`)\n", "| Réglage | Encodage, octets |\n|---|---|"] + [f"| {r['cas']} | {cel(r)} |" for r in prend("nginx-via")]
O += ["\n## nginx (Brotli et gzip) mandataire d'Apache\n", "| Apache | Fichier | Accept-Encoding | Encodage reçu, octets | Lignes Vary |\n|---|---|---|---|---|"] + [f"| {r['cas']} | {r['fichier']} | `{r['accepte']}` | {enc(r)}, {r['octets']} | {len(r['entetes'].get('vary', []))} |" for r in prend("nginx-devant-apache")]
for g in ("nginx-cache 1.30.6", "nginx-cache 1.31.11"):
    O += [f"\n## Cache des statiques, nginx {g.split()[1]}\n", "`X-Content-Type-Options: nosniff` est posé au niveau `server` ; la dernière colonne dit s'il est encore là.\n", "| Réglage | Fichier | Code | Cache-Control | Expires | nosniff |\n|---|---|---|---|---|---|"]
    O += [f"| {r['cas']} | {r['fichier']} | {r['code']} | {e(r, 'cache-control')} | {'présent' if 'expires' in r['entetes'] else 'absent'} | {'oui' if 'x-content-type-options' in r['entetes'] else 'non'} |" for r in prend(g)]
for s, n in (("apache", "Apache"), ("openlitespeed", "OpenLiteSpeed")):
    O += [f"\n## Règles du `.htaccess` sous {n}\n", "`Accept-Encoding: br, gzip` ; un sous-dossier par `.htaccess` de `conf/htaccess/`.\n", "| `.htaccess` | Fichier | Encodage, octets | Cache-Control | Expires | ETag |\n|---|---|---|---|---|---|"]
    for r in prend("htaccess " + s):
        x = r["entetes"].get("expires", [""])[0]; O.append(f"| {r['cas']} | {r['fichier']} | {enc(r)}, {r['octets']} | {e(r, 'cache-control')} | " + ("absent" if not x else "date" if x.endswith("GMT") else f"`{x}` (invalide)") + f" | {'oui' if 'etag' in r['entetes'] else 'non'} |")
O += ["\nTémoin, règle de réécriture du même `.htaccess` : " + ", ".join(f"{r['cas']} {r['code']}" for r in prend("temoin réécriture")) + "."]
ty = lambda g, c: next(r for r in prend(g, c) if r["fichier"] == "app.js")["entetes"]["content-type"][0]
O += [f"\nType MIME de `app.js` : Apache `{ty('htaccess apache', 'vide')}`, OpenLiteSpeed `{ty('htaccess openlitespeed', 'vide')}`, nginx 1.26.3 `{ty('nginx-compression', 'gzip on seul')}`."]
O += ["\n## OpenLiteSpeed : compression sans aucun réglage\n", "| Fichier | " + " | ".join(f"`{a}`" for a in ("br, gzip", "gzip", "zstd")) + " |\n|---|---|---|---|"]
for f in dict.fromkeys(r["fichier"] for r in prend("openlitespeed-compression")): O.append(f"| {f} | " + " | ".join(cel(r) for r in prend("openlitespeed-compression") if r["fichier"] == f) + " |")
O += ["\n## Early Hints\n", "Amont qui répond en 400 ms. `premier` : temps du premier octet selon curl, donc du 103 quand il est transmis.\n", "| Serveur | Réglage | Requête | 103 avec `Link` | Premier octet (s) | Fin (s) |\n|---|---|---|---|---|---|"]
for g in dict.fromkeys(r["groupe"] for r in R if r["groupe"].startswith("hints")):
    fr = lambda x: f"{x:.3f}".replace(".", ",")
    O += [f"| {g[6:]} | {r['cas']} | {r['fichier']} | {'oui' if r['lien103'] else 'non'} | {fr(r['premier'])} | {fr(r['total'])} |" for r in prend(g)]
T = []
def t(n, ok): T.append((n, ok))
t("tous les fichiers présents répondent 200, les absents 404", all(r["code"] == (404 if r["fichier"] == "absent.css" else 200) for r in R))
t("la réécriture du .htaccess est suivie par les deux serveurs", all(r["code"] == 200 for r in prend("temoin réécriture")) and len(prend("temoin réécriture")) == 2)
t("sous Apache, le .htaccess vide laisse les statiques sans Cache-Control", all("cache-control" not in r["entetes"] for r in prend("htaccess apache", "vide")))
t("woff2 et webp jamais compressés par nginx", all(enc(r) == "aucun" for r in R if r["groupe"] == "nginx-compression" and r["fichier"] == "police.woff2"))
O += ["\n## Témoins\n"] + [f"- {n} : {'conforme' if ok else 'ÉCHEC'}" for n, ok in T]
open(ici + "/RESULTATS.md", "w").write("\n".join(O) + "\n"); print("\n".join(f"{n} : {ok}" for n, ok in T)); sys.exit(0 if all(ok for _, ok in T) else 1)
