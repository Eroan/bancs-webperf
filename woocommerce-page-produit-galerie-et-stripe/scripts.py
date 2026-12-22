#!/usr/bin/env python3
"""Relève les scripts de Stripe page par page puis les réponses du webhook ; écrit brut/scripts-<date>.json."""
import hashlib, hmac, json, re, subprocess as sp, tempfile, time
from datetime import datetime, timezone

m = json.load(open("montage.json"))
P, O = m["prefixe"], m["origine"]
X = "define('WP_HTTP_BLOCK_EXTERNAL',true);define('DISABLE_WP_CRON',true);"
ENV = ["-e", f"WORDPRESS_DB_HOST={P}-db", "-e", "WORDPRESS_DB_USER=root", "-e", f"WORDPRESS_DB_PASSWORD={m['mdp']}",
       "-e", "WORDPRESS_DB_NAME=wp", "-e", f"WORDPRESS_CONFIG_EXTRA={X}"]


def wp(*a):
    r = sp.run(["docker", "run", "--rm", "--network", f"{P}-net", "-v", f"{P}-html:/var/www/html", *ENV, "--user", "33:33",
                "wordpress:cli-php8.4", "wp", *a], capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(f"wp {a} : {r.stderr[-800:]}")
    return r.stdout.strip()


def curl(*a):
    return sp.run(["curl", "-s", *a], capture_output=True, text=True).stdout


def emplacements(liste):
    """None : clé absente (défaut de l'extension) ; [] : aucun emplacement."""
    code = "$s=get_option('woocommerce_stripe_settings');" \
           "foreach(['express_checkout_button_locations','link_button_locations','amazon_pay_button_locations'] as $k){%s}" \
           "update_option('woocommerce_stripe_settings',$s);echo 'ok';"
    return wp("eval", code % ("unset($s[$k]);" if liste is None else "$s[$k]=[];"))


def lire(h):
    s = re.findall(r"<script[^>]+src=[\"']([^\"']+)", h)
    liens = re.findall(r"<link[^>]+>", h)
    ext = [re.sub(r"\?.*", "", x).replace(O, "").replace("/wp-content/plugins/woocommerce-gateway-stripe", "…")
           for x in s if "woocommerce-gateway-stripe" in x or "js.stripe.com" in x]
    return {"stripe_js": any("js.stripe.com" in x for x in s), "scripts": ext, "octets_html": len(h),
            "indices": [x for x in liens if "stripe" in x and re.search(r"rel=['\"](preconnect|preload|dns-prefetch)", x)]}


def pages():
    r = {}
    for n, u in (("accueil", "/"), ("boutique", "/shop/"), ("fiche produit", "/product/produit-du-banc/")):
        r[n] = lire(curl("-L", O + u))
    with tempfile.NamedTemporaryFile() as c:
        pid = wp("post", "list", "--post_type=product", "--field=ID")
        curl("-L", "-c", c.name, "-b", c.name, f"{O}/?add-to-cart={pid}")
        for n, u in (("panier", "/cart/"), ("commande", "/checkout/")):
            h = curl("-L", "-c", c.name, "-b", c.name, O + u)
            r[n] = {**lire(h), "article_au_panier": "Produit du banc" in h}
    return r


S = {"meta": {"date": datetime.now(timezone.utc).isoformat(timespec="minutes"), "wordpress": wp("core", "version"),
              "woocommerce": wp("plugin", "get", "woocommerce", "--field=version"),
              "stripe": wp("plugin", "get", "woocommerce-gateway-stripe", "--field=version")}, "etats": {}}
S["etats"]["extension désactivée"] = pages()
wp("plugin", "activate", "woocommerce-gateway-stripe")
emplacements(None)
S["etats"]["emplacements par défaut"] = pages()
emplacements([])
S["etats"]["aucun emplacement"] = pages()
wp("option", "update", "banc_etat", "filtres")
S["etats"]["aucun emplacement, filtres à false"] = pages()
wp("option", "delete", "banc_etat")

U = f"{O}/?wc-api=wc_stripe"
corps = json.dumps({"id": "evt_banc", "object": "event", "type": "banc.inconnu", "livemode": False,
                    "data": {"object": {"id": "x", "object": "x"}}})


def poste(*h):
    return curl("-o", "/dev/null", "-w", "%{http_code}", "-X", "POST", "-H", "Content-Type: application/json", *h,
                "--data-binary", corps, U).strip()


def signe(secret, t=None):
    t = t or int(time.time())
    return "-H", f"Stripe-Signature: t={t},v1={hmac.new(secret.encode(), f'{t}.{corps}'.encode(), hashlib.sha256).hexdigest()}"


S["webhook"] = {"sans signature": poste(), "signé avec un autre secret": poste(*signe("whsec_autre")),
                "signé il y a dix minutes": poste(*signe("whsec_banc", int(time.time()) - 600)), "bien signé": poste(*signe("whsec_banc"))}
wp("plugin", "deactivate", "woocommerce-gateway-stripe")
f = f"brut/scripts-{datetime.now(timezone.utc):%Y-%m-%dT%H-%M}.json"
open(f, "w").write(json.dumps(S, ensure_ascii=False, indent=1))
print(json.dumps(S, ensure_ascii=False, indent=1))
