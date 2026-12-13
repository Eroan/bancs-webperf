# Protocole : ressource tierce dont le serveur ne répond jamais

Questions :

1. Quand le serveur d'une ressource tierce accepte la connexion sans jamais répondre, la page s'affiche-t-elle,
   et `DOMContentLoaded` et `load` surviennent-ils, selon la façon dont la ressource est appelée : script synchrone
   (dans `<head>`, en milieu ou en fin de `<body>`), `async blocking="render"`, feuille de style, `async`,
   `async fetchpriority="high"`, `defer`, `type="module"` ?
2. Un navigateur lève-t-il de lui-même le blocage du rendu au bout d'un délai ?
3. Une requête mise en échec tout de suite (ce que fait un blocage de requête) reproduit-elle la panne ?
4. Dans Chrome, que se passe-t-il quand le domaine du tiers est résolu vers une adresse non routable
   (`--host-resolver-rules`) ?

## Montage

`banc.mjs` ouvre deux serveurs locaux : celui des pages, et un serveur « muet » (socket TCP qui accepte la connexion
et n'écrit rien). Chaque cas est une page d'un paragraphe, de la ressource appelée et d'un paragraphe final. Chrome
stable installé, Firefox et WebKit de Playwright 1.65.0, sans fenêtre ; un contexte par cas, tous les cas d'un
moteur en parallèle. La lecture se fait 100 s après la navigation (170 s pour l'adresse non routable).

## Instruments

Une sonde posée avant tout script de la page note l'heure de `DOMContentLoaded`, de `load` et de l'entrée
`first-contentful-paint`. « Document analysé jusqu'au bout » : le paragraphe final existe dans le DOM à la lecture.
Témoin : la page sans tiers rend, et déclenche `DOMContentLoaded` et `load`, dans chaque moteur. `synthese.py` sort
en erreur si le témoin échoue ou si un verdict varie d'un passage à l'autre.

## Limites

- WebKit de Playwright, pas Safari ; Firefox de Playwright, pas le Firefox installé (version antérieure à celle qui
  prend en charge `blocking="render"`).
- Les durées sont relevées avec une dizaine de pages en parallèle par moteur : elles situent un ordre de grandeur,
  seuls les verdicts « survenu ou non dans la fenêtre » sont contrôlés d'un passage à l'autre.
- Le serveur muet est local : la connexion s'établit toujours. Le cas de l'adresse non routable dépend du délai de
  connexion du système et du réseau du poste.
- Le premier rendu est celui que déclare le navigateur (`first-contentful-paint`), sans capture d'écran.
- Lancer le banc seul : une série lancée le 2026-12-13 pendant qu'un autre banc de navigateurs tournait sur le poste a
  donné, sur un passage sur deux, un premier rendu non déclaré par WebKit pour le script `async fetchpriority="high"`
  muet (verdict variable, série écartée) ; rejouée seule sur trois passages, aucun verdict ne varie.
- WebKit n'affiche pas une page d'un seul paragraphe tant qu'un script synchrone du `<body>` est en attente ; le cas à
  quarante paragraphes existe pour séparer cet effet du blocage lui-même.

## Rejouer

```bash
npm i && npx playwright install firefox webkit && bash run.sh
```
