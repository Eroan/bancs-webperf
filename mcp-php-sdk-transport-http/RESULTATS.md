# Résultats : transport HTTP du SDK MCP PHP, de 0.8.1 à 0.10.0

Relevé du 2026-12-22, PHP 8.5.13, 0.8.1 : classe `Mcp\Server`, nyholm/psr7 1.8.3, nyholm/psr7-server 1.1.0 ; 0.9.0 : classe `Mcp\Server`, nyholm/psr7 1.8.3, nyholm/psr7-server 1.1.0 ; 0.10.0 : classe `Mcp\Server\Server`, nyholm/psr7 1.8.3, nyholm/psr7-server 1.1.0.

Témoins : conformes.

| Cas | 0.8.1 | 0.9.0 | 0.10.0 |
|---|---|---|---|
| liste d'hôtes par défaut, hôte public | `403` : Forbidden: Invalid Host header. | `403` : Forbidden: Invalid Host header. | `403` : Forbidden: Invalid Host header. |
| liste réglée, sans Origin | `200`, `Mcp-Session-Id` posé | `200`, `Mcp-Session-Id` posé | `200`, `Mcp-Session-Id` posé |
| liste réglée, Origin du même hôte | `200`, `Mcp-Session-Id` posé | `200`, `Mcp-Session-Id` posé | `200`, `Mcp-Session-Id` posé |
| liste réglée, Origin d'un autre site | `403` : Forbidden: Invalid Origin header. | `403` : Forbidden: Invalid Origin header. | `403` : Forbidden: Invalid Origin header. |
| requête de fromGlobals(), Host tel quel | `403` : Forbidden: Invalid Host header. | `403` : Forbidden: Invalid Host header. | `403` : Forbidden: Invalid Host header. |
| requête de fromGlobals(), Host ramené à une valeur | `200`, `Mcp-Session-Id` posé | `200`, `Mcp-Session-Id` posé | `200`, `Mcp-Session-Id` posé |
| sans setSession() : initialize | `200`, `Mcp-Session-Id` posé | `200`, `Mcp-Session-Id` posé | `200` |
| sans setSession() : tools/list ensuite | `404` : {"jsonrpc":"2.0","error":{"code":-32600,"message":"Session not found or has expired."}} | `404` : {"jsonrpc":"2.0","error":{"code":-32600,"message":"Session not found or has expired."}} | `200` |
| sans setSession() : GET | `405`, `Allow: POST, DELETE, OPTIONS` : {"jsonrpc":"2.0","error":{"code":-32600,"message":"Method Not Allowed"}} | `405`, `Allow: POST, DELETE, OPTIONS` : {"jsonrpc":"2.0","error":{"code":-32600,"message":"Method Not Allowed"}} | `405`, `Allow: POST, OPTIONS` : {"jsonrpc":"2.0","error":{"code":-32600,"message":"Method Not Allowed"}} |
| sans setSession() : DELETE | `200` | `200` | `405`, `Allow: POST, OPTIONS` : {"jsonrpc":"2.0","error":{"code":-32600,"message":"Method Not Allowed"}} |
| avec FileSessionStore : initialize | `200`, `Mcp-Session-Id` posé | `200`, `Mcp-Session-Id` posé | `200`, `Mcp-Session-Id` posé |
| avec FileSessionStore : tools/list ensuite | `200`, `Mcp-Session-Id` posé | `200`, `Mcp-Session-Id` posé | `200`, `Mcp-Session-Id` posé |
| avec FileSessionStore : GET | `405`, `Allow: POST, DELETE, OPTIONS` : {"jsonrpc":"2.0","error":{"code":-32600,"message":"Method Not Allowed"}} | `405`, `Allow: POST, DELETE, OPTIONS` : {"jsonrpc":"2.0","error":{"code":-32600,"message":"Method Not Allowed"}} | `405`, `Allow: POST, DELETE, OPTIONS` : {"jsonrpc":"2.0","error":{"code":-32600,"message":"Method Not Allowed"}} |
| avec FileSessionStore : DELETE | `200` | `200` | `200` |
| lot JSON-RPC (tableau) | `200`, `Mcp-Session-Id` posé | `200`, `Mcp-Session-Id` posé | `400` : {"jsonrpc":"2.0","error":{"code":-32600,"message":"JSON-RPC batching is not supported; send one message per request."}} |
| JSON malformé | `200`, erreur JSON-RPC : {"jsonrpc":"2.0","error":{"code":-32700,"message":"Syntax error"}} | `200`, erreur JSON-RPC : {"jsonrpc":"2.0","error":{"code":-32700,"message":"Syntax error"}} | `400` : {"jsonrpc":"2.0","error":{"code":-32700,"message":"Syntax error"}} |
| tools/list de la révision 2026-07-28 | `200` | `200` | `200` |

En-tête `Host` reçu par le transport : requête de fromGlobals(), Host tel quel : `mcp.exemple.com, mcp.exemple.com` ; requête de fromGlobals(), Host ramené à une valeur : `mcp.exemple.com`.
