<?php
global $wpdb, $nom; wp_delete_post(1,true); wp_delete_post(2,true); wp_delete_post(3,true);
$c = wp_insert_term('Alpinisme','category')['term_id'];
$b = fn($t)=>"<!-- wp:paragraph -->\n<p>$t</p>\n<!-- /wp:paragraph -->";
$n = [
 'resa'=>['Réservation en ligne',$b('Texte neutre.')], 'partie'=>['Une partie de carte',$b('Texte neutre.')],
 'singulier'=>['Titre neutre',$b('Une formation certifiante.')], 'champ'=>['Fiche technique',$b('Texte neutre.')],
 'cat'=>['Sortie du mois',$b('Texte neutre.')], 'deux'=>['Audit',$b('Audit de performance.')], 'contenu'=>['Autre',$b('Un audit ancien.')],
];
$id=[]; foreach($n as $k=>$v) $id[$k]=wp_insert_post(['post_title'=>$v[0],'post_content'=>$v[1],'post_status'=>'publish','post_category'=>$k==='cat'?[$c]:[]]);
update_post_meta($id['champ'],'reference_piece','XK4471');
$nom=array_flip($id);
function cherche($s,$arg=[]){ global $nom; $q=new WP_Query(['s'=>$s,'post_type'=>'post','posts_per_page'=>-1,'fields'=>'ids']+$arg); if(function_exists('relevanssi_do_query')&&!empty($GLOBALS['rlv'])){ $q->query_vars['posts_per_page']=-1; relevanssi_do_query($q); } $r=[]; foreach($q->posts as $p){$p=is_object($p)?$p->ID:(int)$p; $r[]=$nom[$p]??"#$p";} return $r?implode(',',$r):'rien'; }
$cas=['reservation','art','formations','formation','XK4471','alpinisme','audit performance','"audit de performance"','performence','paragraph'];
foreach($cas as $s) echo 'natif[',$s,']=',cherche($s),"\n";
add_filter('post_search_columns',$f=fn()=>['post_title']); echo 'natif_titre[paragraph]=',cherche('paragraph'),"\n"; echo 'natif_titre[audit]=',cherche('audit'),"\n"; remove_filter('post_search_columns',$f);
echo 'natif_argument[paragraph]=',cherche('paragraph',['search_columns'=>['post_title']]),"\n";
$q=new WP_Query(['s'=>'audit performance','post_type'=>'post']); echo 'sql=',preg_replace('/\s+/',' ',$wpdb->remove_placeholder_escape($q->request)),"\n";
// volume
mt_srand(7); $voc=[]; $syl=['ba','ce','di','fo','gu','la','me','ni','po','ru','sa','te','vi','zo','cha','pre','tri','mon','ver','lin'];
while(count($voc)<3000){ $m=''; for($i=0,$k=mt_rand(2,4);$i<$k;$i++)$m.=$syl[mt_rand(0,19)]; $voc[$m]=1; } $voc=array_keys($voc);
function mesure($voc){ global $wpdb; mt_srand(11); $t=[]; $r=0; for($i=0;$i<33;$i++){ $m=$voc[mt_rand(0,2999)]; $a=hrtime(true); $q=new WP_Query(['s'=>$m,'post_type'=>'post','posts_per_page'=>10]); if(!empty($GLOBALS['rlv'])) relevanssi_do_query($q); $d=(hrtime(true)-$a)/1e6; if($i>=3){$t[]=$d; $r+=$q->found_posts;} } sort($t); return sprintf('%.1f;%.1f;%.1f;%d',$t[14]/2+$t[15]/2,$t[0],$t[29],$r); }
$fait=0; foreach([1000,5000,20000] as $cible){ while($fait<$cible){ $v=[]; for($j=0;$j<250;$j++){ $mots=[]; for($i=0;$i<300;$i++)$mots[]=$voc[mt_rand(0,2999)]; $t=implode(' ',array_slice($mots,0,6)); $v[]=$wpdb->prepare("(1,'2026-01-01','2026-01-01',%s,%s,'','publish',%s,'post','','','','2026-01-01','2026-01-01')",$b(implode(' ',$mots)),$t,"a-$fait-$j"); } $wpdb->query("insert into $wpdb->posts (post_author,post_date,post_date_gmt,post_content,post_title,post_excerpt,post_status,post_name,post_type,to_ping,pinged,post_content_filtered,post_modified,post_modified_gmt) values ".implode(',',$v)); $fait+=250; }
 $wpdb->query("analyze table $wpdb->posts"); wp_cache_flush(); echo "duree_native_$cible=",mesure($voc),"\n"; }
echo 'articles_en_base=',$wpdb->get_var("select count(*) from $wpdb->posts where post_type='post' and post_status='publish'"),"\n";
// Relevanssi
activate_plugin('relevanssi/relevanssi.php'); 
if(function_exists('relevanssi_install')) relevanssi_install();
update_option('relevanssi_index_fields','reference_piece'); update_option('relevanssi_index_taxonomies_list',['category']); update_option('relevanssi_index_post_types',['post']); update_option('relevanssi_fuzzy','never');
$a=hrtime(true); relevanssi_build_index(false,false,null,false); echo 'indexation_s=',round((hrtime(true)-$a)/1e9),"\n";
$tb=$wpdb->prefix.'relevanssi'; $wpdb->query("analyze table $tb");
echo 'lignes_index=',$wpdb->get_var("select count(*) from $tb"),"\n";
foreach([$wpdb->posts=>'posts',$tb=>'index'] as $t=>$n2) echo "taille_mo_$n2=",$wpdb->get_var("select round((data_length+index_length)/1048576) from information_schema.tables where table_schema='wp' and table_name='$t'"),"\n";
$GLOBALS['rlv']=1; foreach($cas as $s) echo 'relevanssi[',$s,']=',cherche($s),"\n";
update_option('relevanssi_fuzzy','always'); foreach(['formations','formation','art'] as $s) echo 'relevanssi_partiel[',$s,']=',substr(cherche($s),0,80),"\n"; update_option('relevanssi_fuzzy','never');
echo 'operateur_defaut=',get_option('relevanssi_implicit_operator'),"\n";
echo 'duree_relevanssi_20000=',mesure($voc),"\nFIN=1\n";
