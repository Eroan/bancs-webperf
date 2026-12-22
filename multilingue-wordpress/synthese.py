"""python3 synthese.py > RESULTATS.md : tableaux tirés de brut/*.jsonl"""
import json,statistics as st
from pathlib import Path
B=Path(__file__).parent/"brut"; O=["temoin","polylang","translatepress-multilingual","gtranslate"]
ko=lambda o:f"{o/1000:.1f}".replace(".",",")
print("# Résultats : extensions multilingues WordPress\n\nProduit par `synthese.py` depuis `brut/`. Octets transférés (gzip d'Apache), médiane de trois passages ; requêtes SQL et durée PHP : médiane de cinq requêtes, sans cache d'objets. Ko = 1 000 octets.\n")
print("| Extension | Page | SQL | PHP (ms) | Feuilles | Scripts | jQuery | Tiers | `Set-Cookie` | Cookies en JS | `lang` servi | `hreflang` | Français dans le HTML servi |\n|---|---|---|---|---|---|---|---|---|---|---|---|---|")
T=[]
for e in O:
    p=B/f"{e}.jsonl"
    if not p.exists(): continue
    L=[json.loads(l) for l in p.read_text().splitlines() if l.startswith("{")]; h=L[0]; pages=list(dict.fromkeys(l["page"] for l in L[1:]))
    for g in pages:
        P=[l for l in L[1:] if l["page"]==g]; m=lambda k:st.median(x[k] for x in P); q=P[0]; s=q["servi"]
        ti=", ".join(f"{k} ({v[0]} req., {ko(v[1])} Ko)" for k,v in q["tiers"].items()) or "aucun"
        print(f"| {e} {h.get('version','')} | {g} | {q['sql']} | {str(q['ms']).replace('.',',')} | {int(m('css'))} ({ko(m('css_o'))} Ko) | {int(m('js'))} ({ko(m('js_o'))} Ko) | {'oui' if q['jquery'] else 'non'} | {ti} | {', '.join(s['cookies']) or 'aucun'} | {', '.join(q['cookies_js']) or 'aucun'} | {s.get('lang') or q['lang_fin']+' (après '+str(s['statut'])+' vers '+s['vers'].replace('http://banc','')+')'} | {', '.join(s['hreflang']) or 'aucun'} | {'oui' if s['francais'] else 'non'} |")
    if "tables_avant" in h:
        d=lambda t:dict(x.split("=") for x in t.split()); a,b=d(h["tables_avant"]),d(h["tables"])
        T.append(f"- **{e}** : "+(", ".join(f"`{k}` {a.get(k,'(table créée)')} → {v}" for k,v in b.items() if a.get(k)!=v) or "aucune ligne ajoutée"))
M={}
for e in O:
    p=B/f"{e}.jsonl"
    if p.exists():
        for l in p.read_text().splitlines():
            l=json.loads(l)
            if "page" in l: M.setdefault((e,l["page"]),[]).append(l["css_o"]+l["js_o"])
        M[e,"sql"]={l["page"]:l["sql"] for l in map(json.loads,p.read_text().splitlines()) if "page" in l}
print("\n## Ajout par rapport au témoin, page d'un article\n\n| Extension | Page | Requêtes SQL en plus | Feuilles et scripts en plus |\n|---|---|---|---|")
for e in O[1:]:
    for g in ("article","article-fr"):
        if (e,g) in M: print(f"| {e} | {g} | {M[e,'sql'][g]-M['temoin','sql']['article']} | {ko(st.median(M[e,g])-st.median(M['temoin','article']))} Ko |")
print("\n## Où vont les traductions : lignes ajoutées par table\n\n"+"\n".join(T))
f=B/"translatepress-multilingual-premiere.txt"
if f.exists(): print("\n## TranslatePress : page française jamais visitée, puis revisitée\n\n```text\n"+f.read_text().strip()+"\n```")
