<?php // pages du banc
$b = '<!-- wp:paragraph --><p>Témoin</p><!-- /wp:paragraph -->' . "\n";
$avec = $b . '<!-- wp:banc/dynamique {"texte":"un"} /-->' . "\n" . '<!-- wp:banc/php-seul {"titre":"deux"} /-->' . "\n"
    . '<!-- wp:acf/carte {"name":"acf/carte","data":{"texte":"trois","_texte":"field_banc_texte"},"mode":"preview"} /-->';
$v1 = $b . '<!-- wp:generateblocks/container {"uniqueId":"aaaa1111","isDynamic":true,"blockVersion":4,"backgroundColor":"#abcdef"} -->' . "\n"
    . '<!-- wp:generateblocks/headline {"uniqueId":"bbbb2222","blockVersion":3,"textColor":"#123456"} -->' . "\n"
    . '<h2 class="gb-headline gb-headline-bbbb2222 gb-headline-text">TITREV1</h2>' . "\n" . '<!-- /wp:generateblocks/headline -->' . "\n" . '<!-- /wp:generateblocks/container -->';
$g = fn($i, $l, $titre) => '<!-- wp:generateblocks/container {"uniqueId":"' . $i . '","isDynamic":true,"blockVersion":4,"isGrid":true,"gridId":"cccc3333","sizing":{"width":"' . $l . '%","widthMobile":"100%"},"spacing":{"paddingTop":"31px","paddingTopMobile":"11px"}} -->' . "\n"
    . '<!-- wp:generateblocks/headline {"uniqueId":"h' . $i . '","element":"h3","blockVersion":3,"typography":{"fontSize":"33px","fontSizeMobile":"21px"}} -->' . "\n" . '<h3 class="gb-headline gb-headline-h' . $i . ' gb-headline-text">' . $titre . '</h3>' . "\n" . '<!-- /wp:generateblocks/headline --><!-- /wp:generateblocks/container -->';
$grille = $b . '<!-- wp:generateblocks/grid {"uniqueId":"cccc3333","columns":2,"horizontalGap":30,"verticalGap":20,"isDynamic":true,"blockVersion":3} -->' . "\n" . $g('dddd4444', '60', 'GRILLE un') . "\n" . $g('eeee5555', '40', 'GRILLE deux') . "\n" . '<!-- /wp:generateblocks/grid -->' . "\n"
    . '<!-- wp:generateblocks/button {"uniqueId":"ffff6666","hasUrl":true,"blockVersion":4,"backgroundColor":"#0a0b0c","backgroundColorHover":"#0d0e0f","textColor":"#ffffff"} -->' . "\n" . '<a class="gb-button gb-button-ffff6666 gb-button-text" href="https://example.com/">BOUTONV1</a>' . "\n" . '<!-- /wp:generateblocks/button -->' . "\n"
    . '<!-- wp:generateblocks/container {"uniqueId":"aabb7777","isDynamic":true,"blockVersion":4,"useInnerContainer":true,"backgroundColor":"#fafbfc"} --><!-- wp:paragraph --><p>INTERIEUR</p><!-- /wp:paragraph --><!-- /wp:generateblocks/container -->';
foreach (['blocs-v1-grille' => $grille, 'sans-bloc' => $b, 'avec-blocs' => $avec, 'blocs-v1' => $v1] as $s => $c) {
    echo $s, ' ', wp_insert_post(wp_slash(['post_type' => 'page', 'post_status' => 'publish', 'post_title' => $s, 'post_name' => $s, 'post_content' => $c])), "\n";
}
