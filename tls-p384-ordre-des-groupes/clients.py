"""clients.py : groupes annoncés par chaque client du banc (« * » : part de clé envoyée)"""
C = {'hybride': '*X25519MLKEM768:*X25519:P-256:P-384', 'hybride-p384': '*X25519MLKEM768:*P-384:*X25519:P-256', 'classique': '*X25519:P-256:P-384', 'classique-p384': '*P-384:*X25519:P-256',
     'hybride-annonce': '*X25519:X25519MLKEM768:P-256:P-384', 'sans-p384': '*X25519:P-256', 'tls12': 'X25519:P-256:P-384'}
