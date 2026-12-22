# Résultats : 22 décembre 2026, Debian 13, PHP 8.4.29

Sortie complète : `brut/sortie-2026-12-22.txt`.

| `process_control_timeout` | Requête de 6 s, reload à 1,5 s | Scripts en cache avant, après | Première réponse après le reload |
|---|---|---|---|
| 0 (défaut du paquet) | coupée à 1,5 s, réponse vide | 2, puis 1 | 0 s |
| 10s | terminée en 6,0 s | 2, puis 1 | 5 s |

- Témoin sans reload : la requête de 6 s finit dans les deux cas.
- L'heure de démarrage d'OPcache et le PID changent dans les deux cas : le reload repart avec un cache vide.
- Avec 10s, le maître attend la fin de la requête en cours avant de servir les suivantes.
- L'unité du paquet recharge par `/bin/kill -USR2 $MAINPID`.
