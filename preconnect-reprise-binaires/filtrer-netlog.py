"""Extrait d'un NetLog réduit aux sources du banc (page locale, origines du banc) et à leurs dépendances.
Les requêtes de fond du navigateur (services Google, mises à jour) sont écartées ; toute clé d'API restante est masquée.
Usage : python3 filtrer-netlog.py <netlog.json> <sortie.json> [motif ...]  (défaut : localhost 127.0.0.1 jsdelivr)"""
import json, re, sys
src, out, motifs = sys.argv[1], sys.argv[2], sys.argv[3:] or ["localhost", "127.0.0.1", "jsdelivr"]
d, _ = json.JSONDecoder().raw_decode(open(src, encoding="utf-8").read())
ev = d["events"]
srcs = {e["source"]["id"] for e in ev if any(m in json.dumps(e.get("params", {})) for m in motifs)}
change = True
while change:  # dépendances dans les deux sens, jusqu'au point fixe
    change = False
    for e in ev:
        p = e.get("params", {})
        for k in ("source_dependency", "socket_source_dependency"):
            dep = p.get(k)
            if isinstance(dep, dict):
                a, b = e["source"]["id"], dep["id"]
                if a in srcs and b not in srcs: srcs.add(b); change = True
                if b in srcs and a not in srcs: srcs.add(a); change = True
garde = [e for e in ev if e["source"]["id"] in srcs]
texte = json.dumps({"constants": d["constants"], "events": garde}, ensure_ascii=False)
texte, n = re.subn(r"AIza[0-9A-Za-z_\-]{35}", "AIza_MASQUEE", texte)
texte = re.sub(r"rr\d+---sn-[a-z0-9-]+\.gvt1\.com", "rrN---sn-MASQUE.gvt1.com", texte)  # nœud de cache : situe le fournisseur d'accès
if not garde:
    sys.exit("EXTRAIT VIDE : aucun événement ne correspond aux motifs")
open(out, "w", encoding="utf-8").write(texte)
print(f"événements gardés {len(garde)} / {len(ev)}, sources {len(srcs)}, clés masquées {n}")
