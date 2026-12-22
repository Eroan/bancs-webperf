# Protocole : en-tête collant masqué selon le sens du défilement

Question : le CSS et le script publiés au wiki (`extrait.css`, `extrait.js`, exécutés tels quels) masquent-ils l'en-tête
à la descente et le rendent-ils à la remontée, sans décalage compté, sans enfermer un tiroir `position: fixed`, avec un
en-tête rendu quand un lien masqué reçoit le focus clavier et sans animation quand le visiteur la refuse ?

Molette réelle du pilote, 700 ms d'attente après chaque geste ; position lue par `getBoundingClientRect()`. Attendus :
liste de `synthese.py`, écrite avant la série. Une première série, sans la règle `.entete:has(:focus-visible) { transition: none }`, a manqué l'attendu « défilement
inchangé par ce focus » quand la transition est active : la règle a été ajoutée et l'ancien code gardé en témoin. Limites : pas d'appareil tactile réel, rebond d'iOS non reproduit.
Rejouer : `npm i && bash run.sh`.
