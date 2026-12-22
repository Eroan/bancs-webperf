# Protocole : `rsync --chmod` avec l'openrsync de macOS

**Question.** Le `rsync` livré par macOS (openrsync) applique-t-il `--chmod` comme le rsync de Samba ?

**Montage.** `essais.sh`, joué tel quel sur macOS (`/usr/bin/rsync`) et dans un conteneur `debian:13` (paquet `rsync`) : copie locale d'un fichier en 600 et d'un dossier en 700, `umask 022`, avec `-rt` puis `-a`, et six écritures de `--chmod`.

**Témoin.** Sans `--chmod`, les droits d'arrivée sont ceux de la source sur les deux outils.

**Relevé.** Code de sortie, droits du fichier et du dossier à l'arrivée, première ligne d'erreur.

**Limite.** Copie locale ; la copie par SSH vers un serveur n'est pas rejouée.
