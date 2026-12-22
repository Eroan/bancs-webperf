# Résultats

Sorties brutes de `run.sh`.

## versions

```
dealerdirect/phpcodesniffer-composer-installer 1.2.1
php-stubs/wordpress-stubs 7.2.0
phpcompatibility/php-compatibility 10.0.0-alpha2
phpcompatibility/phpcompatibility-paragonie 2.0.0-alpha5
phpcompatibility/phpcompatibility-wp 3.0.0-alpha3
phpstan/extension-installer 1.4.4
phpstan/phpstan 2.4.1
squizlabs/php_codesniffer 3.13.6
szepeviktor/phpstan-wordpress 2.0.5
wp-coding-standards/wpcs 3.4.1
```

## phpcs

```
exemple-banc.php:18:18: error - All output should be run through an escaping function (see the Security sections in the WordPress Developer Handbooks), found 'wp_unslash'. (WordPress.Security.EscapeOutput.OutputNotEscaped)
exemple-banc.php:18:30: warning - Processing form data without nonce verification. (WordPress.Security.NonceVerification.Recommended)
exemple-banc.php:25:93: error - Use placeholders and $wpdb->prepare(); found $cle (WordPress.DB.PreparedSQL.NotPrepared)
exemple-banc.php:30:17: error - Processing form data without nonce verification. (WordPress.Security.NonceVerification.Missing)
exemple-banc.php:31:81: error - Processing form data without nonce verification. (WordPress.Security.NonceVerification.Missing)
exemple-banc.php:48:12: error - The function bcfloor() is not present in PHP version 8.3 or earlier (PHPCompatibility.FunctionUse.NewFunctions.bcfloorFound)
exemple-banc.php:53:31: error - Mismatched text domain. Expected 'exemple-banc' but got 'autre-domaine'. (WordPress.WP.I18n.TextDomainMismatch)
```

## phpstan

```
exemple-banc.php:17:Function exemple_banc_affiche() has no return type specified. [identifier=missingType.return]
exemple-banc.php:23:Function exemple_banc_requete() return type has no value type specified in iterable type array. [identifier=missingType.iterableValue]
exemple-banc.php:29:Function exemple_banc_enregistre() has no return type specified. [identifier=missingType.return]
exemple-banc.php:38:Function exemple_banc_titre_du_contenu not found. [identifier=function.notFound]
exemple-banc.php:43:Cannot access property $post_author on WP_Post|null. [identifier=property.nonObject]
exemple-banc.php:48:Function bcfloor not found. [identifier=function.notFound]
```

## phpstan-niveaux

```
== niveau 0, phpVersion 80100
exemple-banc.php:38:Function exemple_banc_titre_du_contenu not found. [identifier=function.notFound]
exemple-banc.php:48:Function bcfloor not found. [identifier=function.notFound]
== niveau 5, phpVersion 80100
exemple-banc.php:38:Function exemple_banc_titre_du_contenu not found. [identifier=function.notFound]
exemple-banc.php:48:Function bcfloor not found. [identifier=function.notFound]
== niveau 8, phpVersion 80100
exemple-banc.php:17:Function exemple_banc_affiche() has no return type specified. [identifier=missingType.return]
exemple-banc.php:23:Function exemple_banc_requete() return type has no value type specified in iterable type array. [identifier=missingType.iterableValue]
exemple-banc.php:29:Function exemple_banc_enregistre() has no return type specified. [identifier=missingType.return]
exemple-banc.php:38:Function exemple_banc_titre_du_contenu not found. [identifier=function.notFound]
exemple-banc.php:43:Cannot access property $post_author on WP_Post|null. [identifier=property.nonObject]
exemple-banc.php:48:Function bcfloor not found. [identifier=function.notFound]
== niveau 8, phpVersion 80400
exemple-banc.php:17:Function exemple_banc_affiche() has no return type specified. [identifier=missingType.return]
exemple-banc.php:23:Function exemple_banc_requete() return type has no value type specified in iterable type array. [identifier=missingType.iterableValue]
exemple-banc.php:29:Function exemple_banc_enregistre() has no return type specified. [identifier=missingType.return]
exemple-banc.php:38:Function exemple_banc_titre_du_contenu not found. [identifier=function.notFound]
exemple-banc.php:43:Cannot access property $post_author on WP_Post|null. [identifier=property.nonObject]
exemple-banc.php:48:Binary operation "+" between string and 0.0 results in an error. [identifier=binaryOp.invalid]
```

## plugin-check

```
Plugin Check 2.2.0, WordPress 7.2
FILE: exemple-banc.php
line,type,code
18,ERROR,WordPress.Security.EscapeOutput.OutputNotEscaped
18,WARNING,WordPress.Security.NonceVerification.Recommended
18,WARNING,WordPress.Security.ValidatedSanitizedInput.InputNotSanitized
25,WARNING,WordPress.DB.DirectDatabaseQuery.DirectQuery
25,WARNING,WordPress.DB.DirectDatabaseQuery.NoCaching
25,ERROR,PluginCheck.Security.DirectDB.UnescapedDBParameter
25,ERROR,WordPress.DB.PreparedSQL.NotPrepared
30,WARNING,WordPress.Security.NonceVerification.Missing
31,WARNING,WordPress.Security.NonceVerification.Missing
53,ERROR,WordPress.WP.I18n.TextDomainMismatch


FILE: readme.txt
line,type,code
0,ERROR,no_plugin_readme


```
