#!/usr/bin/env python3
"""Relevé : une requête curl par cas, en-têtes lus tels quels ; écrit brut/releve.json. Usage : python3 releve.py"""
import datetime, json, os, re, subprocess
ici = os.path.dirname(os.path.abspath(__file__)); L = []
def curl(url, *a):
    r = subprocess.run(["curl", "-sk", "-m", "10", "-o", "/dev/null", "-D", "-", "-w", "\n@@%{http_code} %{http_version} %{size_download} %{time_starttransfer} %{time_total}", *a, url], capture_output=True, text=True, errors="replace")
    t, _, w = r.stdout.partition("\n@@"); code, v, octets, prem, total = (w.split() + ["0"] * 5)[:5]
    blocs = [b for b in re.split(r"\r?\n\r?\n", t.strip()) if b.startswith("HTTP/")]
    f = blocs[-1] if blocs else ""
    h = {}
    for l in f.splitlines()[1:]:
        k, _, x = l.partition(":"); h.setdefault(k.lower(), []).append(x.strip())
    return dict(code=int(code), http=v, octets=int(octets), premier=float(prem), total=float(total), info=[b.splitlines()[0].split()[1] for b in blocs[:-1]],
                lien103=any(re.search(r"(?im)^link:", b) for b in blocs[:-1]), entetes={k: h[k] for k in ("content-type", "content-encoding", "vary", "cache-control", "expires", "etag", "last-modified", "link", "x-content-type-options", "server", "content-length") if k in h})
def rel(groupe, cas, fichier, url, enc=None, *a):
    o = (["-H", f"Accept-Encoding: {enc}"] if enc else []) + list(a)
    L.append(dict(groupe=groupe, cas=cas, fichier=fichier, accepte=enc, **curl(url, *o)))
H = "http://127.0.0.1:"
# A. compression nginx
for p, cas in ((18181, "gzip on seul"), (18182, "gzip réglé"), (18184, "brotli et gzip"), (18185, "brotli seul, sans gzip_vary")):
    for f in ("page.html", "app.css", "app.js", "donnees.json", "logo.svg", "police.woff2"):
        for e in ("br, gzip", "gzip"): rel("nginx-compression", cas, f, f"{H}{p}/{f}", e)
for p, cas in ((18181, "gzip on seul"), (18182, "gzip réglé, gzip_proxied any"), (18183, "gzip réglé, gzip_proxied off")):
    for via in ((), ("-H", "Via: 1.1 cdn")): rel("nginx-via", cas + (", requête avec Via" if via else ", requête sans Via"), "page.html", f"{H}{p}/page.html", "gzip", *via)
for p, cas in ((18186, "Apache compresse (mod_deflate)"), (18187, "Apache avec SetEnv no-gzip 1")):
    for f in ("page.html", "app.css"):
        for e in ("br, gzip", "gzip", "br"): rel("nginx-devant-apache", cas, f, f"{H}{p}/{f}", e)
# B. cache des statiques, nginx
for v, x in (("1.30.6", 0), ("1.31.11", 1)):
    for n, cas in ((91, "aucun réglage"), (92, "expires 1y"), (93, "expires 1y et add_header Cache-Control"), (94, "bloc recommandé"), (95, "bloc recommandé et add_header_inherit merge au niveau server"), (96, "bloc recommandé et add_header_inherit merge dans la location")):
        for f in ("app.css", "app.css?ver=6.5", "style.4f8d9a1c.css", "photo.webp", "page.html", "absent.css"): rel("nginx-cache " + v, cas, f, f"{H}18{x}{n}/{f}")
# C. .htaccess sous Apache et OpenLiteSpeed
for srv, p in (("apache", 18080), ("openlitespeed", 18090)):
    for cas in sorted(os.listdir(ici + "/conf/htaccess")):
        for f in ("app.css", "app.js", "app.css?ver=6.5", "style.4f8d9a1c.css", "police.woff2", "photo.webp", "page.html"):
            rel("htaccess " + srv, cas, f, f"{H}{p}/cas/{cas}/{f}", "br, gzip")
for srv, p in (("apache", 18080), ("openlitespeed", 18090)): rel("temoin réécriture", srv, "temoin-reecriture", f"{H}{p}/cas/temoin-reecriture/temoin-reecriture")
for f in ("app.css", "app.js", "donnees.json", "logo.svg", "page.html", "page.php", "police.woff2"):
    for e in ("br, gzip", "gzip", "zstd"): rel("openlitespeed-compression", "sans réglage", f, f"{H}18090/{f}", e)
# D. Early Hints
S = "https://127.0.0.1:"; N = ("-H", "Sec-Fetch-Mode: navigate")
for v, x in (("1.30.6", 0), ("1.31.11", 1)):
    for n, cas in ((443, "early_hints conditionné (map)"), (444, "sans directive"), (445, "early_hints 1")):
        for k, o in (("HTTP/2, navigation", ("--http2",) + N), ("HTTP/2, sans Sec-Fetch-Mode", ("--http2",)), ("HTTP/1.1, navigation", ("--http1.1",) + N)): rel("hints nginx " + v, cas, k, f"{S}19{x}{n - 400}/", None, *o)
for p, cas in ((18443, "H2EarlyHints on"), (18444, "H2EarlyHints absent")):
    for k, o in (("HTTP/2", "--http2"), ("HTTP/1.1", "--http1.1")): rel("hints apache", cas + ", H2EarlyHint dans la configuration", k, f"{S}{p}/lent.cgi", None, o); rel("hints apache", cas + ", H2EarlyHint dans le .htaccess", k, f"{S}{p}/hint-htaccess/lent.cgi", None, o)
for k, o in (("HTTP/2", "--http2"), ("HTTP/1.1", "--http1.1")):
    rel("hints caddy", "reverse_proxy, sans réglage", k, f"{S}19500/", None, o)
    rel("hints frankenphp", "headers_send(103)", k, f"{S}19501/hints.php", None, o)
def v(n, *c): return subprocess.run(["docker", "exec", "edl-http-cache-compression-" + n, *c], capture_output=True, text=True, stdin=subprocess.DEVNULL)
vers = {n: " ".join((lambda r: r.stdout + r.stderr)(v(n, *c)).split())[:160] for n, c in {"nginxbr": ("nginx", "-v"), "nginx1.30.6": ("nginx", "-v"), "nginx1.31.11": ("nginx", "-v"), "apache": ("httpd", "-v"), "ols": ("cat", "/usr/local/lsws/VERSION"), "caddy": ("caddy", "version"), "frankenphp": ("frankenphp", "version")}.items()}
json.dump(dict(date=datetime.date.today().isoformat(), curl=subprocess.run(["curl", "-V"], capture_output=True, text=True).stdout.splitlines()[0], versions=vers, tailles={f: os.path.getsize(f"{ici}/www/{f}") for f in sorted(os.listdir(ici + "/www"))}, releves=L), open(ici + "/brut/releve.json", "w"), ensure_ascii=False, indent=1)
print(len(L), "relevés", vers)
