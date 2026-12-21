<?php
// Un passage par version du SDK : php cas.php <dossier d'installation> <version>. Imprime un objet JSON.
declare(strict_types=1);
[$_, $dossier, $version] = $argv;
require $dossier . '/vendor/autoload.php';

use Mcp\Server\Session\FileSessionStore;
use Mcp\Server\Transport\Http\Middleware\DnsRebindingProtectionMiddleware;
use Mcp\Server\Transport\StreamableHttpTransport;
use Nyholm\Psr7\Factory\Psr17Factory;
use Nyholm\Psr7\ServerRequest;
use Nyholm\Psr7Server\ServerRequestCreator;

const HOTE = 'mcp.exemple.com';
$classe = class_exists('Mcp\Server\Server') ? 'Mcp\Server\Server' : 'Mcp\Server';
$sessions = sys_get_temp_dir() . '/banc-mcp-' . getmypid();

function joue(ServerRequest|Psr\Http\Message\ServerRequestInterface $r, ?string $magasin, bool $regle = true): array
{
    global $classe;
    $f = new Psr17Factory();
    $b = $classe::builder()->setServerInfo('banc', '1.0')
        ->addTool(static fn (): string => 'pong', 'ping', description: 'Répond pong');
    if (null !== $magasin) {
        $b->setSession(new FileSessionStore($magasin));
    }
    $mw = null;
    if ($regle) {
        $mw = [];
        foreach (StreamableHttpTransport::defaultMiddleware() as $m) {
            $mw[] = $m instanceof DnsRebindingProtectionMiddleware
                ? new DnsRebindingProtectionMiddleware(allowedHosts: [HOTE]) : $m;
        }
    }
    try {
        $rep = $b->build()->run(new StreamableHttpTransport($r, $f, $f, middleware: $mw));
        $corps = (string) $rep->getBody();
        return ['statut' => $rep->getStatusCode(), 'session' => $rep->getHeaderLine('Mcp-Session-Id'),
            'allow' => $rep->getHeaderLine('Allow'), 'corps' => mb_substr(trim($corps), 0, 220)];
    } catch (Throwable $e) {
        return ['statut' => 0, 'session' => '', 'allow' => '', 'corps' => 'EXCEPTION ' . $e::class . ' : ' . $e->getMessage()];
    }
}
function requete(string $methode, string|array $corps = '', array $entetes = []): ServerRequest
{
    $corps = is_array($corps) ? json_encode($corps) : $corps;
    return new ServerRequest($methode, 'https://' . HOTE . '/mcp', $entetes + [
        'Content-Type' => 'application/json', 'Accept' => 'application/json, text/event-stream'], $corps);
}
$init = ['jsonrpc' => '2.0', 'id' => 1, 'method' => 'initialize', 'params' => ['protocolVersion' => '2025-11-25',
    'capabilities' => new stdClass(), 'clientInfo' => ['name' => 'banc', 'version' => '1']]];
$liste = ['jsonrpc' => '2.0', 'id' => 2, 'method' => 'tools/list'];
$v = ['MCP-Protocol-Version' => '2025-11-25'];
$moderne = ['jsonrpc' => '2.0', 'id' => 3, 'method' => 'tools/list', 'params' => ['_meta' => [
    'io.modelcontextprotocol/protocolVersion' => '2026-07-28',
    'io.modelcontextprotocol/clientInfo' => ['name' => 'banc', 'version' => '1'],
    'io.modelcontextprotocol/clientCapabilities' => new stdClass()]]];

$cas = [];
$cas['liste d\'hôtes par défaut, hôte public'] = joue(requete('POST', $init), $sessions, false);
$cas['liste réglée, sans Origin'] = joue(requete('POST', $init), $sessions);
$cas['liste réglée, Origin du même hôte'] = joue(requete('POST', $init, ['Origin' => 'https://' . HOTE]), $sessions);
$cas['liste réglée, Origin d\'un autre site'] = joue(requete('POST', $init, ['Origin' => 'https://autre.exemple.net']), $sessions);

// Host doublé par nyholm/psr7-server, sans port (production en HTTPS)
$_SERVER = ['REQUEST_METHOD' => 'POST', 'HTTPS' => 'on', 'HTTP_HOST' => HOTE, 'SERVER_PORT' => '443', 'REQUEST_URI' => '/mcp',
    'SERVER_PROTOCOL' => 'HTTP/1.1', 'CONTENT_TYPE' => 'application/json', 'HTTP_ACCEPT' => 'application/json, text/event-stream'];
$f = new Psr17Factory();
$globale = (new ServerRequestCreator($f, $f, $f, $f))->fromGlobals()->withBody($f->createStream(json_encode($init)));
$cas['requête de fromGlobals(), Host tel quel'] = joue($globale, $sessions) + ['host' => $globale->getHeaderLine('Host')];
$une = $globale->withHeader('Host', $globale->getHeader('Host')[0]);
$cas['requête de fromGlobals(), Host ramené à une valeur'] = joue($une, $sessions) + ['host' => $une->getHeaderLine('Host')];

foreach (['sans setSession()' => null, 'avec FileSessionStore' => $sessions] as $nom => $magasin) {
    $i = joue(requete('POST', $init), $magasin);
    $cas["$nom : initialize"] = $i;
    $s = $i['session'] !== '' ? ['Mcp-Session-Id' => $i['session']] : [];
    if ($s) {
        joue(requete('POST', ['jsonrpc' => '2.0', 'method' => 'notifications/initialized'], $v + $s), $magasin);
    }
    $cas["$nom : tools/list ensuite"] = joue(requete('POST', $liste, $v + $s), $magasin);
    $cas["$nom : GET"] = joue(requete('GET', '', $v + $s), $magasin);
    $cas["$nom : DELETE"] = joue(requete('DELETE', '', $v + $s), $magasin);
}
$cas['lot JSON-RPC (tableau)'] = joue(requete('POST', [$init]), $sessions);
$cas['JSON malformé'] = joue(requete('POST', '{"jsonrpc":'), $sessions);
$cas['tools/list de la révision 2026-07-28'] = joue(requete('POST', $moderne,
    ['MCP-Protocol-Version' => '2026-07-28', 'Mcp-Method' => 'tools/list']), $sessions);

array_map('unlink', glob($sessions . '/*') ?: []);
@rmdir($sessions);
echo json_encode(['version' => $version, 'php' => PHP_VERSION, 'classe' => $classe,
    'psr7' => Composer\InstalledVersions::getPrettyVersion('nyholm/psr7'),
    'psr7_server' => Composer\InstalledVersions::getPrettyVersion('nyholm/psr7-server'), 'cas' => $cas],
    JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES | JSON_PRETTY_PRINT), "\n";
