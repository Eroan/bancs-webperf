import sys
a=open('brut/tri-mawk.txt').read(); g=open('brut/tri-gawk.txt').read().split('\n',1)
if '14:20' not in a: print('TÉMOIN EN ÉCHEC'); sys.exit(1)
print('# Résultats : tri d\'un journal pendant une attaque\n'); print(open('brut/lignes.txt').read().strip()+' ; sortie identique sous mawk et '+g[0].split(',')[0]+' : '+('oui' if a==g[1] else 'NON')+'\n')
print('```\n'+a+'```\n\nnginx, 200 appels par cas (compte, cas, code ou chemin arrivé à l\'application) :\n\n```\n'+open('brut/nginx.txt').read()+'```')
