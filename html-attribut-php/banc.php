<?php
// Usage : php banc.php <dossier html-api de WordPress> <itérations>. Une ligne JSON par méthode, puis les cas de prise en charge.
error_reporting(E_ALL);
$d = $argv[1];
$n = (int) ($argv[2] ?? 200);
// Fonctions de WordPress que l'API HTML appelle, réduites à ce que le banc exerce.
function __($t) { return $t; }
function _doing_it_wrong($f, $m, $v) { throw new RuntimeException("$f : $m"); }
function wp_trigger_error($f, $m, $n = 0) { throw new RuntimeException("$f : $m"); }
function esc_attr($t) { return htmlspecialchars($t, ENT_QUOTES, 'UTF-8', false); }
function esc_url($t) { return $t; }
function wp_kses_uri_attributes() { return ['href', 'src']; }
foreach (['compat-utf8.php', 'utf8.php', 'class-wp-token-map.php', 'html5-named-character-references.php', 'class-wp-html-attribute-token.php', 'class-wp-html-span.php', 'class-wp-html-doctype-info.php',
          'class-wp-html-text-replacement.php', 'class-wp-html-decoder.php', 'class-wp-html-tag-processor.php', 'class-wp-html-unsupported-exception.php',
          'class-wp-html-active-formatting-elements.php', 'class-wp-html-open-elements.php', 'class-wp-html-token.php', 'class-wp-html-stack-event.php',
          'class-wp-html-processor-state.php', 'class-wp-html-processor.php'] as $f) { require_once "$d/$f"; }

$para = "<!-- wp:paragraph -->\n<p>L'été dernier, la façade a été rénovée : les fenêtres, déjà âgées, ont été remplacées par un modèle plus étanche. Résultat : 30 % d'énergie économisée, <strong>à température égale</strong>, et un intérieur où l'on n'entend plus la rue.</p>\n<!-- /wp:paragraph -->\n\n";
$img = "<!-- wp:image {\"id\":12} -->\n<figure class=\"wp-block-image\"><a href=\"/galerie/?a=1&amp;b=2\"><img src=\"/facade.jpg\" alt=\"Façade rénovée\" width=\"800\" height=\"600\"></a><figcaption>La façade, côté cour</figcaption></figure>\n<!-- /wp:image -->\n\n";
$html = $para . $img . str_repeat($para, 90);
$attendu = str_replace('<img src=', '<img fetchpriority="high" src=', $html);

$methodes = [
    'DOMDocument, options par défaut' => function ($h) {
        $x = new DOMDocument();
        @$x->loadHTML(mb_encode_numericentity($h, [0x80, 0x10FFFF, 0, 0x1FFFFF], 'UTF-8'));
        $x->getElementsByTagName('img')->item(0)->setAttribute('fetchpriority', 'high');
        return $x->saveHTML();
    },
    'DOMDocument, sans DOCTYPE ni html' => function ($h) {
        $x = new DOMDocument();
        @$x->loadHTML('<?xml encoding="UTF-8"><div>' . $h . '</div>', LIBXML_HTML_NOIMPLIED | LIBXML_HTML_NODEFDTD);
        $x->getElementsByTagName('img')->item(0)->setAttribute('fetchpriority', 'high');
        return $x->saveHTML();
    },
    'Dom\HTMLDocument (PHP 8.4)' => function ($h) {
        $x = Dom\HTMLDocument::createFromString('<!DOCTYPE html><body>' . $h, LIBXML_NOERROR, 'UTF-8');
        $x->querySelector('img')->setAttribute('fetchpriority', 'high');
        return $x->body->innerHTML;
    },
    'WP_HTML_Tag_Processor' => function ($h) {
        $p = new WP_HTML_Tag_Processor($h);
        if ($p->next_tag('img')) { $p->set_attribute('fetchpriority', 'high'); }
        return $p->get_updated_html();
    },
    'WP_HTML_Processor' => function ($h) {
        $p = WP_HTML_Processor::create_fragment($h);
        if ($p->next_tag(['breadcrumbs' => ['FIGURE', 'A', 'IMG']])) { $p->set_attribute('fetchpriority', 'high'); }
        return $p->get_updated_html();
    },
];
$temps = [];
for ($passe = 0; $passe < 5; $passe++) {
    foreach ($methodes as $nom => $f) {
        $t = hrtime(true);
        for ($i = 0; $i < $n; $i++) { $r = $f($html); }
        $temps[$nom][] = (hrtime(true) - $t) / $n / 1e6;
    }
}
foreach ($methodes as $nom => $f) {
    $r = $f($html);
    sort($temps[$nom]);
    echo json_encode(['type' => 'methode', 'nom' => $nom, 'ms' => $temps[$nom], 'octets' => strlen($r), 'entree' => strlen($html),
        'identique_hors_attribut' => $r === $attendu, 'doctype' => stripos($r, '<!doctype') !== false, 'body' => stripos($r, '<body') !== false,
        'accents' => str_contains($r, 'été'), 'entites' => preg_match_all('/&(eacute|#\d+|agrave|ccedil);/', $r), 'legende' => str_contains($r, 'figcaption'),
        'attribut' => str_contains($r, 'fetchpriority="high"')], JSON_UNESCAPED_UNICODE), "\n";
}
// Ce que WP_HTML_Processor traverse, et ce qui l'arrête.
foreach ([
    'image dans une cellule de tableau' => '<table><tbody><tr><td><img src="a.jpg"></td></tr></tbody></table>',
    'image après un tableau' => '<table><tr><td>x</td></tr></table><p><img src="a.jpg"></p>',
    'image après un SVG en ligne' => '<svg viewBox="0 0 1 1"><path d="M0 0"/></svg><p><img src="a.jpg"></p>',
    'image après une vidéo et un iframe' => '<video src="a.mp4"></video><iframe src="/x"></iframe><img src="a.jpg">',
    'image après un div mal placé dans un tableau' => '<table><div>x</div><tr><td>y</td></tr></table><img src="a.jpg">',
    'image après des balises de mise en forme croisées' => '<p><b><i>x</b>y</i></p><img src="a.jpg">',
    'image après un formulaire à liste' => '<form><select><option>1</select></form><img src="a.jpg">',
] as $nom => $h) {
    foreach (['WP_HTML_Tag_Processor', 'WP_HTML_Processor'] as $c) {
        $p = 'WP_HTML_Processor' === $c ? WP_HTML_Processor::create_fragment($h) : new $c($h);
        $ok = $p->next_tag('img');
        $e = 'WP_HTML_Processor' === $c ? $p->get_last_error() : null;
        $x = 'WP_HTML_Processor' === $c ? $p->get_unsupported_exception() : null;
        echo json_encode(['type' => 'cas', 'nom' => $nom, 'html' => $h, 'classe' => $c, 'trouve' => $ok, 'erreur' => $e, 'motif' => $x ? $x->getMessage() : null], JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES), "\n";
    }
}
// Texte d'un élément : set_modifiable_text() (6.7).
$p = new WP_HTML_Tag_Processor('<p>Ancien <b>titre</b></p>');
$p->next_tag('b'); $p->next_token();
$ok = $p->set_modifiable_text('5 < 6 & "été"');
echo json_encode(['type' => 'texte', 'ok' => $ok, 'sortie' => $p->get_updated_html()], JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES), "\n";
echo json_encode(['type' => 'meta', 'php' => PHP_VERSION, 'libxml' => LIBXML_DOTTED_VERSION, 'iterations' => $n]), "\n";
