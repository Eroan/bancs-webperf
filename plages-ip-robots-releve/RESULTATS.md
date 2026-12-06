# Résultats : plages d'adresses publiées par les opérateurs de robots

Relevé `releve-2026-12-06T16-03.jsonl` du 2026-12-06 (16:03 UTC), Python 3.14.4. Protocole : `PROTOCOLE.md`.

## Témoin

- OK : chaque liste lue en HTTP 200 avec au moins un préfixe

## Listes

| Opérateur | Robot | URL demandée | Adresse finale (si redirigée) | Préfixes | IPv4 | IPv6 | `creationTime` | Clés des préfixes |
|---|---|---|---|---|---|---|---|---|
| OpenAI | GPTBot | `https://openai.com/gptbot.json` |  | 18 | 18 | 0 | 2026-09-22T02:00:07.000000 | `ipv4Prefix` |
| OpenAI | OAI-SearchBot | `https://openai.com/searchbot.json` |  | 39 | 39 | 0 | 2026-01-02T11:00:00.000000 | `ipv4Prefix` |
| OpenAI | ChatGPT-User | `https://openai.com/chatgpt-user.json` |  | 366 | 366 | 0 | 2026-12-04T02:04:53.736286 | `ipv4Prefix` |
| OpenAI | OAI-AdsBot | `https://openai.com/adsbot.json` |  | 2 | 2 | 0 | 2026-05-12T03:00:00.000000 | `ipv4Prefix` |
| Google | robots courants (Googlebot…) | `https://developers.google.com/static/crawling/ipranges/common-crawlers.json` |  | 317 | 170 | 147 | 2026-12-04T15:56:14.000000 | `ipv4Prefix`, `ipv6Prefix` |
| Google | robots spéciaux | `https://developers.google.com/static/crawling/ipranges/special-crawlers.json` |  | 272 | 136 | 136 | 2026-12-04T15:56:14.000000 | `ipv4Prefix`, `ipv6Prefix` |
| Google | récupérateurs déclenchés par un utilisateur | `https://developers.google.com/static/crawling/ipranges/user-triggered-fetchers.json` |  | 1092 | 546 | 546 | 2026-12-04T15:56:14.000000 | `ipv4Prefix`, `ipv6Prefix` |
| Google | récupérateurs déclenchés par un utilisateur, Google | `https://developers.google.com/static/crawling/ipranges/user-triggered-fetchers-google.json` |  | 504 | 252 | 252 | 2026-12-04T15:56:14.000000 | `ipv4Prefix`, `ipv6Prefix` |
| Google | Google-Agent | `https://developers.google.com/static/crawling/ipranges/user-triggered-agents.json` |  | 20 | 12 | 8 | 2026-12-04T15:56:14.000000 | `ipv4Prefix`, `ipv6Prefix` |
| Perplexity | PerplexityBot | `https://perplexity.com/perplexitybot.json` | `https://www.perplexity.ai/perplexitybot.json` | 21 | 21 | 0 | 2026-11-18T16:30:18.000000 | `ipv4Prefix` |
| Perplexity | Perplexity-User | `https://perplexity.com/perplexity-user.json` | `https://www.perplexity.ai/perplexity-user.json` | 10 | 10 | 0 | 2026-10-28T16:48:51.000000 | `ipv4Prefix` |
| Apple | Applebot | `https://search.developer.apple.com/applebot.json` |  | 24 | 24 | 0 | 2026-09-15T10:00:00.000000 | `ipv4Prefix` |
| Amazon | Amazonbot | `https://developer.amazon.com/amazonbot/ip-addresses/` |  | 1292 | 1292 | 0 | 2026-09-08T05:24:10.610952+00:00 | `ipv4Prefix` |
| Amazon | Amzn-SearchBot | `https://developer.amazon.com/amazonbot/searchbot-ip-addresses/` |  | 816 | 816 | 0 | 2026-09-08T05:24:10.610952+00:00 | `ip_prefix` |
| Amazon | Amzn-User | `https://developer.amazon.com/amazonbot/live-ip-addresses/` |  | 1023 | 1023 | 0 | 2025-11-04T15:57:38.092840+00:00 | `ipv4Prefix` |
| Mistral | MistralAI-Index | `https://mistral.ai/mistralai-index-ips.json` |  | 2 | 2 | 0 | 2026-04-19T12:00:00.000000 | `ipv4Prefix` |
| Mistral | MistralAI-User | `https://mistral.ai/mistralai-user-ips.json` |  | 4 | 4 | 0 | 2025-02-19T12:00:00.000000 | `ipv4Prefix` |
| Anthropic | ClaudeBot, Claude-User, Claude-SearchBot | `https://claude.com/crawling/bots.json` |  | 14 | 14 | 0 | 2026-10-20T00:00:00Z | `ipv4Prefix` |
| Anthropic | Claude-Agent (navigateur hébergé) | `https://claude.com/.well-known/sail` |  | 10 | 10 | 0 | 2026-11-14 02:20:00+00:00 | `ipv4_prefixes`, `ipv6_prefixes` ; schéma `draft-kelley-webbotauth-sail-00`, services `Claude-Agent` (exhaustif) |

## DNS inverse puis direct, et présence dans la liste de l'opérateur

| Adresse | Nom inverse | Nom direct → adresses | Vérifiée par le DNS | Dans la liste |
|---|---|---|---|---|
| `192.178.4.1` | `crawl-192-178-4-1.googlebot.com` | `192.178.4.1` | oui | oui (`common-crawlers.json`) |
| `17.58.101.179` | `17-58-101-179.applebot.apple.com` | `17.58.101.179` | oui | non (`applebot.json`) |
