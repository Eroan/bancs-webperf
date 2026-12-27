<?php
// override/classes/Connection.php : PrestaShop 8.x et 9.0 à 9.2, à retirer en 9.3
class Connection extends ConnectionCore
{
    public static function isBot($userAgent = null)
    {
        $agent = $userAgent ?? ($_SERVER['HTTP_USER_AGENT'] ?? '');
        if (preg_match('/HTC[ _]Desire|motorola|MMWEBSDK/i', $agent) && !preg_match('/bot|crawl|spider|https?:/i', $agent)) {
            return false;
        }

        return parent::isBot($userAgent);
    }
}
