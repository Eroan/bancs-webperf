# Mot de passe jetable commun aux comptes du banc : tiré au premier lancement, jamais versionné
[ -s .mdp ] || openssl rand -hex 16 > .mdp
export MDP=$(cat .mdp)
