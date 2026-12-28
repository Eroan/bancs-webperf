"""delai.py <réseau> <décalage s35> <décalage s30> <passages> : temps du premier octet de réponse, connexion neuve ; ordre tiré au sort"""
import os, random, re, subprocess, sys, time
from clients import C
from configurer import L
res, D, N = sys.argv[1], {'s35': int(sys.argv[2]), 's30': int(sys.argv[3])}, int(sys.argv[4]); X = os.environ.get('OPENSSL', '/opt/homebrew/bin/openssl')
PORT = {(s, n): p for s, ls in L.items() for n, p, _, _ in ls}; REQ = b'GET / HTTP/1.0\r\nHost: banc.test\r\n\r\n'
CAS = [('s35', 'l1', 'hybride'), ('s35', 'l1', 'classique'), ('s35', 'l3', 'classique'), ('s35', 'l3', 'hybride'), ('s35', 'l1', 'classique-p384'), ('s30', 'm1', 'classique'), ('s30', 'm1', 'hybride-p384'), ('s30', 'm3', 'classique')]
def va(s, l, c):
    d = time.perf_counter()
    p = subprocess.Popen([X, 's_client', '-connect', f'127.0.0.1:{D[s] + PORT[s, l]}', '-servername', 'banc.test', '-ign_eof', '-tls1_3', '-groups', C[c], '-msg'], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    p.stdin.write(REQ); p.stdin.flush(); b = b''; t = None
    while True:
        x = os.read(p.stdout.fileno(), 65536)
        if not x: break
        b += x
        if t is None and b'HTTP/1.1 200' in b: t = time.perf_counter() - d
    p.wait(); assert t and f'X-Liste: {l}'.encode() in b, (s, l, c, b[-500:])
    return t * 1000, len(re.findall(rb'<<< .*, ServerHello\s*$', b, re.M))
def vide():
    d = time.perf_counter(); subprocess.run([X, 's_client', '-connect', '127.0.0.1:9'], stdin=subprocess.DEVNULL, capture_output=True); return (time.perf_counter() - d) * 1000
for i in range(N + 1):
    for s, l, c in random.sample(CAS, len(CAS)):
        t, sh = va(s, l, c)
        if i: print(res, s, l, c, f'{t:.1f}', sh, f'{vide():.1f}', sep='\t', flush=True)
