# Protocole : dictionnaire de compression pour le HTML d'un site WordPress

Écrit le 2026-12-16, avant toute mesure. Point de départ : talk de Pat Meenan (Google), « Latest on Web Compression »,
performance.now() 2026 (vidéo publiée le 2026-12-14), qui donne le HTML dynamique compressé avec un dictionnaire servi à
part comme le cas le plus rentable de Compression Dictionary Transport (RFC 9842) : 20 à 50 % de HTML en moins, coût
CPU de compression jusqu'à +40 % au même niveau avec un dictionnaire de 250 à 500 Ko, rotation du dictionnaire mensuelle
plutôt que quotidienne. Ces chiffres viennent de sites à fort trafic ; ce banc les rejoue sur des pages de sites
WordPress publics.

## Questions

1. Sur les articles d'un site WordPress, combien d'octets le dictionnaire fait-il gagner au HTML, par rapport à Brotli
   qualité 5 (compression à la volée courante) et Zstandard niveau 3, selon la façon de construire le dictionnaire ?
2. Le gain tient-il avec un dictionnaire construit sur une page servie quelques semaines ou quelques mois plus tôt
   (gabarit qui a pu changer entre-temps) ?
3. Descendre de Brotli 5 à Brotli 3 avec dictionnaire garde-t-il le gain ?
4. Combien le dictionnaire coûte-t-il en temps de compression au même niveau ?
5. Dans Chrome 159, la chaîne complète fonctionne-t-elle : dictionnaire annoncé par `<link rel="compression-dictionary">`
   ou par un en-tête `Link`, téléchargé après `load`, page suivante reçue en `dcb` ou `dcz` et affichée ; que rapporte
   Navigation Timing (`contentEncoding`, tailles) ; que se passe-t-il avec un flux sans l'en-tête de trame, avec un
   corps vide annoncé en `dcb`, avec un dictionnaire de plus d'un million d'octets ?

## Corpus

Deux sites WordPress publics, choisis pour leurs gabarits différents : `wordpress.org/news` (blog officiel) et
`wpmarmite.com` (blog francophone). Pour chacun, les 30 articles les plus récents de son sitemap (ordre des URL datées
pour wordpress.org, `lastmod` pour wpmarmite), récupérés une fois par `recuperer.mjs` le jour du banc, réponse
décompressée et gardée telle quelle. Les 5 plus anciens des 30 forment l'**échantillon d'entraînement**, les 25 autres
l'**échantillon de test** ; aucune page de test ne sert à construire un dictionnaire (hors témoin positif). Page d'accueil
du jour et deux captures de la page d'accueil dans la Wayback Machine (mode `id_`, HTML d'origine), demandées à environ 1
et 6 mois, la date réelle de capture étant consignée. Les pages ne sont pas commitées (contenu de tiers) :
`brut/corpus.tsv` garde URL, code HTTP, type, taille et empreinte SHA-256.

## Dictionnaires (par site)

- `article` : le plus récent des 5 articles d'entraînement, entier ;
- `commun` : les lignes présentes dans au moins 3 des 5 articles d'entraînement, chacune une seule fois, dans l'ordre
  de première apparition (approximation de la « coquille » commune du site) ;
- `accueil` : la page d'accueil du jour ;
- `accueil-1m`, `accueil-6m` : la page d'accueil capturée il y a environ 1 et 6 mois ;
- témoin négatif `aleatoire` : octets aléatoires (graine fixe) de la taille d'`article` ;
- témoin positif `soi-meme` : chaque page de test sert de dictionnaire à elle-même.

## Chaîne mesurée

zlib de Node 26 (Brotli mode texte, Zstandard), même bibliothèque avec et sans dictionnaire. Variantes : Brotli 5 sans
dictionnaire (référence), Brotli 11 sans, Zstandard 3 sans ; avec chaque dictionnaire : Brotli 5, Brotli 3 et
Zstandard 3. La taille d'un flux `dcb` compte les 36 octets d'en-tête, celle d'un flux `dcz` les 40 octets (RFC 9842).
Chaque flux se décompresse et redonne la page à l'octet près.

