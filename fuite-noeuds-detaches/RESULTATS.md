# Résultats : fenêtre ouverte puis retirée 50 fois

Série du 2026-12-22, Chrome 159.0.8154.113, 5 passages ; écart entre la première ouverture et les 50 suivantes, ramasse-miettes forcé. Fenêtre de 201 nœuds (un `div`, 100 `p` et leur texte). Médiane [min, max].

| Cas | Nœuds gardés | Écouteurs gardés | Tas JavaScript (Kio) | Éléments dans le document |
|---|---|---|---|---|
| `ecouteur-oublie` | 10050 [10050, 10050] | 50 [50, 50] | 1 [1, 1] | 5 [5, 5] |
| `minuteur-oublie` | 10050 [10050, 10050] | 0 [0, 0] | 1 [1, 1] | 5 [5, 5] |
| `ecouteur-sur-le-noeud` | 0 [0, 0] | 0 [0, 0] | -2 [-2, -2] | 5 [5, 5] |
| `abort-controller` | 0 [0, 0] | 0 [0, 0] | -2 [-2, -2] | 5 [5, 5] |
| `correctif-publie` | 0 [0, 0] | 0 [0, 0] | -2 [-2, -2] | 5 [5, 5] |
