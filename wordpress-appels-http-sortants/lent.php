<?php ignore_user_abort(true); usleep((int) ($_GET['ms'] ?? 3000) * 1000); file_put_contents('/tmp/finis', "1\n", FILE_APPEND); echo '{"ok":true}';
