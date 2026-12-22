#!/usr/bin/env python3
"""Produit RESULTATS.md à partir de brut/ : une section par script, sortie utile seulement."""
import re
from pathlib import Path
D = Path(__file__).parent
SECTIONS = [
    ("10-2fa", "Double authentification : formulaire, XML-RPC, API REST, déblocage", "`cookie_session=0` : aucune session avant la saisie du code. `blogid` : connexion XML-RPC acceptée ; `faultString` : refusée."),
    ("12-2fa-wordfence", "Double authentification : Wordfence 9.2.1", "Compte administrateur, 2FA en TOTP."),
    ("15-multicall", "system.multicall : plusieurs mots de passe dans une requête", "Couple (erreurs, succès) sur les appels d'une même requête."),
    ("20-limiter", "Limiter les essais : extension, nginx, authentification HTTP", ""),
    ("22-auth-http", "Authentification HTTP sur /wp-admin/ : trois écritures nginx devant PHP-FPM", ""),
    ("25-fail2ban", "fail2ban : filtre sur le journal d'accès", "Journal fabriqué, six lignes par adresse : .10 formulaire en échec, .11 affichage de la page, .12 connexion réussie, .13 XML-RPC, .14 réponses 429, .15 demandes de mot de passe (trois lignes). `maxretry` 5."),
    ("30-sels", "Sels, sessions, mots de passe d'application", "La session encore valide juste après la rotation vient du délai de relecture d'OPcache : voir la fin de la section « Code d'extension »."),
    ("40-wordfence-desinstaller", "Retrait de Wordfence, première série", "La page a été demandée aussitôt après la suppression du fichier : OPcache servait encore sa copie. Le cas « waf supprimé » se lit dans la section « wordfence-waf.php absent »."),
    ("41-wordfence-admin-contre-wpcli", "Retrait de Wordfence, seconde série : administration contre WP-CLI", "Même réserve pour « panne » : demandée aussitôt, voir la section suivante."),
    ("42-wordfence-fichier-absent", "wordfence-waf.php absent, bloc de configuration resté, sous Apache", ""),
    ("45-user-ini", "auto_prepend_file : retard de lecture de .user.ini (plusieurs processus PHP)", "`user_ini.cache_ttl` ramené à 20 s."),
    ("46-user-ini-un-processus", "Même essai, un seul processus PHP", ""),
    ("50-code-extension", "Code d'extension, refus de xmlrpc.php sous Apache, délai de prise en compte des sels", ""),
    ("60-scanners", "ClamAV et maldet, première série", ""),
    ("61-maldet-proprietaire", "maldet selon le propriétaire des fichiers", "Les fichiers `/tmp/linux-malware-detect/…` sont ceux des tests livrés avec l'outil."),
]
BRUIT = re.compile(r"setpgid|^\s*$|detached HEAD|git switch|^You are in|changes and commit|state without|If you want|do so \(now|^Or undo|^Turn off|signal process started|Stack trace|^#\d+ ")
out = ["# Résultats : accès à un site WordPress", "", "Série du 2026-12-22. Produit par `synthese.py` à partir de `brut/` ; protocole dans `PROTOCOLE.md`.", ""]
for cle, titre, note in SECTIONS:
    f = D / "brut" / f"{cle}.txt"
    if not f.exists():
        continue
    out += [f"## {titre}", ""] + ([note, ""] if note else [])
    out += ["```text"] + [l.rstrip() for l in f.read_text().splitlines() if not BRUIT.search(l)] + ["```", ""]
(D / "RESULTATS.md").write_text("\n".join(out))
print(len(out), "lignes")
