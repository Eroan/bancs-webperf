#!/usr/bin/env python3
"""Imprime « nom<TAB>URL » pour les neuf cas du protocole. Usage : cas.py <port A> <port B>."""
import sys
from urllib.parse import urlencode
A, B = f"http://localhost:{sys.argv[1]}", f"http://127.0.0.1:{sys.argv[2]}"
page = f"{A}/page"
def hop(base, tao=None):
    q = {"dest": page}
    if tao: q["tao"] = tao
    return f"{base}/hop?{urlencode(q)}"
def depart(cible, ref=None):
    q = {"cible": cible}
    if ref: q["ref"] = ref
    return f"{A}/depart?{urlencode(q)}"
cas = [
    ("meme-origine", hop(A)),
    ("ouverte-sans-tao", hop(B)),
    ("ouverte-tao-etoile", hop(B, "*")),
    ("ouverte-tao-origine", hop(B, A)),
    ("page-sans-tao", depart(hop(B))),
    ("page-tao-etoile", depart(hop(B, "*"))),
    ("page-tao-origine", depart(hop(B, A))),
    ("page-tao-tierce", depart(hop(B, "http://exemple.test"))),
    ("page-no-referrer-tao-etoile", depart(hop(B, "*"), "none")),
]
for nom, url in cas:
    print(f"{nom}\t{url}")
