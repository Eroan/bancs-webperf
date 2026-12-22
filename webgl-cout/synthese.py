import json,sys
R=json.load(open('brut/serie.json')); print('# Résultats : coût de WebGL et three.js\n')
if R['boucle']['visible']['gardee']<10 or not R['lcp-canvas_dessine'] or R['lcp-image']!=['IMG']: print('TÉMOIN EN ÉCHEC',R); sys.exit(1)
k=lambda n: f'{n/1000:.0f} Ko'
print(f"three {R['three']}, Chromium {R['chromium']}\n\n| Paquet esbuild | minifié | gzip 9 | Brotli 11 |\n|---|---|---|---|")
for n,p in R['poids'].items(): print(f"| {n} | {k(p['brut'])} | {k(p['gzip'])} | {k(p['brotli'])} |")
c=R['contextes']; print(f"\n- Contextes créés : {c['crees']} ; perdus : n° {', '.join(map(str,c['perdus'])) or 'aucun'}\n\n| Images en 1 s | canevas visible | hors écran | retour à l'écran |\n|---|---|---|---|")
for n,b in (('mouvement normal',R['boucle']),('mouvement réduit',R['boucle_reduit'])):
    for t in ('nue','gardee'): print(f"| {n}, boucle {t} | {b['visible'][t]} | {b['hors'][t]} | {b['retour'][t]} |")
print(f"\n- Images dessinées au total par la boucle gardée en mouvement réduit : {R['boucle_reduit']['total_gardee']}\n- Candidats LCP, canevas seul : {R['lcp-canvas'] or 'aucun'} ; canevas sur une image détaillée : {', '.join(R['lcp-image'])} ; image SVG en aplats, seule : {R['lcp-aplat'] or 'aucun'}")
m=R['memoire']; print('- Mémoire de three (géométries, textures) : '+' ; '.join(f"{n} {v['geometries']}, {v['textures']}" for n,v in m.items()))
print('- Pixels d\'un canevas de 390 × 844 : '+' ; '.join(f"densité {d} : {390*844*d*d/1e6:.2f} millions" for d in (1,1.5,2,3)))
