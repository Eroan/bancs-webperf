#!/usr/bin/env python3
"""Synthèse du banc redis-object-cache-acl-info : imprime RESULTATS.md depuis brut/serie-*.jsonl."""
import glob, json, os, sys
src = sys.argv[1] if len(sys.argv) > 1 else sorted(glob.glob("brut/serie-*.jsonl"))[-1]
X = [json.loads(l) for l in open(src)]
m, cas = X[0], X[1:]
avec = [c for c in cas if c["regle"] == "avec +info"]
temoins = [(f"avec +info, Redis Object Cache {c['version_demandee']} connecté, page en 200 et cache rempli",
            c["wp_redis_status"] == "Status: Connected" and c["page"].startswith("200") and int(c["cles_prefixe"]) > 0) for c in avec]
L = ["# Résultats : Redis Object Cache et un utilisateur ACL sans la commande `INFO`\n",
     f"Série `{os.path.basename(src)}` : WordPress {m['wordpress']}, PHP {m['php']}, phpredis {m['phpredis']}, "
     f"Redis {m['redis']}, WP-CLI {m['wp_cli']}. Protocole : `PROTOCOLE.md`.\n", "## Témoins\n"]
L += [f"- {'OK' if v else 'ÉCHEC'} : {n}" for n, v in temoins]
L += ["", "## Cas\n",
      "| Redis Object Cache | Règle ACL | Page `/?p=1` (code final, redirections) | Message « Error establishing a Redis connection » dans la page | `wp redis status` | Erreur Redis remontée | Clés sous le préfixe | Commandes refusées (journal ACL) |",
      "|---|---|---|---|---|---|---|---|"]
for c in cas:
    L.append(f"| {c['version_demandee']} (lue : {c['version_lue'] or '-'}) | {c['regle']} (`{c['acl']}`) | {c['page']} | {'oui' if c['message_erreur_dans_la_page'] != '0' else 'non'} | "
             f"{c['wp_redis_status']} | {('`' + c['erreur_redis'] + '`') if c['erreur_redis'] else '-'} | {c['cles_prefixe']} | {c['commandes_refusees']} |")
open("RESULTATS.md", "w").write("\n".join(L) + "\n")
print("\n".join(L))
