"""stdin : sortie d'une page PHP ; garde le texte, ou le titre de la page d'erreur de WordPress"""
import re, sys
t = sys.stdin.read(); m = re.search(r"<h1>(.*?)</h1>", t, re.S); print("page d'erreur : " + m.group(1) if m else " ".join(t.split()))
