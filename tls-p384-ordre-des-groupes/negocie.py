"""negocie.py <serveur> <décalage de port> <passages> : groupe obtenu et nombre de ServerHello, par le client openssl"""
import os, re, subprocess, sys
from clients import C
from configurer import L
s, dec, N = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); X = os.environ.get('OPENSSL', '/opt/homebrew/bin/openssl')
listes = [x for x in L['s35' if s == 'apache' else s] if s != 'apache' or x[0] in ('l1', 'l3')]
NOM = {'secp384r1': 'secp384r1', 'prime256v1': 'prime256v1', 'X25519': 'X25519'}
for p in range(N):
    for n, port, _, _ in listes:
        for c, g in C.items():
            r = subprocess.run([X, 's_client', '-connect', f'127.0.0.1:{dec + port}', '-servername', 'banc.test', '-tls1_2' if c == 'tls12' else '-tls1_3', '-groups', g, '-msg'], input=b'', capture_output=True, timeout=20)
            o = (r.stdout + r.stderr).decode('latin1'); sh = len(re.findall(r'<<< .*, ServerHello\s*$', o, re.M))
            m = re.search(r'Negotiated TLS1\.3 group: (\S+)', o); t = re.search(r'Peer Temp Key: (?:ECDH, )?(\w+)', o)
            ok = re.search(r'^New, TLSv1\.[23], Cipher is \w', o, re.M)
            grp = 'echec' if not ok else m.group(1) if m and m.group(1) != '<NULL>' else NOM[t.group(1)]
            print(s, n, c, grp, sh, sep='\t', flush=True)
