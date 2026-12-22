"""Relevé sans navigateur : HTML et fichiers JavaScript référencés par la page d'accueil de modèles publics (curl, br et gzip)."""
import json,re,subprocess,datetime,html
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/156.0.0.0 Safari/537.36"
def c(*a): return subprocess.run(["curl","-sL","-A",UA,*a],capture_output=True).stdout
poids={}
def p(u):
    u="https:"+u if u.startswith("//") else u
    if u not in poids: poids[u]=int(c("-H","Accept-Encoding: br, gzip","-o","/dev/null","-w","%{size_download}",u) or 0)
    return poids[u]
R=[]
for f,us in json.load(open("modeles.json")).items():
    for u in us:
        t=c("--compressed",u).decode("utf8","replace")
        js=[html.unescape(x) for x in re.findall(r'<script[^>]+src="([^"]+)"',t)+[m for l in re.findall(r"<link[^>]+>",t) if "modulepreload" in l or 'as="script"' in l for m in re.findall(r'href="([^"]+)"',l)]]
        js=[x for x in dict.fromkeys(js) if re.match(r"(https?:)?//",x)]
        css=sum(map(len,re.findall(r"<style[^>]*>(.*?)</style>",t,re.S)))+sum(map(len,re.findall(r'\sstyle="([^"]*)"',t)))
        inl=sum(len(x) for x in re.findall(r"<script(?![^>]+src=)[^>]*>(.*?)</script>",t,re.S))
        img=re.findall(r"<img\b[^>]*>",t); hd=subprocess.run(["curl","-sIL","-A",UA,u],capture_output=True,text=True).stdout.lower()
        g=lambda k:(re.findall(rf"^{k}: (.*?)\r?$",hd,re.M) or [""])[-1]
        R.append(dict(f=f,u=u,html_ko=round(p(u)/1000,1),html_brut_ko=round(len(t.encode())/1000),css_pct=round(100*css/len(t)),script_en_ligne_pct=round(100*inl/len(t)),js_n=len(js),js_ko=round(sum(map(p,js))/1000),bloquants=len([1 for l in re.findall(r"<script[^>]+src=[^>]+>",t) if not re.search(r"\b(async|defer)\b|type=\"module\"",l)]),img=len(img),img_lazy=sum('loading="lazy"' in i for i in img),cache=g("cache-control"),cookies=len(re.findall(r"^set-cookie:",hd,re.M)),serveur=g("server")))
        print(R[-1])
json.dump({"date":str(datetime.date.today()),"R":R},open("brut/releve.json","w"),indent=1)
