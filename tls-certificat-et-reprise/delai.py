"""delai.py <réseau> <port de base> <passages> : temps du premier octet de réponse, connexion neuve, par le client openssl ; ordre tiré au sort"""
import os, random, subprocess, sys, tempfile, time
res, base, N = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); X = os.environ.get('OPENSSL', '/opt/homebrew/bin/openssl'); T = tempfile.mkdtemp()
REQ = b'GET / HTTP/1.0\r\nHost: banc.test\r\n\r\n'; open(f'{T}/req', 'wb').write(REQ)
def va(port, args, veut):
    d = time.perf_counter()
    p = subprocess.Popen([X, 's_client', '-connect', f'127.0.0.1:{port}', '-servername', 'banc.test', '-ign_eof', *args], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    if '-early_data' not in args: p.stdin.write(REQ); p.stdin.flush()
    b = b''; t = None
    while True:
        x = os.read(p.stdout.fileno(), 65536)
        if not x: break
        b += x
        if t is None and b'HTTP/1.1 200' in b: t = time.perf_counter() - d
    p.wait(); assert t and all(v in b for v in veut), (args, veut, b[-600:])
    return t * 1000, int(b.split(b'SSL handshake has read ')[1].split()[0])
# lancement seul du client : même commande, vers un port qui refuse
def vide():
    d = time.perf_counter(); subprocess.run([X, 's_client', '-connect', '127.0.0.1:9'], stdin=subprocess.DEVNULL, capture_output=True); return (time.perf_counter() - d) * 1000
C = [(c, v, r) for c in ('p256', 'rsa4096') for v in ('1.2', '1.3') for r in ('neuve', 'reprise', '0-rtt') if not (v == '1.2' and r == '0-rtt')]
PORT = {'rsa2048': 1, 'rsa4096': 2, 'p256': 3, 'p384': 4}
for c in ('rsa2048', 'p384'): C.append((c, '1.3', 'neuve'))
for i in range(N + 1):
    for c, v, r in random.sample(C, len(C)):
        s = f'{T}/{c}{v}'; a = ['-tls1_2' if v == '1.2' else '-tls1_3']; port = base + PORT[c]
        if r != 'neuve':
            va(port, a + ['-sess_out', s], [b'New,'])   # un ticket neuf par mesure : nginx refuse un 0-RTT rejoué
            a += ['-sess_in', s] + (['-early_data', f'{T}/req'] if r == '0-rtt' else [])
        t, lu = va(port, a, [b'New,' if r == 'neuve' else b'Reused,'] + ([b'Early data was accepted'] if r == '0-rtt' else []))
        if i: print(res, c, v, r, f'{t:.1f}', lu, f'{vide():.1f}', sep='\t', flush=True)
