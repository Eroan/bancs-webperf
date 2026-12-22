#!/bin/bash
# Toute la série : images (Drupal + Drush), puis les deux bancs. Retire les images à la fin.
cd "$(dirname "$0")"
bash prepare.sh 11.5.1-php8.4-apache '^13.8' 11
bash prepare.sh 12.0.1-php8.5-apache '^13.8' 12-drush13
bash prepare.sh 12.0.1-php8.5-apache '15.0.0-rc1' 12-drush15-seul
bash prepare.sh 12.0.1-php8.5-apache '15.0.0-rc1' 12 'chi-teck/drupal-code-generator:4.x-dev'
bash banc.sh 11; docker image inspect edl-cms-frameworks-drupal:12 >/dev/null 2>&1 && bash banc-dr.sh 12
bash complement.sh
for i in 11 12 12-drush13 12-drush15-seul; do docker rmi edl-cms-frameworks-drupal:$i >/dev/null 2>&1; done
echo "### SERIE FINIE"
