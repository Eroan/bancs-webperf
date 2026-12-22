# Résultats : téléversement de fichiers

Série : `serie-2026-12-22.json` (2026-12-22). axe-core 4.14.1. Chrome 159.0.8154.113, Firefox 159.0, WebKit 27.2 (Firefox et WebKit de Playwright).

| Relevé | Chrome | Firefox | WebKit |
|---|---|---|---|
| premier_choix | champ : `a.pdf`, liste : `Retirer a.pdf`, erreur : vide, etat : `1 fichier prêt à l'envoi.`, invalide : aucun | champ : `a.pdf`, liste : `Retirer a.pdf`, erreur : vide, etat : `1 fichier prêt à l'envoi.`, invalide : aucun | champ : `a.pdf`, liste : `Retirer a.pdf`, erreur : vide, etat : `1 fichier prêt à l'envoi.`, invalide : aucun |
| second_choix_cumule | champ : `a.pdf` ; `b.png`, liste : `Retirer a.pdf` ; `Retirer b.png`, erreur : vide, etat : `2 fichiers prêts à l'envoi.`, invalide : aucun | champ : `a.pdf` ; `b.png`, liste : `Retirer a.pdf` ; `Retirer b.png`, erreur : vide, etat : `2 fichiers prêts à l'envoi.`, invalide : aucun | champ : `a.pdf` ; `b.png`, liste : `Retirer a.pdf` ; `Retirer b.png`, erreur : vide, etat : `2 fichiers prêts à l'envoi.`, invalide : aucun |
| refuses | champ : `a.pdf` ; `b.png`, liste : `Retirer a.pdf` ; `Retirer b.png`, erreur : `c.txt : format refusé. lourd.pdf : 3 Mo, trop lourd.`, etat : `2 fichiers prêts à l'envoi.`, invalide : `true` | champ : `a.pdf` ; `b.png`, liste : `Retirer a.pdf` ; `Retirer b.png`, erreur : `c.txt : format refusé. lourd.pdf : 3 Mo, trop lourd.`, etat : `2 fichiers prêts à l'envoi.`, invalide : `true` | champ : `a.pdf` ; `b.png`, liste : `Retirer a.pdf` ; `Retirer b.png`, erreur : `c.txt : format refusé. lourd.pdf : 3 Mo, trop lourd.`, etat : `2 fichiers prêts à l'envoi.`, invalide : `true` |
| retrait | champ : `b.png`, liste : `Retirer b.png`, erreur : vide, etat : `1 fichier prêt à l'envoi.`, invalide : aucun, focus : `Retirer b.png` | champ : `b.png`, liste : `Retirer b.png`, erreur : vide, etat : `1 fichier prêt à l'envoi.`, invalide : aucun, focus : `Retirer b.png` | champ : `b.png`, liste : `Retirer b.png`, erreur : vide, etat : `1 fichier prêt à l'envoi.`, invalide : aucun, focus : `Retirer b.png` |
| retrait_du_dernier | champ : aucun, liste : aucun, erreur : vide, etat : `0 fichier prêt à l'envoi.`, invalide : aucun, focus : `pieces` | champ : aucun, liste : aucun, erreur : vide, etat : `0 fichier prêt à l'envoi.`, invalide : aucun, focus : `pieces` | champ : aucun, liste : aucun, erreur : vide, etat : `0 fichier prêt à l'envoi.`, invalide : aucun, focus : `pieces` |
| champ_nu_second_choix | `b.png` | `b.png` | `b.png` |
| focus_possible | hidden : non, masque_a_l_oeil : oui | hidden : non, masque_a_l_oeil : oui | hidden : non, masque_a_l_oeil : oui |
| hauteur_zone | `128` | `128` | `128` |
| clic_hors_du_bouton_ouvre | oui | oui | oui |
| axe | aucun | aucun | aucun |
| depot_sur_le_champ | champ : `a.pdf`, liste : `Retirer a.pdf`, erreur : `c.txt : format refusé.`, etat : `1 fichier prêt à l'envoi.`, invalide : `true` | non relevé | non relevé |
| depot_hors_accept_sur_champ_nu | `c.txt` | non relevé | non relevé |
| reception | `<32 hexa>.pdf` | `<32 hexa>.pdf` | `<32 hexa>.pdf` |
| envoi_sans_fichier | aucun | aucun | aucun |
| progression | complete : oui, recus : `1` | complete : oui, recus : `1` | complete : oui, recus : `1` |
| erreurs | `0` | `0` | `0` |
| php_png | `<32 hexa>.png` | non relevé | non relevé |
| php_code_nomme_jpg | `format refusé` | non relevé | non relevé |
| php_trop_lourd | `trop lourd` | non relevé | non relevé |