Durées : pour `article` et `commun`, chaque page de test compressée 15 fois par variante dans le même processus, médiane
par page, puis médiane des rapports « avec / sans » au même niveau. Garde de repos avant la série (inactivité médiane
≥ 85 %, `garde_repos` du dépôt). Aucune durée absolue n'est publiée, seulement des rapports.

## Navigateur (question 5)

Chrome installé (version imprimée par le navigateur), sans fenêtre (`--headless=new`), profil jetable par cas, piloté en
CDP brut (WebSocket de Node), `--use-mock-keychain --password-store=basic`. Serveur HTTPS local sur `localhost`, port
choisi par le système, certificat de banc admis par `--ignore-certificate-errors-spki-list` (le mécanisme est coupé sous
`--ignore-certificate-errors`). Page A = un article de test, servie en Brotli 5, qui annonce `/dict.dat` ; `/dict.dat` =
dictionnaire `commun` du site, servi avec `Use-As-Dictionary: match="/p/*", match-dest=("document"), id="banc"` et
`Cache-Control: max-age=2592000`. Le banc attend la requête du dictionnaire (au plus 20 s), puis navigue vers la page B.

| Cas | Réponse du serveur pour B | Attendu (écrit avant la série) |
|---|---|---|
| `dcb` | `dcb` si l'empreinte annoncée est celle du dictionnaire | requête de B avec `Available-Dictionary` et `Dictionary-ID: "banc"`, `dcb, dcz` dans `Accept-Encoding` ; `contentEncoding` = `dcb` ; titre de B affiché ; `encodedBodySize` = octets envoyés |
| `dcz` | `dcz` | idem avec `dcz` |
| `temoin-br` | toujours `br`, même avec l'empreinte | `contentEncoding` = `br` ; titre affiché |
| `en-tete-link` | dictionnaire annoncé par l'en-tête `Link` de A, élément retiré | comme `dcb` |
| `grand-dict` | dictionnaire `commun` complété à 1 100 000 octets | comme `dcb` |
| `sans-trame` | `Content-Encoding: dcb`, flux Brotli brut sans les 36 octets | navigation en échec, `net::ERR_CONTENT_DECODING_FAILED` |
| `corps-vide` | `Content-Encoding: dcb`, corps de 0 octet, 200 | échec de décodage (d'après le talk) ; résultat consigné tel quel |

Le banc consigne aussi l'instant de la requête du dictionnaire rapporté à l'événement `load` de A (attendu : après).

## Contrôles

- **Aller-retour** : chaque flux se décompresse à l'identique (sinon la série est refusée).
- **Témoin négatif** : `aleatoire` donne une taille à ±1 % de Brotli 5 sans dictionnaire.
- **Témoin positif** : `soi-meme` donne moins de 2 % de la taille Brotli 5 sans dictionnaire.
- **Complétude** : 2 sites × 25 pages × chaque variante ; le banc imprime le compte attendu et le compte obtenu.
- **Durées** : témoin « sans / sans » (deux mesures de la même variante sans dictionnaire) à 1,00 ± 0,05, sinon les
  rapports ne se publient pas.
- **Navigateur** : le cas `temoin-br` doit sortir en `br` et le cas `dcb` en `dcb` ; sinon aucun verdict du tableau ne
  se publie.

## Changements et écarts constatés pendant la série (2026-12-16)

- **Passage pilote du navigateur** (`brut/pilote-navigateur-…json`, gardé sous ce nom) : l'instant de la requête du
  dictionnaire était rapporté au `load` par l'horloge du serveur, imprécise ; la série retenue le lit dans la page
  (`startTime` de l'entrée Resource Timing de `/dict.dat` contre `loadEventEnd` de A), sur trois passages par cas. Le
  titre attendu de B décodait mal les entités : corrigé avant la série.
- **Écart à l'attendu, cas `sans-trame` et `corps-vide`** : l'échec du document est
  `net::ERR_UNEXPECTED_CONTENT_DICTIONARY_HEADER`, code -388 de `net/base/net_error_list.h` (Chrome 159.0.8154.58), et
  non `ERR_CONTENT_DECODING_FAILED` (code -330) comme l'écrivait l'attendu, repris de la diapositive du talk qui donne
  ce nom avec le numéro -388.
- **Requête du dictionnaire** : annoncé par l'élément `<link>`, il est demandé avant la fin de `load` de A ; annoncé par
  l'en-tête `Link` du document, juste après. Le code de Chrome 159 le dit : l'élément planifie le téléchargement dans une
  tâche de repos (`FetchCompressionDictionaryIfNeeded`, `preload_helper.cc`), l'en-tête du document n'est traité qu'une
  fois le chargement terminé (`kDocumentAfterLoadCompleted`). Les ressources de la page A qui pointent vers le site
  d'origine par une adresse relative reçoivent un 204 du serveur de banc : son `load` arrive vers 700 ms.
- **Brotli 3 sans effet** : à la série des tailles, `dcb` Brotli 3 donnait la même taille quel que soit le dictionnaire,
  plus grande que Brotli 5 sans dictionnaire. Ajout d'un balayage des qualités 0 à 11 (`node compresser.mjs qualites`,
  dictionnaire `commun`) : aucune qualité de 0 à 4 ne tire profit du dictionnaire. Le code de Brotli 1.2.1 l'explique :
  le dictionnaire joint n'est cherché que par les fonctions de hachage compilées avec `ENABLE_COMPOUND_DICTIONARY 1`
  (H5, H6, H40 à H42, H55, H65, `backward_references.c`), et `ChooseHasher` (`quality.h`) prend H2 à H4 ou H54 sous la
  qualité 5. La colonne `dcb Brotli 3` reste dans les résultats comme constat.

## Lecture des écarts

Gain du dictionnaire au transfert, `dcb` Brotli 5 contre Brotli 5 sans dictionnaire (médianes par page) : sur wporg,
22,3 % de la taille avec le dictionnaire `commun`, 10,3 % avec un article entier, 22,6 % avec la page d'accueil du jour ;
sur wpmarmite, 65,1 %, 43,2 % et 56,0 %. Le gain dépend du site : la part du gabarit dans la page fait l'écart. Un
article entier fait un meilleur dictionnaire que les seules lignes communes, sur les deux sites. Brotli 11 sans
dictionnaire ne donne que 87,0 % et 88,8 %.

Dictionnaire vieilli : la page d'accueil capturée il y a un mois donne 23,0 % et 56,7 %, à peine moins bien que celle
du jour ; celle d'il y a six mois donne 49,1 % sur wporg (gabarit changé entre-temps) et 59,3 % sur wpmarmite.

Brotli 3 : aucun gain (balayage des qualités, qualités 0 à 4). Zstandard 3 garde l'essentiel du gain (`commun` : 27,5 %
et 75,2 % de Brotli 5 sans dictionnaire).

Temps de compression au même niveau, rapport avec / sans : de 0,75 à 1,20 en Brotli 5 selon le site et le
dictionnaire (plus rapide sur wporg, où le dictionnaire couvre presque toute la page) ; 0,94 et 1,34 en Zstandard 3.

Chrome 159.0.8154.60 : la page B passe de 52 503 octets en `br` à 24 558 en `dcb` et 28 176 en `dcz`, rapportés tels
quels par `encodedBodySize` ; un dictionnaire de 1 100 000 octets fonctionne (24 665) ; sans en-tête de trame ou corps
vide, le document échoue (`net::ERR_UNEXPECTED_CONTENT_DICTIONARY_HEADER`), sans repli.
