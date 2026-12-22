<?php // wp --user=1 eval-file : sauvegarde Duplicator complète au format DupArchive, par l'interface publiée aux extensions.
$g = \Duplicator\Models\GlobalEntity::getInstance(); $g->setBuildMode(\Duplicator\Package\Archive\PackageArchive::BUILD_MODE_DUP_ARCHIVE);
$s = new \Duplicator\Package\BackupRequestService(); $id = $s->request('banc', 'essai');
if (is_wp_error($id)) { exit('ÉCHEC ' . $id->get_error_message() . "\n"); }
for ($i = 0; $i < 120; $i++) { \Duplicator\Package\Runner::process(); $e = $s->getStatus($id); if (in_array($e['status'] ?? '', ['complete', 'failed', 'cancelled'], true)) { break; } sleep(1); wp_cache_flush(); }
echo 'ÉTAT ', wp_json_encode(array_intersect_key((array) $e, array_flip(['status', 'name', 'size', 'is_full_backup', 'exclusions', 'warnings', 'failure'])), JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES), "\n";
