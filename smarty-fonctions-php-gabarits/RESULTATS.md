# Résultats : fonctions PHP dans un gabarit Smarty 4 et 5

Série `serie-2027-01-01T23-03.jsonl`, Smarty 4.5.7, 4.6.1, 4.6.5, 5.9.5, PHP 8.6.0. Protocole : `PROTOCOLE.md`.

## Smarty 4.5.7

| Gabarit | Non enregistrée : sortie | Avis | Enregistrée : sortie | Avis |
|---|---|---|---|---|
| strpos en condition : `{if strpos($s,"b")!==false}oui{/if}` | `oui` | Using unregistered function "strpos" in a template is deprecated and will be removed in a future release. Use Smarty::registerPlugin to explicitly register a custom modifier. | `oui` | aucun |
| preg_match en condition : `{if preg_match("/b/",$s)}oui{/if}` | `oui` | Using unregistered function "preg_match" in a template is deprecated and will be removed in a future release. Use Smarty::registerPlugin to explicitly register a custom modifier. | `oui` | aucun |
| mt_rand en modificateur : `{assign var=i value=10\|mt_rand:10}{$i}` | `10` | Using unregistered function "mt_rand" in a template is deprecated and will be removed in a future release. Use Smarty::registerPlugin to explicitly register a custom modifier. | `10` | aucun |
| var_dump en modificateur : `{$s\|@var_dump}` | `string(3) "abc"` | Using unregistered function "var_dump" in a template is deprecated and will be removed in a future release. Use Smarty::registerPlugin to explicitly register a custom modifier. | `string(3) "abc"` | aucun |
| regex_replace (modificateur de Smarty) : `{$s\|regex_replace:"/b/":"X"}` | `aXc` | aucun | `aXc` | aucun |
| portée globale : `{assign var=g value=1 scope="global"}{$g}` | `1` | aucun | `1` | aucun |

## Smarty 4.6.1

| Gabarit | Non enregistrée : sortie | Avis | Enregistrée : sortie | Avis |
|---|---|---|---|---|
| strpos en condition : `{if strpos($s,"b")!==false}oui{/if}` | `oui` | Using unregistered function "strpos" in a template is deprecated and will be removed in a future release. Use Smarty::registerPlugin to explicitly register a custom modifier. | `oui` | aucun |
| preg_match en condition : `{if preg_match("/b/",$s)}oui{/if}` | `oui` | Using unregistered function "preg_match" in a template is deprecated and will be removed in a future release. Use Smarty::registerPlugin to explicitly register a custom modifier. | `oui` | aucun |
| mt_rand en modificateur : `{assign var=i value=10\|mt_rand:10}{$i}` | `10` | Using unregistered function "mt_rand" in a template is deprecated and will be removed in a future release. Use Smarty::registerPlugin to explicitly register a custom modifier. | `10` | aucun |
| var_dump en modificateur : `{$s\|@var_dump}` | `string(3) "abc"` | Using unregistered function "var_dump" in a template is deprecated and will be removed in a future release. Use Smarty::registerPlugin to explicitly register a custom modifier. | `string(3) "abc"` | aucun |
| regex_replace (modificateur de Smarty) : `{$s\|regex_replace:"/b/":"X"}` | `aXc` | aucun | `aXc` | aucun |
| portée globale : `{assign var=g value=1 scope="global"}{$g}` | `1` | aucun | `1` | aucun |

## Smarty 4.6.5

| Gabarit | Non enregistrée : sortie | Avis | Enregistrée : sortie | Avis |
|---|---|---|---|---|
| strpos en condition : `{if strpos($s,"b")!==false}oui{/if}` | `oui` | Using unregistered function "strpos" in a template is deprecated and will be removed in a future release. Use Smarty::registerPlugin to explicitly register a custom modifier. | `oui` | aucun |
| preg_match en condition : `{if preg_match("/b/",$s)}oui{/if}` | `oui` | Using unregistered function "preg_match" in a template is deprecated and will be removed in a future release. Use Smarty::registerPlugin to explicitly register a custom modifier. | `oui` | aucun |
| mt_rand en modificateur : `{assign var=i value=10\|mt_rand:10}{$i}` | `10` | Using unregistered function "mt_rand" in a template is deprecated and will be removed in a future release. Use Smarty::registerPlugin to explicitly register a custom modifier. | `10` | aucun |
| var_dump en modificateur : `{$s\|@var_dump}` | `string(3) "abc"` | Using unregistered function "var_dump" in a template is deprecated and will be removed in a future release. Use Smarty::registerPlugin to explicitly register a custom modifier. | `string(3) "abc"` | aucun |
| regex_replace (modificateur de Smarty) : `{$s\|regex_replace:"/b/":"X"}` | `aXc` | aucun | `aXc` | aucun |
| portée globale : `{assign var=g value=1 scope="global"}{$g}` | `1` | aucun | `1` | aucun |

## Smarty 5.9.5

| Gabarit | Non enregistrée : sortie | Avis | Enregistrée : sortie | Avis |
|---|---|---|---|---|
| strpos en condition : `{if strpos($s,"b")!==false}oui{/if}` | erreur : Syntax error in template "string:{if strpos($s,"b")!==false}oui{/if}" on line 1 "{if strpos($s,"b")!==false}oui{/if}" unknown modifier 'strpos' | aucun | `oui` | aucun |
| preg_match en condition : `{if preg_match("/b/",$s)}oui{/if}` | erreur : Syntax error in template "string:{if preg_match("/b/",$s)}oui{/if}" on line 1 "{if preg_match("/b/",$s)}oui{/if}" unknown modifier 'preg_match' | aucun | `oui` | aucun |
| mt_rand en modificateur : `{assign var=i value=10\|mt_rand:10}{$i}` | erreur : Syntax error in template "string:{assign var=i value=10\|mt_rand:10}{$i}" on line 1 "{assign var=i value=10\|mt_rand:10}{$i}" unknown modifier 'mt_rand' | aucun | `10` | aucun |
| var_dump en modificateur : `{$s\|@var_dump}` | erreur : Syntax error in template "string:{$s\|@var_dump}" on line 1 "{$s\|@var_dump}" unknown modifier 'var_dump' | aucun | `string(3) "abc"` | aucun |
| regex_replace (modificateur de Smarty) : `{$s\|regex_replace:"/b/":"X"}` | `aXc` | aucun | `aXc` | aucun |
| portée globale : `{assign var=g value=1 scope="global"}{$g}` | `1` | aucun | `1` | aucun |

Gabarits qui lèvent un avis sans enregistrement : 4 sous 4.5.7, 4 sous 4.6.1, 4 sous 4.6.5, 0 sous 5.9.5, sur 6. Avec enregistrement : 0. Gabarits refusés (erreur) : 0 sous 4.5.7, 0 sous 4.6.1, 0 sous 4.6.5, 4 sous 5.9.5.
