# Résultats : Subresource Integrity et en-tête Integrity-Policy

Série `serie-p3.json` du 2026-12-13, 3 passage(s), Playwright 1.65.0 : chrome 159.0.8154.58, firefox 159.0, webkit 27.2 (Chrome stable installé, Firefox et WebKit de Playwright). Deux origines locales : `<site>` (la page) et `<cdn>` (le fichier). Messages relevés aux niveaux erreur et avertissement de la console.

Témoins : conformes. Chaque relevé est identique d'un passage à l'autre.

## Attribut `integrity`

| Cas | chrome | firefox | webkit |
|---|---|---|---|
| empreinte juste, autre origine, crossorigin (témoin) | exécuté | exécuté | exécuté |
| empreinte fausse, même origine | bloqué | bloqué | bloqué |
| empreinte fausse, autre origine, crossorigin | bloqué | bloqué | bloqué |
| autre origine, empreinte juste, sans crossorigin | bloqué | bloqué | bloqué |
| crossorigin, réponse sans Access-Control-Allow-Origin | bloqué | bloqué | bloqué |
| feuille de style à empreinte fausse | non appliquée | non appliquée | non appliquée |
| feuille de style à empreinte juste (témoin) | appliquée | appliquée | appliquée |
| réponse gzip, empreinte du fichier non compressé | exécuté | exécuté | exécuté |
| commentaire ajouté en fin de fichier | bloqué | bloqué | bloqué |
| SHA-256 juste et SHA-384 fausse | bloqué | bloqué | bloqué |
| deux SHA-384, dont une juste | exécuté | exécuté | exécuté |

### Messages de console, par moteur

#### chrome 159.0.8154.58

| Cas | Messages |
|---|---|
| empreinte juste, autre origine, crossorigin (témoin) | aucun |
| empreinte fausse, même origine | `error : Failed to find a valid digest in the 'integrity' attribute for resource '<site>/lib.js?c=x' with computed SHA-384 integrity '<empreinte>'. The resource has been blocked.` |
| empreinte fausse, autre origine, crossorigin | `error : Failed to find a valid digest in the 'integrity' attribute for resource '<cdn>/lib.js?c=x' with computed SHA-384 integrity '<empreinte>'. The resource has been blocked.` |
| autre origine, empreinte juste, sans crossorigin | `error : Subresource Integrity: The resource '<cdn>/lib.js?c=x' has an integrity attribute, but the resource requires the request to be CORS enabled to check the integrity, and it is not. The resource has been blocked because the integrity cannot be enforced.` |
| crossorigin, réponse sans Access-Control-Allow-Origin | `error : Access to script at '<cdn>/lib.js?c=x&cors=0' from origin '<site>' has been blocked by CORS policy: No 'Access-Control-Allow-Origin' header is present on the requested resource.` ; `error : Failed to load resource: net::ERR_FAILED` |
| feuille de style à empreinte fausse | `error : Failed to find a valid digest in the 'integrity' attribute for resource '<cdn>/style.css' with computed SHA-384 integrity '<empreinte>'. The resource has been blocked.` |
| feuille de style à empreinte juste (témoin) | aucun |
| réponse gzip, empreinte du fichier non compressé | aucun |
| commentaire ajouté en fin de fichier | `error : Failed to find a valid digest in the 'integrity' attribute for resource '<cdn>/lib.js?c=x&ajout=1' with computed SHA-384 integrity '<empreinte>'. The resource has been blocked.` |
| SHA-256 juste et SHA-384 fausse | `error : Failed to find a valid digest in the 'integrity' attribute for resource '<cdn>/lib.js?c=x' with computed SHA-384 integrity '<empreinte>'. The resource has been blocked.` |
| deux SHA-384, dont une juste | aucun |

#### firefox 159.0

| Cas | Messages |
|---|---|
| empreinte juste, autre origine, crossorigin (témoin) | aucun |
| empreinte fausse, même origine | `error : [JavaScript Error: "None of the “sha384” hashes in the integrity attribute match the content of the subresource at “<site>/lib.js?c=x”. The computed hash is “<empreinte>”." ]` |
| empreinte fausse, autre origine, crossorigin | `error : [JavaScript Error: "None of the “sha384” hashes in the integrity attribute match the content of the subresource at “<cdn>/lib.js?c=x”. The computed hash is “<empreinte>”." ]` |
| autre origine, empreinte juste, sans crossorigin | `error : [JavaScript Error: "“<cdn>/lib.js?c=x” is not eligible for integrity checks since it’s neither CORS-enabled nor same-origin." ]` |
| crossorigin, réponse sans Access-Control-Allow-Origin | `error : [JavaScript Error: "Cross-Origin Request Blocked: The Same Origin Policy disallows reading the remote resource at <cdn>/lib.js?c=x&cors=0. (Reason: CORS header ‘Access-Control-Allow-Origin’ missing). Status code: 200."]` ; `error : [JavaScript Error: "None of the “sha384” hashes in the integrity attribute match the content of the subresource at “<cdn>/lib.js?c=x&cors=0”. The computed hash is “<empreinte>”." ]` |
| feuille de style à empreinte fausse | `error : [JavaScript Error: "None of the “sha384” hashes in the integrity attribute match the content of the subresource at “<cdn>/style.css”. The computed hash is “<empreinte>”." ]` |
| feuille de style à empreinte juste (témoin) | aucun |
| réponse gzip, empreinte du fichier non compressé | aucun |
| commentaire ajouté en fin de fichier | `error : [JavaScript Error: "None of the “sha384” hashes in the integrity attribute match the content of the subresource at “<cdn>/lib.js?c=x&ajout=1”. The computed hash is “<empreinte>”." ]` |
| SHA-256 juste et SHA-384 fausse | `error : [JavaScript Error: "None of the “sha384” hashes in the integrity attribute match the content of the subresource at “<cdn>/lib.js?c=x”. The computed hash is “<empreinte>”." ]` |
| deux SHA-384, dont une juste | aucun |

