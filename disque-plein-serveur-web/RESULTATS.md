# Résultats : disque plein sur un serveur web

Debian 13.7, nginx 1.26.3, PHP 8.4.29.

- `temoin_df` : 100%
- `redirection_code` : 4
- `redirection_taille` : 8192
- `redirection_message` : sed: couldn't write 9 items to stdout: No space left on device
- `sed_i_code` : 4
- `sed_i_taille` : 5000
- `sed_i_message` : sed: couldn't write 9 items to /plein/sedXVn3QC: No space left on device
- `php_retour` : false ; taille 8192
- `php_atomique` : taille 5000
- `supprime_du_Mo` : 1
- `supprime_df_Mo` : 13
- `supprime_lsof` : sleep 7w 12582912 9 /plein/journal.log
- `vide_df_Mo` : 1
- `vide_processus` : vivant
- `inodes_df_h` : 0%
- `inodes_df_i` : 100%
- `inodes_message` : touch: cannot touch '/inodes/f199': No space left on device
- `inodes_du` : 301 /tmp/arbre/a
- `avant_session` : session 2
- `avant_envoi` : code 0 HTTP 200
- `plein_statique` : 200
- `plein_session` : session 1
- `plein_envoi` : HTTP 500
- `plein_journal_nginx` :  1 No space left on device
- `ext4_reserve` : 5.0 %
