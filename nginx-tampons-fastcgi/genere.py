"""genere.py <dossier> : trois pages HTML de texte non répétitif"""
import random, sys, os
random.seed(5); mots = [m.strip().lower() for m in open('/usr/share/dict/words') if 3 < len(m) < 12]
os.makedirs(sys.argv[1], exist_ok=True)
for ko in (50, 200, 800):
    t = '<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>Banc</title></head><body>'
    while len(t) < ko * 1024 - 20: t += f'<article class="carte c{random.randint(0, 999)}" data-id="{random.randint(0, 99999)}"><h2 class="titre">{" ".join(random.choice(mots) for _ in range(5))}</h2><p class="texte">{" ".join(random.choice(mots) for _ in range(25))}</p><a class="lien" href="/produit/{random.choice(mots)}/">{random.choice(mots)}</a></article>\n'
    open(f'{sys.argv[1]}/{ko}.html', 'w').write(t + '</body></html>')
