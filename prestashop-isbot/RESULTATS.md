# Résultats : `Connection::isBot()` de PrestaShop 9.2.1 face aux agents récents

Série `serie-2026-12-06T15-24.jsonl`, PHP 8.5.13, liste de PrestaShop datée « 2026-04 » dans son commentaire. Protocole : `PROTOCOLE.md`.

## Témoins

- OK : Googlebot reconnu comme robot (témoin positif)
- OK : Chrome ordinaire non reconnu (témoin négatif)
- OK : agents de Lighthouse lus dans les fichiers de Lighthouse (non vides)

## Verdicts

| Agent | Attendu | `isBot()` | Conforme |
|---|---|---|---|
| Lighthouse 13.7.0 mobile (agent par défaut) | visiteur | visiteur | oui |
| Lighthouse 13.7.0 bureau (agent par défaut) | visiteur | visiteur | oui |
| Lighthouse 9.6.8 mobile (agent par défaut) | robot | robot | oui |
| Lighthouse 9.6.8 bureau (agent par défaut) | robot | robot | oui |
| GPTBot | robot | robot | oui |
| OAI-SearchBot | visiteur | visiteur | oui |
| ChatGPT-User | visiteur | visiteur | oui |
| ClaudeBot | robot | robot | oui |
| Claude-User | visiteur | visiteur | oui |
| Claude-SearchBot | visiteur | visiteur | oui |
| Meta-ExternalAgent | visiteur | visiteur | oui |
| GTmetrix | visiteur | visiteur | oui |
| Chrome ordinaire (témoin négatif) | visiteur | visiteur | oui |
| Googlebot (témoin positif) | robot | robot | oui |
| Agent fabriqué terminé par « /none » | robot | robot | oui |

15/15 verdicts conformes à l'attendu écrit avant la série.

## Agents utilisés

- Lighthouse 13.7.0 mobile (agent par défaut) : `Mozilla/5.0 (Linux; Android 11; moto g power (2022)) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/136.0.0.0 Mobile Safari/537.36`
- Lighthouse 13.7.0 bureau (agent par défaut) : `Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/136.0.0.0 Safari/537.36`
- Lighthouse 9.6.8 mobile (agent par défaut) : `Mozilla/5.0 (Linux; Android 7.0; Moto G (4)) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/98.0.4695.0 Mobile Safari/537.36 Chrome-Lighthouse`
- Lighthouse 9.6.8 bureau (agent par défaut) : `Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/98.0.4695.0 Safari/537.36 Chrome-Lighthouse`
- GPTBot : `Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; GPTBot/1.3; +https://openai.com/gptbot)`
- OAI-SearchBot : `Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko); compatible; OAI-SearchBot/1.3; +https://openai.com/searchbot`
- ChatGPT-User : `Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko); compatible; ChatGPT-User/1.0; +https://openai.com/bot`
- ClaudeBot : `Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; ClaudeBot/1.0; +claudebot@anthropic.com)`
- Claude-User : `Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; Claude-User/1.0; +Claude-User@anthropic.com)`
- Claude-SearchBot : `Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; Claude-SearchBot/1.0; +Claude-SearchBot@anthropic.com)`
- Meta-ExternalAgent : `meta-externalagent/1.1 (+https://developers.facebook.com/docs/sharing/webmasters/crawler)`
- GTmetrix : `Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/134.0.0.0 Safari/537.36 GTmetrix`
- Chrome ordinaire (témoin négatif) : `Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/159.0.0.0 Safari/537.36`
- Googlebot (témoin positif) : `Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)`
- Agent fabriqué terminé par « /none » : `Mozilla/5.0 (Linux; Android 14) AppleWebKit/537.36 Chrome/159.0.0.0 Mobile Safari/537.36 PhoneApp/none`
