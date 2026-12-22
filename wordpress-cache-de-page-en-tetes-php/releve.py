#!/usr/bin/env python3
"""Relevés HTTP du banc, sortie JSON. Argument : nom du lot (« feuilles », « formulaire », sinon relevé d'un cache)."""
import html
import json
import os
import re
import subprocess
import sys
import tempfile
import time

PORT = os.environ["PORT"]
JAR = os.path.join(tempfile.gettempdir(), "edl-obs-cp.jar")
UA = "Mozilla/5.0 (X11; Linux x86_64) Chrome/159.0.0.0"
ACCEPT = "Accept: text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8"


def curl(url, *extra, accept=ACCEPT):
    r = subprocess.run(["curl", "-s", "-i", "--connect-to", f"banc.test:80:127.0.0.1:{PORT}", "-H", accept, "-A", UA, *extra,
                        "http://banc.test" + url], capture_output=True, check=True).stdout.decode("utf-8", "replace")  # octets : text=True avale les \\r
    tete, _, corps = r.partition("\r\n\r\n")
    en = {}
    for ligne in tete.split("\r\n")[1:]:
        k, _, v = ligne.partition(":")
        en.setdefault(k.lower(), []).append(v.strip())
    return int(tete.split()[1]), en, corps


def lire(url, *extra, accept=ACCEPT):
    s, en, c = curl(url, *extra, accept=accept)
    g = re.search(r"genere:([\d.]+)", c)
    m = re.findall(r"<!--[^>]*(?:[Cc]ache|Dynamic page)[^>]*-->", c)
    return {"statut": s, "x-banc-php": en.get("x-banc-php"), "cache-control": en.get("cache-control"), "genere": g and g[1],
            "marqueurs": [x.strip()[:110] for x in m], "content-type": en.get("content-type"), "location": en.get("location"),
            "autres": {k: v for k, v in en.items() if "cache" in k and k != "cache-control"}}


def champs(tab):
    _, _, c = curl(f"/wp-admin/options-general.php?page=wpsupercache&tab={tab}", "-b", JAR, "-c", JAR)
    res = []
    for t in re.findall(r"<input[^>]*>", c):
        a = {k: html.unescape(v) for k, v in re.findall(r"([\w-]+)=['\"]([^'\"]*)['\"]", t)}
        if a.get("type") in ("checkbox", "radio"):
            res.append({"nom": a.get("name"), "valeur": a.get("value"), "type": a["type"], "coché": bool(re.search(r"\bchecked\b", t))})
    return c, res


lot = sys.argv[1]
if lot == "feuilles":
    out = {}
    cas = {"sans path": "?feuille=1", "avec path": "?feuille=path", "sans path, filtre qui la retire": "?feuille=1&retire=1",
           "avec path, filtre qui la retire": "?feuille=path&retire=1"}
    for nom, q in cas.items():
        _, _, c = curl("/un/" + q)
        out[nom] = {"link": len(re.findall(r"<link[^>]+feuille\.css", c)), "en_ligne": c.count(".banc-temoin-feuille"),
                    "filtres": re.search(r"filtres (src:\d tag:\d)", c)[1]}
elif lot == "formulaire":
    if os.path.exists(JAR):
        os.remove(JAR)
    curl("/wp-login.php", "-c", JAR)
    curl("/wp-login.php", "-b", JAR, "-c", JAR, "-d", "log=banc&pwd=banc&testcookie=1&wp-submit=1")
    champs("easy")
    c, facile = champs("easy")
    _, avant = champs("settings")
    nonce = re.search(r'name="_wpnonce" value="([^"]+)"', c)
    s, _, _ = curl("/wp-admin/options-general.php?page=wpsupercache&tab=easy", "-b", JAR, "-c", JAR, "-d",
                   f"action=easysetup&wp_cache_easy_on=1&_wpnonce={nonce[1] if nonce else ''}")
    _, facile2 = champs("easy")
    _, apres = champs("settings")
    out = {"nonce": bool(nonce), "statut_envoi": s, "facile_avant": facile, "facile_apres": facile2, "reglages_avant": avant, "reglages_apres": apres}
else:
    out = {"article": []}
    for _ in range(3):
        out["article"].append(lire("/un/"))
        time.sleep(1)
    out["redirection"] = lire("/un/", "-b", "banc_redirige=1")
    curl("/")
    curl("/deux/")
    time.sleep(1)
    _, en, _ = curl("/wp-sitemap.xml")
    time.sleep(2)
    out["plan"] = {"premier_x-banc-php": en.get("x-banc-php"), "second": lire("/wp-sitemap.xml")}
    a = [lire("/deux/", accept="Accept: */*")["genere"] for _ in range(2)]
    out["accept_etoile_servi_par_le_cache"] = a[0] == a[1]
    out["connecte"] = lire("/un/", "-b", "wordpress_logged_in_test=1")
json.dump(out, sys.stdout, ensure_ascii=False, indent=1)
