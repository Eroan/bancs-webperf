#!/usr/bin/env python3
"""Usage : mesurer.py <préfixe des conteneurs> <port> ; écrit brut/serie-<date>.jsonl puis RESULTATS.md."""
import json, re, subprocess as sp, sys, time
from datetime import datetime, timezone
P, PORT = sys.argv[1], sys.argv[2]
BASE = f"http://localhost:{PORT}"
N, CHAUFFE = 30, 3
def sh(*a): return sp.run(a, check=True, capture_output=True, text=True).stdout
def web(c): return sh("docker", "exec", f"{P}-web", "bash", "-c", c)
def sql(q): return sh("docker", "exec", f"{P}-db", "mariadb", "-uroot", "-pbanc", "-N", "prestashop", "-e", q)
def inactif():
    t = sh("top", "-l", "2", "-n", "0", "-s", "2")
    return float(re.findall(r"([\d.]+)% idle", t)[-1])
def conf(k, v): sql(f"update ps_configuration set value='{v}' where name='{k}'")
def constante(nom, v): web(f"sed -i -E \"s/define\\('{nom}', (true|false)\\)/define('{nom}', {v})/\" config/defines.inc.php")
def opcache(v): web(f"echo 'opcache.enable={v}' > /usr/local/etc/php/conf.d/zz-banc.ini && apachectl -k graceful"); time.sleep(3)
# Témoin positif : état attendu, lu par le PHP du serveur web (temoin-banc.php) avant et après chaque variante.
NORMAL = {"debogage": False, "profilage": False, "cache_smarty": 1, "force_compile": False, "opcache": True}
ECART = {"cache Smarty coupé": {"cache_smarty": 0}, "compilation forcée": {"force_compile": True}, "mode débogage": {"debogage": True},
         "profilage": {"profilage": True}, "OPcache coupé": {"opcache": False}}
def temoin(nom, out, moment):
    attendu = {**NORMAL, **ECART.get(nom, {})}
    for _ in range(10):
        brut = sh("curl", "-s", f"{BASE}/temoin-banc.php")
        try: vu = json.loads(brut.strip().splitlines()[-1])
        except (ValueError, IndexError): vu = brut[-300:]
        if vu == attendu: break
        time.sleep(1)
    corps = sh("curl", "-sL", f"{BASE}/")
    if vu != attendu or ("Load Time" in corps) != (nom == "profilage"):
        sys.exit(f"TÉMOIN EN ÉCHEC, {nom} ({moment}) : vu {vu}, attendu {attendu}, profileur dans la page : {'Load Time' in corps}")
    print(json.dumps({"temoin": nom, "moment": moment, "vu": vu}, ensure_ascii=False), file=out)
VAR = [("témoin (début)", None, None),
       ("cache Smarty coupé", lambda: conf("PS_SMARTY_CACHE", 0), lambda: conf("PS_SMARTY_CACHE", 1)),
       ("compilation forcée", lambda: conf("PS_SMARTY_FORCE_COMPILE", 2), lambda: conf("PS_SMARTY_FORCE_COMPILE", 0)),
       ("mode débogage", lambda: constante("_PS_MODE_DEV_", "true"), lambda: constante("_PS_MODE_DEV_", "false")),
       ("profilage", lambda: constante("_PS_DEBUG_PROFILING_", "true"), lambda: constante("_PS_DEBUG_PROFILING_", "false")),
       ("OPcache coupé", lambda: opcache(0), lambda: opcache(1)),
       ("témoin (fin)", None, None)]
def mesure(url):
    o = sh("curl", "-s", "-o", "/dev/null", "-w", "%{http_code} %{time_starttransfer} %{size_download} %{time_total}", url).split()
    return int(o[0]), float(o[1]) * 1000, int(o[2]), float(o[3]) * 1000
for _ in range(12):
    idle = inactif()
    if idle >= 85: break
    time.sleep(8)
else: sys.exit(f"processeur inactif à {idle} % : série refusée")
sp.run(["docker", "cp", "temoin-banc.php", f"{P}-web:/var/www/html/temoin-banc.php"], check=True, capture_output=True)
html = sh("curl", "-sL", f"{BASE}/")
ACC = sh("curl", "-sL", "-o", "/dev/null", "-w", "%{url_effective}", f"{BASE}/")
cat = re.search(rf'href="({BASE}/(?:[a-z]{{2}}/)?\d+-[a-z-]+)"', html)[1]
prod = re.search(rf'href="({BASE}/[^"]*?\d+-[^"]+\.html)[#"]', html)[1]
PAGES = {"accueil": ACC, "catégorie": cat, "produit": prod}
f = f"brut/serie-{datetime.now(timezone.utc):%Y-%m-%dT%H-%M}.jsonl"
with open(f, "w") as out:
    print(json.dumps({"meta": True, "inactif": idle, "pages": PAGES, "n": N, "prestashop": sql("select value from ps_configuration where name='PS_VERSION_DB'").strip(),
                      "php": web("php -r 'echo PHP_VERSION;'"), "mariadb": sql("select version()").strip()}, ensure_ascii=False), file=out)
    for nom, pose, retire in VAR:
        if pose: pose()
        temoin(nom, out, "avant")
        for u in PAGES.values():
            for _ in range(CHAUFFE): mesure(u)
        for i in range(N):
            for p, u in PAGES.items():
                c, ms, o, tot = mesure(u)
                if c != 200: sys.exit(f"{nom}, {p} : code {c}")
                print(json.dumps({"variante": nom, "page": p, "code": c, "ttfb_ms": round(ms, 1), "total_ms": round(tot, 1), "octets": o}, ensure_ascii=False), file=out)
        temoin(nom, out, "après")
        if retire: retire()
        print(nom, "fait", flush=True)
sp.run([sys.executable, "synthese.py", f], check=True)
