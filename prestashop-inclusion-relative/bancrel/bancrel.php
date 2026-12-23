<?php
// Module de banc : quatre rendus d'un même gabarit principal, qui inclut un partiel par chemin relatif ou par le préfixe « module: ».
if (!defined('_PS_VERSION_')) { exit; }
class Bancrel extends Module
{
    public function __construct()
    {
        $this->name = 'bancrel'; $this->version = '1.0.0'; $this->author = 'banc'; $this->tab = 'front_office_features';
        parent::__construct();
        $this->displayName = 'Banc inclusion relative'; $this->description = 'Banc'; $this->ps_versions_compliancy = ['min' => '8.0.0', 'max' => _PS_VERSION_];
    }
    public function install() { return parent::install() && $this->registerHook('displayHome'); }
    public function hookDisplayHome($params)
    {
        $o = '';
        foreach (['relatif', 'prefixe'] as $inclusion) {
            foreach (['display', 'fetch'] as $appel) {
                try {
                    $r = $appel === 'display' ? $this->display(__FILE__, "views/templates/hook/$inclusion.tpl") : $this->fetch("module:bancrel/views/templates/hook/$inclusion.tpl");
                } catch (\Throwable $e) { $r = 'ERREUR ' . get_class($e) . ' ' . str_replace(_PS_ROOT_DIR_, '', $e->getMessage()); }
                $o .= "\n[[BANC $inclusion $appel : " . trim(preg_replace('/\s+/', ' ', strip_tags($r))) . " ]]\n";
            }
        }
        return $o;
    }
}
