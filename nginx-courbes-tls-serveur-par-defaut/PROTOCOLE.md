# nginx : `ssl_ecdh_curve` posée dans un `server` qui n'est pas celui par défaut

**Question.** Un site déclare `ssl_ecdh_curve` dans son propre bloc `server`, alors que le serveur par défaut du port (celui qui refuse les noms inconnus par `ssl_reject_handshake on`) ne la porte pas. La liste est-elle appliquée ?

**Montage.** Images officielles `nginx:1.30.9` et `nginx:1.31.11`, certificat ECDSA P-256 auto-signé. Quatre configurations (`conf/`) qui demandent la même liste, `X25519:prime256v1` : dans le `server` du site seulement, dans `http { }`, dans les deux `server`, dans un serveur unique (témoin).

**Mesure.** `openssl s_client -tls1_3 -groups <groupe>` propose un seul groupe à la fois, avec le nom du site en SNI. Six groupes : les deux de la liste, quatre qui n'y sont pas. « Accepté » : une suite TLS 1.3 est négociée.

**Critère.** La liste est respectée si les deux groupes demandés sont acceptés et les quatre autres refusés.

**Limites.** TLS 1.3 seulement, client et serveur sur le même OpenSSL. Aucune durée mesurée.

Rejouer : `bash run.sh`.
