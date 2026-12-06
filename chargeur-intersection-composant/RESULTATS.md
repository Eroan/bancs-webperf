# Résultats : chargeur AwpIntersectionLoader, marge, cible très haute, ordre, nonce, cible absente

Série `serie-2026-12-06T16-34.json`, 2026-12-06, HeadlessChrome/159.0.8154.59 (sans affichage), 5 passages, navigateur et profil neufs à chaque passage, onglet neuf par cas, fenêtre de 1 280 × 800 (charge au départ : inactivité médiane 92.0 %). Chargeur : `awp-intersection-loader.js`, copie exacte du snippet du wiki (empreinte dans `PROTOCOLE.md`). Protocole : `PROTOCOLE.md`.

## Témoins

- OK : page servie une fois et chargeur demandé une fois, par cas
- OK : `/marge` : `scrollY` à 0 à la lecture
- OK : fenêtre de 800 px de haut
- OK : `/nonce` : CSP appliquée (témoin sans nonce refusé)

## Verdicts

| Cas | Attendu | Conforme |
|---|---|---|
| `/marge?e=190` : cible à 190 px sous la fenêtre | `marge-190.js` demandé une fois | 5/5 |
| `/marge?e=210` : cible à 210 px sous la fenêtre | `marge-210.js` jamais demandé | 5/5 |
| `/grande` (cible de 20 000 px), avant défilement | `grande.js` jamais demandé | 5/5 |
| `/grande`, après `scrollTo(0, 900)` | `grande.js` demandé une fois | 5/5 |
| `/ordre` | `inline` d'abord, `lent` avant `rapide:lib`, événements `#c-loaded` de `lent.js` puis `rapide.js` | 5/5 |
| `/nonce` (CSP à nonce en en-tête) | `nonce.js` et en ligne exécutés, attribut `nonce` vide, seul `sans-nonce.js` refusé et jamais demandé | 5/5 |
| `/absente` | `absente.js` jamais demandé | 5/5 |

Journal de la page au premier passage :

```json
{
 "/marge?e=190": [
  "marge-190"
 ],
 "/marge?e=210": [],
 "/grande": [],
 "/ordre": [
  "inline",
  "lent",
  "evt:lent.js",
  "rapide:lib",
  "evt:rapide.js"
 ],
 "/nonce": [
  "attribut-origine:\"\"",
  "propriete-origine:true",
  "inline-nonce",
  "attribut:\"\"",
  "violation:sans-nonce.js",
  "nonce"
 ],
 "/absente": [],
 "/grande après défilement": [
  "grande"
 ]
}
```
