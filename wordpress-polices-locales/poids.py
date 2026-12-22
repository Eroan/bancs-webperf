"""Poids des graisses 400 et 700 : collection Google Fonts de WordPress 7.2 face à l'API CSS2 de Google. Imprime un tableau."""
import json
import re
import urllib.request as u

UA = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/155.0.0.0 Safari/537.36'}
COLLECTION = 'https://s.w.org/images/fonts/wp-7.2/collections/google-fonts-with-preview.json'


def get(adresse, methode='GET'):
    return u.urlopen(u.Request(adresse, headers=UA, method=methode))


def octets(adresses):
    return sum(int(get(a, 'HEAD').headers['content-length']) for a in adresses)


C = {f['font_family_settings']['name']: f['font_family_settings'] for f in json.load(get(COLLECTION))['font_families']}
print('| Police (400 et 700) | Bibliothèque WordPress | API CSS2, latin | API CSS2, latin et latin étendu | Bibliothèque ÷ latin |')
print('|---|---|---|---|---|')
for n in ('Inter', 'Montserrat', 'Roboto', 'Open Sans', 'Poppins', 'Lato'):
    css = get('https://fonts.googleapis.com/css2?family=' + n.replace(' ', '+') + ':wght@400;700&display=swap').read().decode()
    ens = lambda k: set(re.findall(r'/\* ' + k + r' \*/[^}]*?url\((.*?)\)', css))
    b = octets(f['src'] for f in C[n]['fontFace'] if f['fontStyle'] == 'normal' and f['fontWeight'] in ('400', '700'))
    latin, etendu = octets(ens('latin')), octets(ens('latin-ext'))
    print(f'| {n} | {b} | {latin} | {latin + etendu} | {b / latin:.1f} |')
F = [x for f in C.values() for x in f.get('fontFace', [])]
print(f'\nCollection : {len(C)} familles, {len(F)} faces, dont variables : {sum(" " in str(x["fontWeight"]) for x in F)} ; '
      f'avec unicodeRange : {sum("unicodeRange" in x for x in F)}.')
