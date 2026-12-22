# Résultats

WordPress 7.2, PHP 8.4.29, Chrome 159.0.8154.113. Décompte sur 45 s.

| Cas | Écran | Intervalle lu (s) | Requêtes | Focus | Erreurs JavaScript |
|---|---|---|---|---|---|
| sans réglage | tableau de bord | 60 | 0 | oui | aucune |
| sans réglage | liste des articles | 10 | 4 | oui | aucune |
| sans réglage | éditeur de blocs | 10 | 4 | oui | aucune |
| sans réglage | site, connecté | pas de Heartbeat | 0 |  | aucune |
| sans réglage | site, anonyme | pas de Heartbeat | 0 |  | aucune |
| filtre, `interval` à 60 | tableau de bord | 60 | 0 | oui | aucune |
| filtre, `interval` à 60 | liste des articles | 10 | 4 | oui | aucune |
| filtre, `interval` à 60 | éditeur de blocs | 10 | 4 | oui | aucune |
| filtre, `interval` à 60 | site, connecté | pas de Heartbeat | 0 |  | aucune |
| filtre, `interval` à 60 | site, anonyme | pas de Heartbeat | 0 |  | aucune |
| filtre, `minimalInterval` à 60 | tableau de bord | 60 | 0 | oui | aucune |
| filtre, `minimalInterval` à 60 | liste des articles | 60 | 0 | oui | aucune |
| filtre, `minimalInterval` à 60 | éditeur de blocs | 60 | 0 | oui | aucune |
| filtre, `minimalInterval` à 60 | site, connecté | pas de Heartbeat | 0 |  | aucune |
| filtre, `minimalInterval` à 60 | site, anonyme | pas de Heartbeat | 0 |  | aucune |
| script retiré | tableau de bord | pas de Heartbeat | 0 |  | aucune |
| script retiré | liste des articles | pas de Heartbeat | 0 |  | aucune |
| script retiré | éditeur de blocs | pas de Heartbeat | 0 |  | aucune |
| script retiré | site, connecté | pas de Heartbeat | 0 |  | aucune |
| script retiré | site, anonyme | pas de Heartbeat | 0 |  | aucune |
