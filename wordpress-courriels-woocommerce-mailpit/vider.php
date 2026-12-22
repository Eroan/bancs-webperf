<?php
// mu-plugin du banc : vide Mailpit au milieu d'un cas, pour ne compter que la dernière transition.
add_action( 'banc_vider', function () { wp_remote_request( 'http://' . MAILPIT_HOTE . ':8025/api/v1/messages', array( 'method' => 'DELETE' ) ); } );
