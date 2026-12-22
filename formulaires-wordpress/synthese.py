"""python3 synthese.py > RESULTATS.md : tableaux tirés de brut/*.jsonl"""
import json,statistics as st
from pathlib import Path
B=Path(__file__).parent/"brut"; O=["contact-form-7","wpforms-lite","fluentform","ninja-forms","formidable","forminator","sureforms"]
ko=lambda o:f"{o/1000:.1f}".replace(".",",")
D={}
for e in O:
    p=B/f"{e}.jsonl"
    if p.exists(): D[e]=[json.loads(l) for l in p.read_text().splitlines() if l.startswith("{")]
print("# Résultats : extensions de formulaires WordPress\n\nProduit par `synthese.py` depuis `brut/`. Octets transférés (gzip d'Apache), médiane de trois passages. Ko = 1 000 octets.\n")
print("## Poids des pages\n\nThème seul, sans extension : 1 feuille (4,7 Ko), 1 script (1,8 Ko).\n")
print("| Extension | Page avec formulaire : feuilles | scripts | jQuery | HTML (Ko) | Page sans formulaire : feuilles | scripts | jQuery | Tiers | Cookies au premier GET |\n|---|---|---|---|---|---|---|---|---|---|")
for e,L in D.items():
    P=[l for l in L if l.get("mode")=="poids"]
    if not P: continue
    m=lambda z,k:int(st.median(x[z][k] for x in P))
    r=lambda z:f"{m(z,'css')} ({ko(m(z,'css_o'))} Ko) | {m(z,'js')} ({ko(m(z,'js_o'))} Ko) | {'oui' if P[0][z]['jquery'] else 'non'}"
    print(f"| {e} {L[0]['version']} | {r('contact')} | {ko(m('contact','html'))} | {r('temoin')} | {', '.join(P[0]['contact']['tiers']) or 'aucun'} | {', '.join(P[0]['contact']['cookies']) or 'aucun'} |")
T=(1,4675,1,1836)   # page sans extension : feuilles, octets, scripts, octets (thème)
print("\n### Ajout par rapport à une page sans aucune extension\n\n| Extension | Page avec formulaire : fichiers | Ko | Page sans formulaire : fichiers | Ko |\n|---|---|---|---|---|")
for e,L in D.items():
    P=[l for l in L if l.get("mode")=="poids" and l["contact"]["formulaires"]]
    if not P: continue
    def q(z):
        m=lambda k:int(st.median(x[z][k] for x in P)); return f"{m('css')+m('js')-T[0]-T[2]} | {ko(m('css_o')+m('js_o')-T[1]-T[3])}"
    print(f"| {e} {L[0]['version']} | {q('contact')} | {q('temoin')} |")
print("\n## Envois\n\nUn passage par cas. « Entrées » et « courriels » : lignes ajoutées en base et appels à `wp_mail()` pendant l'envoi.\n")
def ent(s): return {k:int(v) for k,v in (x.split("=") for x in s.split())}
for e,L in D.items():
    print(f"### {e} {L[0]['version']}\n\n| Cas | Requête d'envoi (code) | Entrées | Courriels | Écouteur du wiki | Texte affiché |\n|---|---|---|---|---|---|")
    for l in L:
        if l.get("mode")!="envoi": continue
        if not l.get("formulaire"): print(f"| {l['cas']} | formulaire absent | | | | |"); continue
        if l.get("bouton"): print(f"| {l['cas']} | bouton d'envoi absent | | | | {l['texte'][:170]} |"); continue
        a,b=ent(l["avant"]),ent(l["apres"]); n=sum(b[k]-a.get(k,0) for k in b if k!="mails")
        q=", ".join(f"`{r['u']}` ({r['s']})" for r in l["requetes"]) or "aucune"
        print(f"| {l['cas']} | {q} | {n} | {b['mails']-a['mails']} | {len([x for x in l.get('dataLayer',[]) if x.get('event')=='form_submit_success']) if l['cas']!='sans-js' else 'sans objet'} | {l['texte'][:170].replace('|','/')} |")
    ev=[l for l in L if l.get("mode")=="envoi" and l["cas"]=="normal"]
    if ev: print("\nÉvénements de l'envoi normal, dans l'ordre : "+", ".join(f"`{n}` ({v})" for v,n in ev[0].get("evenements",[]))+"\n")
c=B/"conditionnel.txt"
if c.exists(): print("## Chargement conditionnel de Contact Form 7 (`conditionnel/`)\n\n```text\n"+c.read_text().strip()+"\n```")
