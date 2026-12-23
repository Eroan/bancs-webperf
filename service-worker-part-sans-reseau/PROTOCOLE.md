# Protocole : mesurer la part de ressources qu'un Service Worker sert sans réseau

## Question

Le script « Service Worker Analysis » des webperf-snippets juge une ressource « servie par le cache » sur `transferSize` nul. Le wiki
l'a remplacé par la présence dans le Cache Storage (`caches.match()`). Lequel de ces indicateurs dit vrai, stratégie par stratégie ?

## Montage

- Une page qui charge dix ressources (scripts), un Service Worker, un serveur local qui journalise chaque requête reçue. Les
  ressources sont servies en `Cache-Control: no-store` : le cache HTTP ne peut pas répondre à la place du réseau.
- Six stratégies : cache d'abord ; réseau d'abord avec copie en cache ; cache puis revalidation (stale-while-revalidate) ; réseau
  seul ; relais simple `respondWith(fetch(event.request))` ; mixte (cinq ressources en cache, cinq au réseau).
- Première visite pour installer et remplir le cache, deuxième visite pour finir de remplir le cache, troisième mesurée. Les visites sont des navigations : elles
  passent par `goto`.
- **Firefox écarté** : piloté par Playwright, il enregistre le worker mais aucune navigation suivante n'est contrôlée
  (`navigator.serviceWorker.controller` nul), y compris avec un profil persistant. Deux moteurs par Playwright : Chrome
  stable et WebKit. Cinq passages.

## Référence et indicateurs

- **Référence** : la ressource est « servie sans réseau » si le Service Worker a répondu depuis son cache avant toute réponse du
  réseau. Le worker le note lui-même au moment où il répond, et le journal du serveur confirme les stratégies sans requête.
- **`transferSize`** : `transferSize === 0` et `encodedBodySize > 0`.
- **`caches.match`** : l'adresse est présente dans le Cache Storage.
- **`workerFinalSourceType`** : si le moteur l'expose (Static Routing), sinon « absent ».
- **Durée** : `responseStart − workerStart`, relevée à titre indicatif, le serveur répondant en 200 ms.

## Attendus, écrits avant la série

| Stratégie | Référence | `caches.match` | Conclusion attendue |
|---|---|---|---|
| cache d'abord | 10 sur 10 | 10 | juste |
| réseau d'abord avec copie | 0 | 10 | faux : la copie existe, la réponse vient du réseau |
| revalidation | 10 | 10 | juste, dix requêtes parties quand même |
| réseau seul, relais simple | 0 | 0 | juste |
| mixte | 5 | 5 | juste |
