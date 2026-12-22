# Installe Inter 400 et 700 par l'API REST en vrai téléversement HTTP, comme l'interface, puis active la famille
import json,sys,subprocess,urllib.request,re
H,mdp,coll,theme=sys.argv[1:5]
def curl(*a):
    r=subprocess.run(['curl','-s','-u','banc:'+mdp,*a],capture_output=True,text=True).stdout
    try: return json.loads(r)
    except Exception: return {'brut':r[:300]}
fam=next(f['font_family_settings'] for f in json.load(open(coll))['font_families'] if f['font_family_settings']['name']=='Inter')
R=H+'/index.php?rest_route='
l=curl(R+'/wp/v2/font-families&slug=inter')
if l and isinstance(l,list): i=l[0]['id']; print('déjà installée',i)
else:
    x=curl('-X','POST',R+'/wp/v2/font-families','--form-string','font_family_settings='+json.dumps({'name':'Inter','slug':'inter','fontFamily':fam['fontFamily']})); i=x.get('id'); print('famille',i,x.get('message',''))
    for f in fam['fontFace']:
        if f['fontStyle']!='normal' or f['fontWeight'] not in('400','700'): continue
        p=f'/tmp/inter-{f["fontWeight"]}.woff2'; urllib.request.urlretrieve(f['src'],p)
        s={'fontFamily':'Inter','fontWeight':f['fontWeight'],'fontStyle':'normal','src':'file-0'}
        x=curl('-X','POST',R+f'/wp/v2/font-families/{i}/font-faces','--form-string','font_face_settings='+json.dumps(s),'-F',f'file-0=@{p};type=font/woff2'); print('face',f['fontWeight'],x.get('font_face_settings') or x)
faces=[x['font_face_settings'] for x in curl(R+f'/wp/v2/font-families/{i}/font-faces')]
gs=json.loads(subprocess.run(['bash','wp.sh','eval','echo wp_json_encode(WP_Theme_JSON_Resolver::get_user_global_styles_post_id());'],capture_output=True,text=True).stdout)
x=curl('-X','POST','-H','Content-Type: application/json','-d',json.dumps({'settings':{'typography':{'fontFamilies':{'custom':[{'name':'Inter','slug':'inter','fontFamily':fam['fontFamily'],'fontFace':faces}]}}}}),R+f'/wp/v2/global-styles/{gs}')
print('activation',theme,gs,x.get('message','ok'))
