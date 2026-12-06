# Protocole : que coûtent les écarts courants de resource hints, et l'extrait de contrôle les voit-il ?

Écrit le 2026-12-06, avant la série, après un passage d'essai du même jour (non publié) qui a fixé la liste des
avertissements relevés. Contrôle précédent non publié : 2026-10-02 sous Chrome 154.

## Question

La fiche du wiki `resource-hints-pertinents-et-utilises` décrit des écarts de `preload`, `preconnect` et
`dns-prefetch` et donne un extrait de console (copié tel quel dans `extrait.js`) qui les liste. Sous Chrome 159,
chaque écart produit-il l'effet annoncé (requête absente ou doublée, avertissement de la console), et l'extrait
les liste-t-il ?

## Montage

- `banc.mjs` : deux serveurs locaux (ports choisis par le système, marqueur `/__banc`), réponses en
  `Cache-Control: no-store`, chaque requête comptée par chemin. Origine A `http://127.0.0.1:<port>` sert la page ;
  origine B `http://localhost:<port>` sert les polices, avec `Access-Control-Allow-Origin: *`.
- Page : `preconnect` vers B sans `crossorigin` ; `dns-prefetch` vers `http://inutile.test` ; `preload` sans `as` ;
  `preload as=font` sans `crossorigin` d'une police utilisée par `@font-face` ; même chose avec `crossorigin`
  (témoin) ; `preload as=script` d'un script ensuite chargé en `type=module` ; `preload as=script` d'un script
  `async` ; `preload as=image` jamais utilisé ; `preload as=style` d'une feuille ensuite chargée (témoin). Les
  polices sont 64 octets nuls : la requête compte, le décodage échoue (avertissement attendu, sans objet ici).
- `cdp.mjs` : client CDP sans dépendance ; `chrome-headless-shell` 159.0.8154.59 (Chrome for Testing,
  `vendor/recuperer-chrome.sh`, empreinte contrôlée), navigateur et profil neufs à chaque passage. Avertissements
  relevés par `Log.entryAdded` et `Runtime.consoleAPICalled` ; extrait évalué en mode console (`replMode`) 6 s
  après `load`.
- 5 passages. Banc de verdicts et de comptes, sans durée publiée : la charge du poste est relevée au départ et
  imprimée, pas gardée. Ports remplacés par `<port A>` et `<port B>` dans le brut. `synthese.py` imprime
  `RESULTATS.md`.

## Attendus (écrits avant la série)

| Écart | Requêtes | Avertissement |
|---|---|---|
| `preload` sans `as` | 0 | « must have a valid `as` value » |
| police préchargée sans `crossorigin` | 2 | « credentials mode does not match », puis « not used within a few seconds » |
| police préchargée avec `crossorigin` (témoin) | 1 | aucun sur le préchargement |
| module préchargé par `preload as=script` | 2 | « credentials mode does not match », puis « not used within a few seconds » |
| script `async` préchargé | 1 | aucun (l'escalade de priorité ne produit pas d'avertissement) |
| image préchargée jamais utilisée | 1 | « preloaded using link preload but not used within a few seconds » |
| feuille de style préchargée puis chargée (témoin) | 1 | aucun |

Extrait : `preloadSansAs` = le script sans `as` ; `sansCrossorigin` = le `preconnect` vers B et la police sans
`crossorigin` ; `nbPreconnect` = 1 ; `scriptsPrecharges` = le module et le script `async` ; `indicesInutiles` =
`http://inutile.test/` (le `preconnect` vers B sert aux polices, il n'y figure pas).

## Témoins

- Page servie une fois par passage ; feuille de style et police avec `crossorigin` demandées une seule fois.
- Extrait exécuté sans exception.

## Limites

- Chrome seul. Le coût en connexions du `preconnect` sans `crossorigin` (connexion rouverte pour la police) n'est
  pas mesuré ici : le banc compte des requêtes, pas des connexions.
- Le délai de l'avertissement « not used » après `load` n'est pas mesuré (machine non gardée).
