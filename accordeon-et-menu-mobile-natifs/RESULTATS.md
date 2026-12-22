# Résultats : accordéon en `<details>` et menu mobile en `popover`

Série du 2026-12-22, Playwright 1.65.0 : chrome 159.0.8154.113, firefox 159.0, webkit 27.2.

Témoins : conformes.

| Relevé | chrome | firefox | webkit |
|---|---|---|---|
| deux open, même name : ouverts au chargement | d1 | d1 | d1 |
| clic question 1 | q1,d1 | q1,d1 | q1,d1 |
| clic question 2 : la 1 se ferme | q2,d1 | q2,d1 | q2,d1 |
| question cliquée, position avant puis après (px) | 380 puis -536 | 382 puis -550 | 381 puis -535 |
| Entrée ouvre | oui | oui | oui |
| Espace ferme | oui | oui | oui |
| Ctrl+F : recherche intégrée | non pilotable | non pilotable | non pilotable |
| même geste avec recalage au toggle (px) | 380 puis 0 | 382 puis 0 | 381 puis 0 |
| ancre #retour dans un details fermé : ouvert | oui | oui | oui |
| ancre #dansp dans hidden=until-found : révélé | oui | oui | oui |
| ancre #dansp : aria-expanded mis à jour par beforematch | true | true | true |
| ancre #danscache dans hidden simple : révélé | non | non | non |
| fragment de texte dans un details fermé : ouvert | oui | oui | oui |
| fragment de texte dans hidden=until-found : révélé | oui | oui | oui |
| Tab depuis la question 1 fermée : contenu replié sauté | q2 > q3 | q2 > q3 | q2 > q3 |
| arbre : question 1 | [{"role":"DisclosureTriangleGrouped","nom":"Quels délais de livraison ?","dep":false},{"role":"heading","nom":"Quels délais de livraison ?"}] | non relevé | non relevé |
| arbre : titre sous summary role=button | [{"role":"button","nom":"Titre sous role button","dep":false},{"role":"heading","nom":"Titre sous role button"}] | non relevé | non relevé |
| impression : réponse repliée présente | non | non relevé | non relevé |
| impression : avec ::details-content en content-visibility visible | oui | non relevé | non relevé |
| menu : fermé au départ, 390 px | none | none | none |
| menu : ouvert au clavier | oui | oui | oui |
| menu : focus après ouverture | burger | burger | burger |
| menu : couvre la hauteur malgré un en-tête en transform | 0 à 800 sur 800 | 0 à 800 sur 800 | 0 à 800 sur 800 |
| menu : neuf Tab, page inerte | fermer > m1 > sms > m4 > BODY > burger > fermer > m1 > sms | fermer > m1 > sms > m4 > BODY > burger > fermer > m1 > sms | fermer > m1 > sms > m4 > BODY > burger > fermer > m1 > sms |
| menu : page atteinte par Tab | non | non | non |
| menu : Échap ferme | oui | oui | oui |
| menu : focus après Échap | burger | burger | burger |
| menu : inert retiré | oui | oui | oui |
| menu : clic sur le voile ferme | oui | oui | oui |
| menu : page défilée sous le menu (px) | 0 | 0 | 0 |
| menu : sous-menu ouvert, menu toujours ouvert | oui | oui | oui |
| menu : clic sur un lien d'ancre ferme | oui | oui | oui |
| menu : passage à 1200 px, popover fermé et page active | oui | oui | oui |
| menu : visible à 1200 px sans être ouvert | oui | oui | oui |
| menu sans script : neuf Tab | fermer > m1 > sms > m4 > lienpage > lienpied > BODY > logo > burger | fermer > m1 > sms > m4 > lienpage > lienpied > BODY > logo > burger | fermer > m1 > sms > m4 > lienpage > lienpied > BODY > logo > burger |
| arbre : bouton et menu ouvert | [["button","Menu",true],["navigation","Principale",null],["button","Fermer",null],["group","",null]] | non relevé | non relevé |
