"""python3 synthese.py : RESULTATS.md depuis brut/*.txt (un fichier par extension)."""
import re
from pathlib import Path
H=Path(__file__).parent; V=dict(re.findall(r"([a-z-]+):([\d.]+)",re.search(r'LISTE:-"([^"]+)"',(H/"run.sh").read_text())[1]))
BRUIT={"recently_activated"}
o=["# Résultats","","WordPress 7.2, PHP 8.4, Apache et nginx servant le même dossier, réseau sortant coupé (aucun service distant joint). Photo de référence importée avant l'extension ; le témoin sans extension est retranché des restes.","",
"| Extension | Photo d'avant, Apache | La même, nginx | Fichiers créés à l'import d'une photo | Restes en base après suppression | Restes en fichiers |","|---|---|---|---|---|---|"]
for s,v in V.items():
    p=H/f"brut/{s}.txt"
    if s=="temoin" or not p.exists(): continue
    t=p.read_text(); srv=t.split("-- servi avant réglage de livraison")[1]
    a=re.search(r"apache : \d+ (\S+), (\d+) octets",srv); n=re.search(r"nginx : \d+ (\S+), (\d+) octets",srv)
    imp=t.split("-- image importée après activation")[1].split("-- servi avant")[0]; ex={}
    for l in re.findall(r"^\s+\./(\S+)$",imp,re.M): e=re.search(r"apres-1[^.]*\.(.+)$",l); ex[e[1]]=ex.get(e[1],0)+1
    r=t.split("-- reste après suppression")[1].split("-- servi après")[0]
    def bloc(k,suiv): 
        m=re.search(rf"^  {k} : \d+\n(.*?)(?=^  {suiv} :|\Z)",r,re.M|re.S); return [x.strip() for x in m[1].splitlines() if x.strip()] if m else []
    op=[x for x in bloc("options","tables") if x not in BRUIT]; ta=bloc("tables","metas"); nb=int(re.search(r'^  options : (\d+)',r,re.M)[1])-('recently_activated' in bloc('options','tables')); tous=[x for x in bloc("fichiers",r"\.htaccess") if not re.search(r"upgrade/index|debug",x)]; fi=[x for x in tous if "apres-1" not in x]; der=[re.search(r"apres-1[^.]*\.(.+)$",x)[1] for x in tous if "apres-1" in x]; fi+=[f"{der.count(e)} dérivés .{e}" for e in sorted(set(der))]; h=bloc(r"\.htaccess","rien")
    f=", ".join(sorted({x.replace("./wp-content/","") for x in fi})) or "aucun"; f=re.sub(r"imagify-backup-[0-9a-f]+","imagify-backup-…",f)
    o.append(f"| {s} {v} | {a[1]}, {a[2]} octets | {n[1]}, {n[2]} octets | {', '.join(f'{c} .{e}' for e,c in sorted(ex.items()))} | {nb} options, {len(ta)} tables | {f}{' ; marqueurs dans .htaccess' if h else ''} |")
(H/"RESULTATS.md").write_text("\n".join(o)+"\n"); print("\n".join(o))
