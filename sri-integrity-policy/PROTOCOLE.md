# Protocole : Subresource Integrity et en-tête Integrity-Policy

Questions :

1. Que fait le navigateur d'un script ou d'une feuille de style dont l'attribut `integrity` ne correspond pas au
   contenu, d'une ressource d'une autre origine sans `crossorigin`, d'une réponse sans en-tête CORS, d'une réponse
   compressée, d'un fichier auquel le serveur a ajouté un commentaire, de plusieurs empreintes d'algorithmes
   différents ou du même algorithme ? Quel message écrit-il en console ?
2. Sous `Integrity-Policy: blocked-destinations=(script)`, quels scripts s'exécutent, et le blocage laisse-t-il un
   message en console ou un rapport lisible par un `ReportingObserver` ? Même question en report-only.

## Montage

`banc.mjs` ouvre deux serveurs locaux sur deux ports : `<site>` sert la page, `<cdn>` le fichier (autre origine).
Le script servi pousse dans `window.__ok` le marqueur de son URL : un marqueur présent prouve l'exécution. Son
contenu ne dépend pas de l'URL, son empreinte est donc fixe ; les empreintes sont calculées par `node:crypto`.
Chrome stable installé, Firefox et WebKit de Playwright 1.65.0, sans fenêtre, contexte neuf par cas, lecture 0,7 s
après `load`.

## Instruments

Marqueurs exécutés, couleur calculée du paragraphe (feuille appliquée), messages de console de niveau erreur ou
avertissement (origines et empreintes remplacées par des jetons), rapports reçus par un `ReportingObserver` posé en
tête de page. Témoins : empreinte juste exécutée, feuille à empreinte juste appliquée, cinq scripts exécutés sans
politique, dans chaque moteur. `synthese.py` sort en erreur si un témoin échoue ou si un relevé varie.

## Limites

- WebKit de Playwright, pas Safari ; Firefox de Playwright, pas le Firefox installé.
- Les messages sont ceux que le pilote reçoit de la console : un message que le navigateur n'écrirait que dans un
  autre panneau de ses outils n'est pas vu.
- L'envoi des rapports à un point de collecte (`endpoints`, `Reporting-Endpoints`) n'est pas exercé.
- Une seule destination (`script`) pour la politique.

## Rejouer

```bash
npm i && npx playwright install firefox webkit && bash run.sh
```
