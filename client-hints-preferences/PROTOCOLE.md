# Protocole : quels client hints de préférence Chrome envoie-t-il, et sous quelle forme ?

Écrit le 2026-12-06, avant la série. Un essai de tri du même jour (même binaire, un passage) a guidé les attendus ;
ses chiffres ne sont pas publiés.

## Question

Un serveur demande six client hints de préférence utilisateur par `Accept-CH` et `Critical-CH` :
`Sec-CH-Prefers-Color-Scheme`, `Sec-CH-Prefers-Reduced-Motion`, `Sec-CH-Prefers-Reduced-Transparency`,
`Sec-CH-Prefers-Contrast`, `Sec-CH-Forced-Colors`, `Sec-CH-Prefers-Reduced-Data` (les trois derniers figurent ou ont
figuré dans le brouillon « User Preference Media Features Client Hints Headers »). Lesquels Chrome envoie-t-il,
avec quelle valeur littérale (guillemets ou non), et relance-t-il la requête du document quand ils manquaient ?

## Montage

- `serveur.py` : serveur HTTP local, port choisi par le système et lu dans sa sortie, marqueur `/__banc` ; chaque
  réponse HTML porte `Accept-CH` et `Critical-CH` avec les six noms ; chaque requête reçue est journalisée en JSON
  (chemin, valeur brute de chaque en-tête `Sec-CH-Prefers-*` et `Sec-CH-Forced-*`, présence de `User-Agent`).
- `run.sh` : garde de repos (inactivité médiane du processeur ≥ 85 %), puis 5 passages ; chaque passage lance
  `chrome-headless-shell` 159.0.8154.59 (Chrome for Testing, `vendor/recuperer-chrome.sh`, empreinte contrôlée) avec
  un profil neuf, `--dump-dom` sur `http://localhost:<port>/passage-<n>`. Navigateur et version lus par
  `--version` et écrits dans `brut/`.
- `synthese.py` lit `brut/serie-<horodatage>.jsonl` et imprime `RESULTATS.md`.

## Attendus (écrits avant la série)

- Par passage, deux requêtes du document : la première sans aucun hint (profil neuf), la seconde relancée par
  `Critical-CH` avec les hints.
- Hints reçus : `Sec-CH-Prefers-Color-Scheme`, `Sec-CH-Prefers-Reduced-Motion`, `Sec-CH-Prefers-Reduced-Transparency` ;
  absents : `Sec-CH-Prefers-Contrast`, `Sec-CH-Forced-Colors`, `Sec-CH-Prefers-Reduced-Data`.
- Valeurs, préférences par défaut du mode sans affichage : `light`, `no-preference`, `no-preference`, sans guillemets.

## Témoins

- Le serveur répond et journalise : marqueur `/__banc` relu avant la série ; `User-Agent` présent sur chaque requête
  journalisée (un journal vide ou sans `User-Agent` invalide la série).
- Relance : la première requête de chaque passage arrive sans hint ; sans cela (profil réutilisé), la relance ne se
  conclut pas.

## Limites

- Préférences par défaut seulement : le mode sans affichage ne se met pas en thème sombre par `--force-dark-mode`
  (essai de tri : `light` reçu) ; la valeur `dark` n'est pas mesurée ici.
- Un seul moteur : Firefox et Safari n'implémentent pas ces hints.
