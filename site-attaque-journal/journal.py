import random,datetime as D
random.seed(5); L=[]; UA=['Mozilla/5.0 (iPhone; CPU iPhone OS 20_1 like Mac OS X)','Mozilla/5.0 (Windows NT 10.0) Chrome/160','Mozilla/5.0 (Macintosh) Firefox/150','Googlebot/2.1']
N=[f'{random.randint(11,190)}.{random.randint(0,255)}.{random.randint(0,255)}.{random.randint(1,254)}' for _ in range(900)]
A=[f'{r}.{i}' for r in ('192.0.2','198.51.100','203.0.113') for i in range(1,101)]+[f'2001:db8:77:{i:x}::1' for i in range(100)]
def l(t,ip,u,c,ua): L.append((t,f'{ip} - - [{t:%d/%b/%Y:%H:%M:%S} +0100] "GET {u} HTTP/2.0" {c} {random.randint(900,60000)} "-" "{ua}"'))
b=D.datetime(2026,12,1,14,0)
for s in range(3600): 
    if random.random()<.99: l(b+D.timedelta(seconds=s),random.choice(N),random.choice(['/','/contact/','/blog/','/blog/?page=2','/produit/a/','/style.css']),random.choice([200]*9+[404]),random.choice(UA))
for s in range(1200,1800):
    for _ in range(50): l(b+D.timedelta(seconds=s),random.choice(A),f'/?s={random.getrandbits(40):x}',random.choice([200,200,504,504,504]),'Mozilla/5.0 (X11; Linux x86_64) Chrome/109')
L.sort(key=lambda x:x[0]); open('brut/access.log','w').write('\n'.join(x[1] for x in L)+'\n'); print('lignes',len(L))