#### webkit 27.2

| Cas | Messages |
|---|---|
| empreinte juste, autre origine, crossorigin (témoin) | aucun |
| empreinte fausse, même origine | `error : Cannot load script <site>/lib.js?c=x. Failed integrity metadata check. Content length: <n>, Expected content length: -1, Expected metadata: sha384-<empreinte>` |
| empreinte fausse, autre origine, crossorigin | `error : Cannot load script <cdn>/lib.js?c=x. Failed integrity metadata check. Content length: <n>, Expected content length: -1, Expected metadata: sha384-<empreinte>` |
| autre origine, empreinte juste, sans crossorigin | `error : Cannot load script <cdn>/lib.js?c=x. Failed integrity metadata check. Content length: <n>, Expected content length: -1, Expected metadata: sha384-<empreinte>` |
| crossorigin, réponse sans Access-Control-Allow-Origin | `error : Failed to load resource: Origin <site> is not allowed by Access-Control-Allow-Origin. Status code: 200` ; `error : Origin <site> is not allowed by Access-Control-Allow-Origin. Status code: 200` |
| feuille de style à empreinte fausse | `error : Cannot load stylesheet <cdn>/style.css. Failed integrity metadata check. Content length: <n>, Expected content length: -1, Expected metadata: sha384-<empreinte>` |
| feuille de style à empreinte juste (témoin) | aucun |
| réponse gzip, empreinte du fichier non compressé | aucun |
| commentaire ajouté en fin de fichier | `error : Cannot load script <cdn>/lib.js?c=x&ajout=1. Failed integrity metadata check. Content length: <n>, Expected content length: -1, Expected metadata: sha384-<empreinte>` |
| SHA-256 juste et SHA-384 fausse | `error : Cannot load script <cdn>/lib.js?c=x. Failed integrity metadata check. Content length: <n>, Expected content length: -1, Expected metadata: sha256-<empreinte> sha384-<empreinte>` |
| deux SHA-384, dont une juste | aucun |

## En-tête `Integrity-Policy: blocked-destinations=(script)`

### Integrity-Policy

| Script | chrome | firefox | webkit |
|---|---|---|---|
| même origine, sans `integrity` | bloqué | bloqué | bloqué |
| même origine, `integrity` sans `crossorigin` | bloqué | bloqué | bloqué |
| même origine, `integrity` et `crossorigin` | exécuté | exécuté | exécuté |
| autre origine, `integrity` et `crossorigin` | exécuté | exécuté | exécuté |
| script en ligne | exécuté | exécuté | exécuté |
| Rapports reçus par un `ReportingObserver` de la page | integrity-violation, reportOnly false | aucun | aucun |
| Messages de console | 0 | 4 | 0 |

- firefox : `error : [JavaScript Error: "The page’s settings blocked a script at <site>/lib.js?c=integrity-sans-crossorigin from being loaded because it is missing integrity metadata."]`
- firefox : `error : [JavaScript Error: "The page’s settings blocked a script at <site>/lib.js?c=sans-integrity from being loaded because it is missing integrity metadata."]`
- firefox : `warning : [JavaScript Warning: "Loading failed for the <script> with source “<site>/lib.js?c=integrity-sans-crossorigin”." ]`
- firefox : `warning : [JavaScript Warning: "Loading failed for the <script> with source “<site>/lib.js?c=sans-integrity”." ]`

### Integrity-Policy-Report-Only

| Script | chrome | firefox | webkit |
|---|---|---|---|
| même origine, sans `integrity` | exécuté | exécuté | exécuté |
| même origine, `integrity` sans `crossorigin` | exécuté | exécuté | exécuté |
| même origine, `integrity` et `crossorigin` | exécuté | exécuté | exécuté |
| autre origine, `integrity` et `crossorigin` | exécuté | exécuté | exécuté |
| script en ligne | exécuté | exécuté | exécuté |
| Rapports reçus par un `ReportingObserver` de la page | integrity-violation, reportOnly true | aucun | aucun |
| Messages de console | 0 | 2 | 0 |

- firefox : `warning : [JavaScript Warning: "(Report-Only policy) The page’s settings would block a script at <site>/lib.js?c=integrity-sans-crossorigin from being loaded because it is missing integrity metadata."]`
- firefox : `warning : [JavaScript Warning: "(Report-Only policy) The page’s settings would block a script at <site>/lib.js?c=sans-integrity from being loaded because it is missing integrity metadata."]`

### sans politique (témoin des cinq scripts)

| Script | chrome | firefox | webkit |
|---|---|---|---|
| même origine, sans `integrity` | exécuté | exécuté | exécuté |
| même origine, `integrity` sans `crossorigin` | exécuté | exécuté | exécuté |
| même origine, `integrity` et `crossorigin` | exécuté | exécuté | exécuté |
| autre origine, `integrity` et `crossorigin` | exécuté | exécuté | exécuté |
| script en ligne | exécuté | exécuté | exécuté |
| Rapports reçus par un `ReportingObserver` de la page | aucun | aucun | aucun |
| Messages de console | 0 | 0 | 0 |

