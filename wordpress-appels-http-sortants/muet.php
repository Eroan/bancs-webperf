<?php $s = stream_socket_server('tcp://0.0.0.0:80'); $c = []; while (true) { $x = @stream_socket_accept($s, 3600); if ($x) $c[] = $x; }
