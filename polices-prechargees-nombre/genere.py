"""genere.py <dossier> <police.woff2> <image.jpg> : pages, feuille, script et cinq fichiers de police (même contenu, cinq adresses)."""
import random, shutil, sys
d, police, image = sys.argv[1:]
random.seed(4)
mots = [m.strip().lower() for m in open('/usr/share/dict/words') if 4 < len(m) < 12]
phrase = lambda n: ' '.join(random.choice(mots) for _ in range(n)).capitalize() + '.'
GRAISSES = [700, 400, 600, 500, 800]   # ordre d'utilité : titre, texte, puis trois graisses vues plus bas dans la page
faces = ''.join(f"@font-face{{font-family:Banc;src:url(/f{i}.woff2) format('woff2');font-weight:{g};font-display:swap}}\n" for i, g in enumerate(GRAISSES, 1))
regles = ''.join(f".{random.choice(mots)}-{i}{{margin:{random.randint(0, 90)}px;color:#{random.randint(0, 0xffffff):06x};padding:{random.randint(0, 40)}px {random.randint(0, 40)}px}}\n" for i in range(1500))
base = "body{font:400 18px/1.5 Banc,sans-serif;margin:0 16px}h1{font-weight:700;font-size:40px;line-height:1.15}h2{font-weight:600}nav{font-weight:500}.prix{font-weight:800}img{width:100%;height:auto;display:block}.bas{margin-top:1200px}\n"
open(f'{d}/style.css', 'w').write(faces + base + regles)
open(f'{d}/app.js', 'w').write('var t=[];\n' + ''.join(f't.push("{phrase(9)}");\n' for _ in range(2200)))
for i in range(1, 6):
    shutil.copy(police, f'{d}/f{i}.woff2')
shutil.copy(image, f'{d}/hero.jpg')
corps = ''.join(f'<h2>{phrase(5)}</h2><p>{phrase(90)}</p><p class="prix">{phrase(3)}</p>' for _ in range(25))
texte = phrase(45)
feuille = '<link rel="stylesheet" href="/style.css">'
for cas in ('texte', 'image'):
    for n in range(6):
        for place in ('avant', 'apres'):   # préchargements écrits avant ou après la feuille de style
            pre = ''.join(f'<link rel="preload" href="/f{i}.woff2" as="font" type="font/woff2" crossorigin>' for i in range(1, n + 1))
            tete = pre + feuille if place == 'avant' else feuille + pre
            haut = '<img src="/hero.jpg" width="1200" height="900" fetchpriority="high" alt="">' if cas == 'image' else ''
            p = f'<p>{texte}</p>' if cas == 'texte' else '<p>Texte court.</p>'
            open(f'{d}/{cas}{n}{place}.html', 'w').write(f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>banc</title><meta name="viewport" content="width=device-width">{tete}<script src="/app.js" defer></script></head><body>{haut}<h1>Titre principal de la page mesurée</h1>{p}<div class="bas"><nav>Menu secondaire</nav>{corps}</div></body></html>')
