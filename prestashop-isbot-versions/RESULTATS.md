# Résultats : `Connection::isBot()` de PrestaShop 8.2.9, 9.2.2 et 9.3 (non publiée) face aux mêmes agents

Série `serie-2026-12-27T23-05.jsonl`, PHP 8.6.0 ; 9.3 lue au commit `b2385f7` de `develop`. Protocole : `PROTOCOLE.md`.

## Témoins

- OK : Chrome 159 ordinaire (témoin négatif)
- OK : Safari d'iPhone (témoin négatif)
- OK : Googlebot (témoin positif)

## Verdicts

| Agent | 8.2.9 | 9.2.2 | 9.3 | Conforme à l'attendu |
|---|---|---|---|---|
| Chrome 159 ordinaire (témoin négatif) | visiteur | visiteur | visiteur | oui |
| Safari d'iPhone (témoin négatif) | visiteur | visiteur | visiteur | oui |
| Googlebot (témoin positif) | robot | robot | robot | oui |
| HTC Desire, Chrome 120 | robot | robot | visiteur | oui |
| Motorola, navigateur intégré à Facebook | robot | robot | visiteur | oui |
| PageSpeed Insights mobile (agent publié par Google) | visiteur | robot | robot | oui |
| PageSpeed Insights bureau (agent publié par Google) | visiteur | robot | robot | oui |
| Lighthouse 13 en ligne de commande, mobile | visiteur | visiteur | visiteur | oui |
| Chrome sans interface (HeadlessChrome) | visiteur | visiteur | visiteur | oui |
| WebPageTest (PTST) | visiteur | visiteur | robot | oui |
| GTmetrix | visiteur | visiteur | visiteur | oui |
| GPTBot | visiteur | robot | robot | oui |
| ClaudeBot | visiteur | robot | robot | oui |
| OAI-SearchBot | visiteur | visiteur | robot | oui |
| ChatGPT-User | visiteur | visiteur | robot | oui |
| Claude-User | visiteur | visiteur | robot | oui |
| Meta-ExternalAgent | visiteur | visiteur | robot | oui |
| bingbot | visiteur | robot | robot | oui |
| curl | visiteur | visiteur | robot | oui |
| Sonde nommée (forme conseillée par Cloudflare) | visiteur | visiteur | robot | oui |

60/60 verdicts conformes à l'attendu écrit avant la série.

## Surcharge de classe (`surcharge/Connection.php`), fonction seule

Verdicts que la surcharge change ; tous les autres agents gardent celui du cœur.

| Version | Agent | Cœur | Surcharge |
|---|---|---|---|
| 8.2.9 | HTC Desire, Chrome 120 | robot | visiteur |
| 8.2.9 | Motorola, navigateur intégré à Facebook | robot | visiteur |
| 8.2.9 | WeChat, navigateur intégré | robot | visiteur |
| 9.2.2 | HTC Desire, Chrome 120 | robot | visiteur |
| 9.2.2 | Motorola, navigateur intégré à Facebook | robot | visiteur |
| 9.2.2 | WeChat, navigateur intégré | robot | visiteur |

Agents joués par version : 23, dont un robot qui se dit « motorola » (reste robot : oui).

## Agents utilisés

- Chrome 159 ordinaire (témoin négatif) : `Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/159.0.0.0 Safari/537.36`
- Safari d'iPhone (témoin négatif) : `Mozilla/5.0 (iPhone; CPU iPhone OS 18_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/27.3 Mobile/15E148 Safari/604.1`
- Googlebot (témoin positif) : `Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)`
- HTC Desire, Chrome 120 : `Mozilla/5.0 (Linux; Android 6.0; HTC Desire 626 Build/MRA58K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Mobile Safari/537.36`
- Motorola, navigateur intégré à Facebook : `Mozilla/5.0 (Linux; Android 15; motorola edge 50 Build/V1UUI35H.15; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/159.0.0.0 Mobile Safari/537.36 [FB_IAB/FB4A;FBAV/540.0.0.0;]`
- PageSpeed Insights mobile (agent publié par Google) : `Mozilla/5.0 (Linux; Android 11; moto g power (2022)) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/159.0.0.0 Mobile Safari/537.36 Chrome-Lighthouse`
- PageSpeed Insights bureau (agent publié par Google) : `Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/159.0.0.0 Safari/537.36 Chrome-Lighthouse`
- Lighthouse 13 en ligne de commande, mobile : `Mozilla/5.0 (Linux; Android 11; moto g power (2022)) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/159.0.0.0 Mobile Safari/537.36`
- Chrome sans interface (HeadlessChrome) : `Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) HeadlessChrome/159.0.0.0 Safari/537.36`
- WebPageTest (PTST) : `Mozilla/5.0 (Linux; Android 11; moto g power (2022)) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/159.0.0.0 Mobile Safari/537.36 PTST/260101.000000`
- GTmetrix : `Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/134.0.0.0 Safari/537.36 GTmetrix`
- GPTBot : `Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; GPTBot/1.3; +https://openai.com/gptbot)`
- ClaudeBot : `Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; ClaudeBot/1.0; +claudebot@anthropic.com)`
- OAI-SearchBot : `Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko); compatible; OAI-SearchBot/1.3; +https://openai.com/searchbot`
- ChatGPT-User : `Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko); compatible; ChatGPT-User/1.0; +https://openai.com/bot`
- Claude-User : `Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; Claude-User/1.0; +Claude-User@anthropic.com)`
- Meta-ExternalAgent : `meta-externalagent/1.1 (+https://developers.facebook.com/docs/sharing/webmasters/crawler)`
- bingbot : `Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; bingbot/2.0; +http://www.bing.com/bingbot.htm) Chrome/159.0.0.0 Safari/537.36`
- curl : `curl/8.17.0`
- Sonde nommée (forme conseillée par Cloudflare) : `my-app/1.0`
