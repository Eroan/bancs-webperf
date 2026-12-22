<?php
header("Link: </app.css>; rel=preload; as=style");
if (function_exists("headers_send")) headers_send(103);
usleep(400000);
echo "<!doctype html><title>Lent</title><p>fin</p>";
