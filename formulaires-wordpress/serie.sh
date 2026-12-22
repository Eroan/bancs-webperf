#!/bin/bash
# bash serie.sh <extension> : installe, crée le formulaire, mesure, désinstalle ; écrit brut/<extension>.jsonl
set -u; cd "$(dirname "$0")"; S=$1; O=http://127.0.0.1:${PORT:-8391}; J=brut/$S.jsonl; w() { bash run.sh wp "$@" 2>/dev/null; }
w plugin install $S --activate | tail -1; curl -s -o /dev/null "$O/wp-admin/admin-ajax.php?action=banc"; curl -s -o /dev/null $O/
CC=$(w eval-file /b/creer-formulaire.php $S); echo "$S $(w plugin get $S --field=version) : $CC"
w eval 'wp_update_post(["ID"=>get_page_by_path("contact")->ID,"post_content"=>wp_slash($argv[0] ?? "")]);' >/dev/null
w post update $(w post list --post_type=page --name=contact --field=ID) --post_content="$CC" >/dev/null
ENT='global $wpdb; $n=[]; foreach(["fluentform_submissions","frm_items","frmt_form_entry","srfm_entries","wpforms_entries","nf3_submissions"] as $t){ if($wpdb->get_var("SHOW TABLES LIKE \"{$wpdb->prefix}$t\"")) $n[]="$t=".$wpdb->get_var("SELECT COUNT(*) FROM {$wpdb->prefix}$t"); } $n[]="nf_sub=".$wpdb->get_var("SELECT COUNT(*) FROM $wpdb->posts WHERE post_type=\"nf_sub\""); echo implode(" ",$n)." mails=".(int)get_option("banc_mails");'
echo "{\"ext\":\"$S\",\"version\":\"$(w plugin get $S --field=version)\",\"wordpress\":\"$(w core version)\",\"code\":$(printf '%s' "$CC" | python3 -c 'import json,sys;print(json.dumps(sys.stdin.read()))')}" > $J
for i in 1 2 3; do node banc.mjs $O $S poids >> $J; done
L="normal jeton-perime courriel-refuse rest-bloque ajax-bloque sans-js"; [ $S = formidable ] && L="$L normal-ajax"
for c in ${CAS:-$L}; do
  for o in banc_nonce_life banc_mail banc_bloque; do w option delete $o >/dev/null; done
  case $c in jeton-perime) w option update banc_nonce_life 4;; courriel-refuse) w option update banc_mail refus;; rest-bloque) w option update banc_bloque rest;; ajax-bloque) w option update banc_bloque ajax;; esac >/dev/null
  [ $c = normal-ajax ] && w eval 'global $wpdb; foreach($wpdb->get_results("SELECT id,options FROM {$wpdb->prefix}frm_forms") as $f){$o=maybe_unserialize($f->options);$o["ajax_submit"]=1;$wpdb->update("{$wpdb->prefix}frm_forms",["options"=>serialize($o)],["id"=>$f->id]);} wp_cache_flush(); FrmForm::clear_form_cache();' >/dev/null
  A=$(w eval "$ENT"); R=$(node banc.mjs $O $S envoi $c); w option delete banc_bloque >/dev/null; B=$(w eval "$ENT")
  python3 - "$R" "$A" "$B" <<'PY' | tee -a $J | cut -c1-900
import json,sys
d=json.loads(sys.argv[1]); d["avant"]=sys.argv[2]; d["apres"]=sys.argv[3]; print(json.dumps(d,ensure_ascii=False))
PY
done
for o in banc_nonce_life banc_mail banc_bloque; do w option delete $o >/dev/null; done
w plugin deactivate $S >/dev/null; w plugin delete $S >/dev/null
