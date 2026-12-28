"""configurer.py : écrit .tmp/s35.conf, .tmp/s30.conf, .tmp/apache.conf ; une liste par port"""
H = 'X25519MLKEM768'
L = {'s35': [('l0', 8440, None, 'off'), ('l1', 8441, f'{H}/X25519:prime256v1:secp384r1', 'off'), ('l2', 8442, f'{H}:secp384r1:X25519:prime256v1', 'off'), ('l3', 8443, f'{H}/secp384r1/X25519:prime256v1', 'off')],
     's30': [('m0', 8450, None, 'off'), ('m1', 8451, 'X25519:prime256v1:secp384r1', 'off'), ('m2', 8452, 'secp384r1:X25519:prime256v1', 'off'), ('m2pref', 8453, 'secp384r1:X25519:prime256v1', 'on'), ('m3', 8454, 'secp384r1', 'off')]}
SUITES = 'ECDHE-ECDSA-AES128-GCM-SHA256:ECDHE-RSA-AES128-GCM-SHA256:ECDHE-ECDSA-AES256-GCM-SHA384:ECDHE-RSA-AES256-GCM-SHA384:ECDHE-ECDSA-CHACHA20-POLY1305:ECDHE-RSA-CHACHA20-POLY1305'
if __name__ == '__main__':
    for s, ls in L.items():
        o = ['worker_processes 1; events { worker_connections 4096; }', 'http {', "log_format tls '$server_port $ssl_protocol $ssl_curve $ssl_curves $arg_c';", 'access_log /tmp/tls.log tls buffer=32k flush=200ms; keepalive_timeout 0;', 'ssl_protocols TLSv1.2 TLSv1.3; ssl_session_cache shared:s:10m; ssl_session_timeout 1d;', f'ssl_ciphers {SUITES};', 'ssl_certificate /b/cert.pem; ssl_certificate_key /b/cle.pem;']
        for n, port, liste, pref in ls:
            o.append(f"server {{ listen {port} ssl; {'ssl_ecdh_curve ' + liste + ';' if liste else ''} ssl_prefer_server_ciphers {pref}; add_header X-Liste {n}; location / {{ return 200 \"{n}\\n\"; }} }}")
        open(f'.tmp/{s}.conf', 'w').write('\n'.join(o + ['}']) + '\n')
    a = ['ServerRoot /usr/local/apache2', 'ServerName banc.test', *[f'LoadModule {m}_module modules/mod_{m}.so' for m in ('mpm_event', 'authz_core', 'unixd', 'ssl', 'socache_shmcb', 'log_config')], 'User daemon', 'Group daemon', 'ErrorLog /proc/self/fd/2', 'DocumentRoot /usr/local/apache2/htdocs', 'SSLSessionCache shmcb:logs/s(512000)', 'SSLProtocol -all +TLSv1.2 +TLSv1.3', f'SSLCipherSuite {SUITES}', 'SSLHonorCipherOrder off']
    for n, port, liste, _ in L['s35']:
        if n in ('l1', 'l3'): a += [f'Listen {port}', f'<VirtualHost *:{port}>', 'SSLEngine on', 'SSLCertificateFile /b/cert.pem', 'SSLCertificateKeyFile /b/cle.pem', f'SSLOpenSSLConfCmd Curves {liste}', '</VirtualHost>']
    open('.tmp/apache.conf', 'w').write('\n'.join(a) + '\n')
