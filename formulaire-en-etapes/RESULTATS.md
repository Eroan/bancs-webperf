# Résultats : formulaire en plusieurs étapes

| Relevé | chromium 156.0.8078.4 | webkit 27.2 | firefox 159.0 |
|---|---|---|---|
| sansJs_etapes | 3 | 3 | 3 |
| sansJs_envoi | {"sujet": "s", "nom": "n", "mail": "m@exemple.test", "dossier": "", "message": "sans-js"} | "non joué" | "non joué" |
| depart | [1, "Étape 1 sur 3 : Demande de devis"] | [1, "Étape 1 sur 3 : Demande de devis"] | [1, "Étape 1 sur 3 : Demande de devis"] |
| vide | ["Votre projet", "sujet"] | ["Votre projet", "sujet"] | ["Votre projet", "sujet"] |
| entree | ["Étape 2 sur 3 : Demande de devis", "Vos coordonnées", "/page.html"] | ["Étape 2 sur 3 : Demande de devis", "Vos coordonnées", "/page.html"] | ["Étape 2 sur 3 : Demande de devis", "Vos coordonnées", "/page.html"] |
| retour | ["Étape 1 sur 3 : Demande de devis", "Refonte", "/page.html"] | ["Étape 1 sur 3 : Demande de devis", "Refonte", "/page.html"] | ["Étape 1 sur 3 : Demande de devis", "Refonte", "/page.html"] |
| recharge | ["Étape 2 sur 3 : Demande de devis", "A", true, ""] | ["Étape 2 sur 3 : Demande de devis", "A", true, ""] | ["Étape 2 sur 3 : Demande de devis", "A", true, ""] |
| recharge3 | "Étape 3 sur 3 : Demande de devis" | "Étape 3 sur 3 : Demande de devis" | "Étape 3 sur 3 : Demande de devis" |
| envoi | {"sujet": "Refonte", "urgent": "oui", "nom": "A", "mail": "a@exemple.test", "dossier": "", "message": "chromium"} | {"sujet": "Refonte", "urgent": "oui", "nom": "A", "mail": "a@exemple.test", "dossier": "", "message": "webkit"} | {"sujet": "Refonte", "urgent": "oui", "nom": "A", "mail": "a@exemple.test", "dossier": "", "message": "firefox"} |
| memoire | 0 | 0 | 0 |
| axe | [[], [], []] | [[], [], []] | [[], [], []] |
| naif | ["/naif.html", "BUTTON"] | ["/naif.html", "BODY"] | ["/naif.html", "BUTTON"] |
