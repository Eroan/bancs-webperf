# Protocole : règles de route de Nuxt sous un serveur Node

Questions, pour `nuxt build` servi par le serveur Node livré (`node-server`), sans CDN :

1. Quel en-tête de cache chaque règle (`prerender`, `swr`, `isr`, `ssr: false`, `noScripts`, `headers`) envoie-t-elle ?
2. Une page en `swr` ou `isr` est-elle gardée par le serveur, et que reçoit la première lecture après expiration ?
3. Que contient le HTML, et combien de JavaScript référence-t-il, selon la règle ?
4. Les exemples publiés dans la fiche du wiki (`routeRules`, `NuxtImg`, Nuxt Fonts, `nuxt analyze`) fonctionnent-ils tels quels ?

## Montage

- `app-nuxt/` : une page par règle, qui affiche l'heure de son rendu ; versions dans `package-lock.json`.
- `banc.sh` : construction, serveur sur `127.0.0.1`, lectures par curl.
- `app-exemples/` et `exemples.sh` : les exemples de la fiche, avec `@nuxt/image` et `@nuxt/fonts` ; image d'essai unie, créée par `sharp`.

## Instruments

- **Fraîcheur** : heure rendue, relue 1 s, puis 6 s après la première lecture (durée fixée à 5 s), puis une dernière fois.
  Témoin : la page sans règle doit changer d'heure à chaque lecture.
- **Octets** : fichiers `/_nuxt/*.js` référencés par le HTML, bruts et en `gzip -6`.

## Limites

- Serveur Node seul : sur Vercel et Netlify, `isr` passe par le cache du CDN et se comporte autrement.
- Aucune durée n'est mesurée.
- Hook `build:manifest` : la construction passe, mais l'application d'essai n'a aucun indice `prefetch` à retirer : effet non observé.

## Rejouer

```bash
(cd app-nuxt && npm ci)
bash tout.sh
python3 synthese.py
```
