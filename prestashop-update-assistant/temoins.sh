#!/bin/bash
# À lancer dans le conteneur : pose les témoins (argument « pose ») ou dit leur état.
cd /var/www/html
if [ "${1:-}" = pose ]; then
  mkdir -p override/classes themes/bancenfant/config themes/bancenfant/templates modules/bancmaison
  printf '<?php\nclass Product extends ProductCore\n{\n    public const BANC_TEMOIN = 1;\n}\n' > override/classes/Product.php
  echo '{* BANC-TEMOIN *}' >> themes/classic/templates/index.tpl
  echo '{* BANC-TEMOIN *}' >> modules/ps_banner/ps_banner.tpl
  printf 'parent: classic\nname: bancenfant\ndisplay_name: bancenfant\nversion: 1.0.0\nassets:\n  use_parent_assets: true\n' > themes/bancenfant/config/theme.yml
  echo '{* BANC-TEMOIN *}' > themes/bancenfant/templates/index.tpl
  cat > modules/bancmaison/bancmaison.php <<'P'
<?php
class BancMaison extends Module
{
    public function __construct()
    {
        $this->name = 'bancmaison';
        $this->version = '1.0.0';
        $this->author = 'banc';
        parent::__construct();
        $this->displayName = 'Banc maison';
        $this->description = 'Module témoin';
    }
}
P
  chown -R www-data override themes/bancenfant modules/bancmaison
  su -s /bin/bash www-data -c 'php bin/console prestashop:module install bancmaison --no-ansi' | tail -2
  exit
fi
e(){ if grep -qs BANC "$2"; then echo "  $1 : gardé"; else echo "  $1 : perdu"; fi; }
e "surcharge override/classes/Product.php" override/classes/Product.php
e "retouche dans themes/classic" themes/classic/templates/index.tpl
e "retouche dans modules/ps_banner" modules/ps_banner/ps_banner.tpl
e "thème à part themes/bancenfant" themes/bancenfant/templates/index.tpl
if [ -f modules/bancmaison/bancmaison.php ]; then echo "  module maison, fichiers : gardés"; else echo "  module maison, fichiers : perdus"; fi
