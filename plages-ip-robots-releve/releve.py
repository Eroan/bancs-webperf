#!/usr/bin/env python3
"""Relevé des plages d'adresses publiées par les opérateurs de robots (listes.tsv) : code HTTP, adresse finale après
redirections, nombre de préfixes IPv4 et IPv6, champ creationTime. Une ligne JSON par liste sur la sortie standard.
Ajoute deux contrôles DNS (inverse puis direct) sur les adresses d'exemple de Google et d'Apple."""
import ipaddress, json, re, socket, sys, tomllib, urllib.request, datetime
from pathlib import Path

UA = {"User-Agent": "Mozilla/5.0 (banc bancs-webperf ; relevé de listes publiques)"}
def lire(url):
    r = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60)
    return r.status, r.geturl(), r.headers.get("Content-Type", ""), r.read().decode("utf-8", "replace")

def prefixes(d):
    out = []
    for p in d.get("prefixes", []):
        v = p.get("ipv4Prefix") or p.get("ipv6Prefix") or p.get("ip_prefix") or p.get("ipv6_prefix")
        if v: out.append(ipaddress.ip_network(v, strict=False))
    return out

listes = {}
print(json.dumps({"date": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"), "python": sys.version.split()[0]}))
for l in (Path(__file__).parent / "listes.tsv").read_text().splitlines():
    if not l or l.startswith("#"): continue
    op, robot, url, forme = l.split("\t")
    e = {"operateur": op, "robot": robot, "url": url}
    try:
        code, finale, ct, corps = lire(url)
        e.update(code=code, url_finale=finale, type=ct.split(";")[0])
        if forme == "html-amazon":
            m = re.search(r'(\{\s*"creationTime".*?"prefixes"\s*:\s*\[.*?\]\s*\})', corps, re.S) or re.search(r'(\{\s*"prefixes".*?\]\s*(?:,\s*"creationTime"\s*:\s*"[^"]*"\s*)?\})', corps, re.S)
            d = json.loads(m.group(1)) if m else {}
            e["json_embarque"] = bool(m)
            cles = sorted({k for p in d.get("prefixes", []) for k in p})
        elif forme == "sail-toml":
            t = tomllib.loads(corps)
            d = {"creationTime": str(t.get("modified")), "prefixes": [{"ipv4Prefix": x} for s in t.get("prefix_sets", []) for x in s.get("ipv4_prefixes", [])]
                 + [{"ipv6Prefix": x} for s in t.get("prefix_sets", []) for x in s.get("ipv6_prefixes", [])]}
            cles = sorted({k for s in t.get("prefix_sets", []) for k in s if k.endswith("_prefixes")})
            e.update(schema=t.get("schema"), services=[s.get("name") for s in t.get("services", [])], exhaustif=[s.get("exhaustive") for s in t.get("services", [])])
        else:
            d = json.loads(corps); cles = sorted({k for p in d.get("prefixes", []) for k in p})
        n = prefixes(d); listes[url] = n
        e.update(prefixes=len(n), ipv4=sum(x.version == 4 for x in n), ipv6=sum(x.version == 6 for x in n), creationTime=d.get("creationTime"), cles_prefixes=cles)
    except Exception as x:
        e["erreur"] = f"{type(x).__name__}: {x}"[:200]
    print(json.dumps(e, ensure_ascii=False))

for ip, domaine, liste in (("192.178.4.1", "googlebot.com", "https://developers.google.com/static/crawling/ipranges/common-crawlers.json"),
                           ("17.58.101.179", "applebot.apple.com", "https://search.developer.apple.com/applebot.json")):
    e = {"dns": ip, "domaine_attendu": domaine, "liste": liste,
         "dans_la_liste": any(ipaddress.ip_address(ip) in r for r in listes.get(liste, []))}
    try:
        nom = socket.gethostbyaddr(ip)[0]; e["inverse"] = nom
        e["direct"] = sorted({a[4][0] for a in socket.getaddrinfo(nom, None)})
        e["verifie"] = nom.rstrip(".").endswith(domaine) and ip in e["direct"]
    except Exception as x:
        e["erreur"] = f"{type(x).__name__}: {x}"[:200]
    print(json.dumps(e, ensure_ascii=False))
