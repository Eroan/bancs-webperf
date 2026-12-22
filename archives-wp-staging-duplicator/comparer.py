#!/usr/bin/env python3
"""comparer.py <source.sha> <dossier extrait> : absents par famille, contenus différents, fichiers en plus."""
import hashlib, os, sys, collections, unicodedata
n = lambda s: unicodedata.normalize("NFC", s)
src = {}
for l in open(sys.argv[1], encoding="utf-8"):
    src[n(l[66:].rstrip("\n"))] = l[:64]
ext = {}
for d, _, fs in os.walk(sys.argv[2]):
    for f in fs:
        p = os.path.join(d, f)
        ext[n(os.path.relpath(p, sys.argv[2]))] = hashlib.sha256(open(p, "rb").read()).hexdigest()
if not src or not ext: sys.exit("ÉCHEC : liste vide")
def fam(p):
    q = p.split("/")
    if len(q) == 1: return p
    if q[0] in ("wp-admin", "wp-includes", "preprod", "dup-installer"): return q[0] + "/"
    if q[:2] == ["wp-content", "uploads"] and len(q) == 3: return p
    return "/".join(q[:3]) + "/"
communs = [p for p in src if p in ext]
print("source", len(src), "; extraits", len(ext), "; communs", len(communs), "; identiques", sum(src[p] == ext[p] for p in communs))
print("DIFFÉRENTS", [p for p in communs if src[p] != ext[p]])
for titre, s in (("ABSENTS", [p for p in src if p not in ext]), ("EN PLUS", [p for p in ext if p not in src])):
    print(titre); [print("  ", v, k) for k, v in sorted(collections.Counter(map(fam, s)).items())]
