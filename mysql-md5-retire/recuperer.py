#!/usr/bin/env python3
"""Télécharge les 300 extensions les plus installées de wordpress.org dans un dossier (hors dépôt) et écrit la liste datée.
Usage : recuperer.py <dossier> <liste.tsv>"""
import concurrent.futures as cf, json, os, sys, urllib.parse, urllib.request
d, liste = sys.argv[1:3]; os.makedirs(d, exist_ok=True)
def get(u):
    return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "code-reader"}), timeout=180).read()
P = []
for page in (1, 2, 3):
    q = urllib.parse.urlencode({"action": "query_plugins", "request[browse]": "popular", "request[per_page]": 100, "request[page]": page})
    P += json.loads(get("https://api.wordpress.org/plugins/info/1.2/?" + q))["plugins"]
def un(p):
    open(f"{d}/{p['slug']}.zip", "wb").write(get(p["download_link"]))
with cf.ThreadPoolExecutor(6) as ex:
    list(ex.map(un, P))
open(liste, "w").write("".join(f"{p['slug']}\t{p['version']}\t{p['active_installs']}\n" for p in P))
print(len(P), "extensions")
