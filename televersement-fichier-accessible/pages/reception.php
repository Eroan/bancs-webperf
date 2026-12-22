<?php
// Réception d'un champ pieces[] : le nom et le type annoncés par le navigateur ne sont jamais crus.
const PERMIS  = ['application/pdf' => 'pdf', 'image/jpeg' => 'jpg', 'image/png' => 'png'];
const MAXIMUM = 2 * 1024 * 1024;

function recevoir(array $pieces, string $dossier): array
{
    $bilan = [];
    foreach ($pieces['error'] as $i => $code) {
        if ($code === UPLOAD_ERR_NO_FILE) {
            continue;
        }
        $tmp  = $pieces['tmp_name'][$i];
        $type = $code === UPLOAD_ERR_OK && is_uploaded_file($tmp) ? (new finfo(FILEINFO_MIME_TYPE))->file($tmp) : '';
        if ($code !== UPLOAD_ERR_OK) {
            $bilan[] = ['refus' => $code === UPLOAD_ERR_INI_SIZE || $code === UPLOAD_ERR_FORM_SIZE ? 'trop lourd' : 'envoi interrompu'];
        } elseif (!isset(PERMIS[$type])) {
            $bilan[] = ['refus' => 'format refusé'];
        } elseif (filesize($tmp) > MAXIMUM) {
            $bilan[] = ['refus' => 'trop lourd'];
        } else {
            $nom = bin2hex(random_bytes(16)) . '.' . PERMIS[$type]; // nom tiré au sort, extension déduite du contenu
            $bilan[] = move_uploaded_file($tmp, "$dossier/$nom") ? ['nom' => $nom] : ['refus' => 'écriture impossible'];
        }
    }
    return $bilan;
}
