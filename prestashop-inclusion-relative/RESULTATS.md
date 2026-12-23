# Résultats : surcharge d'un gabarit de module qui en inclut un autre

Série du 2026-12-23. Témoins : conformes.

## PrestaShop 9.2.2 ; Smarty 4.6.1 ; PHP 8.5.14 ; thème hummingbird

| Surcharge dans le thème | Relatif, `display()` | Relatif, `fetch('module:…')` | `module:`, `display()` | `module:`, `fetch('module:…')` |
|---|---|---|---|---|
| aucune surcharge | principal du module, partiel du module | erreur : « cannot be relative to template of resource type 'module' » | principal du module, partiel du module | principal du module, partiel du module |
| partiel seul | principal du module, partiel du module | erreur : « cannot be relative to template of resource type 'module' » | principal du module, partiel du thème | principal du module, partiel du thème |
| principal seul | erreur : « Unable to load template » | erreur : « cannot be relative to template of resource type 'module' » | principal du thème, partiel du module | principal du thème, partiel du module |
| principal et partiel | principal du thème, partiel du thème | erreur : « cannot be relative to template of resource type 'module' » | principal du thème, partiel du thème | principal du thème, partiel du thème |
| aucune surcharge, contrôle final | principal du module, partiel du module | erreur : « cannot be relative to template of resource type 'module' » | principal du module, partiel du module | principal du module, partiel du module |
