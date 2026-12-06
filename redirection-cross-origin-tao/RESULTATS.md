# Résultats : redirection d'une autre origine et `redirectCount` sous `Timing-Allow-Origin`

Série `serie-2026-12-06T15-23.jsonl`, 2026-12-06, Google Chrome for Testing 159.0.8154.59 (sans affichage), 10 passages, 9 cas par passage, profil neuf par cas ; garde de repos avant la série : inactivité médiane 89.2 %. Protocole : `PROTOCOLE.md`.

## Témoins

- OK : chaque cas a rendu sa page d'arrivée à chaque passage
- OK : meme-origine : 1 redirection d'au moins 200 ms à chaque passage
- OK : page-tao-etoile arrive avec un référent non vide
- OK : page-no-referrer-tao-etoile arrive avec un référent vide

## Par cas

| Cas | Parcours | `Timing-Allow-Origin` | Attendu | `redirectCount` observé | Durée de redirection (ms), médiane [min, max] | Référent à l'arrivée | Conforme |
|---|---|---|---|---|---|---|---|
| `meme-origine` | URL ouverte A/hop → A/page | absent | 1, ≥ 200 ms | 1 (10/10) | 208 [204, 209] | vide | 10/10 |
| `ouverte-sans-tao` | URL ouverte B/hop → A/page | absent | 0 | 0 (10/10) | 0 | vide | 10/10 |
| `ouverte-tao-etoile` | URL ouverte B/hop → A/page | `*` | 0 | 0 (10/10) | 0 | vide | 10/10 |
| `ouverte-tao-origine` | URL ouverte B/hop → A/page | origine A | 0 | 0 (10/10) | 0 | vide | 10/10 |
| `page-sans-tao` | A/depart → B/hop → A/page | absent | 0 | 0 (10/10) | 0 | non vide | 10/10 |
| `page-tao-etoile` | A/depart → B/hop → A/page | `*` | 1, ≥ 200 ms | 1 (10/10) | 206 [203, 207] | non vide | 10/10 |
| `page-tao-origine` | A/depart → B/hop → A/page | origine A | 1, ≥ 200 ms | 1 (10/10) | 206 [202, 207] | non vide | 10/10 |
| `page-tao-tierce` | A/depart → B/hop → A/page | `http://exemple.test` | 0 | 0 (10/10) | 0 | non vide | 10/10 |
| `page-no-referrer-tao-etoile` | A/depart (`no-referrer`) → B/hop → A/page | `*` | 0 | 0 (10/10) | 0 | vide | 10/10 |
