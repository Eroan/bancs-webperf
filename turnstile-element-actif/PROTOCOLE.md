# Protocole : élément actif quand le focus entre dans un widget Turnstile

## Question

Une page de mesure repère l'entrée dans un composant tiers par l'événement `blur` de la fenêtre et `document.activeElement.tagName`.
Pour un cadre ordinaire, la valeur attendue est `IFRAME`. Turnstile place son cadre dans une racine fantôme fermée : que lit-on ?

## Montage

- Page locale : un champ, le widget, un bouton. Script réel `challenges.cloudflare.com/turnstile/v0/api.js` et deux clés de test publiées par
  Cloudflare : « passe toujours, visible » et « défi interactif forcé ».
- Focus posé dans le champ, puis quatre appuis sur Tab. Aucun clic, aucun défi résolu, aucune protection contournée.
- Témoin : la même page avec un cadre ordinaire (`srcdoc`) à la place du widget.
- Chrome stable, Firefox et WebKit de Playwright, sans tête ; trois passages.

## Relevés

`document.activeElement` à chaque appui, et dans l'écouteur `blur` : tout de suite, puis après `setTimeout(…, 0)`. Nombre de cadres vus par
`document.querySelectorAll('iframe')` et nombre de cadres réellement présents (vus par le pilote).
