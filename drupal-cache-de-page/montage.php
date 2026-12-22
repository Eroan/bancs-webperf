<?php
// Type de contenu « article » avec une image (absent du profil standard en 11.5 et 12), affichage aux réglages par défaut.
use Drupal\Core\Entity\Entity\EntityViewDisplay;
use Drupal\field\Entity\FieldConfig;
use Drupal\field\Entity\FieldStorageConfig;
use Drupal\file\Entity\File;
use Drupal\node\Entity\Node;
use Drupal\node\Entity\NodeType;

if (!NodeType::load('article')) {
  NodeType::create(['type' => 'article', 'name' => 'Article'])->save();
}
if (!FieldStorageConfig::loadByName('node', 'field_image')) {
  FieldStorageConfig::create(['field_name' => 'field_image', 'entity_type' => 'node', 'type' => 'image'])->save();
}
if (!FieldConfig::loadByName('node', 'article', 'field_image')) {
  FieldConfig::create(['field_name' => 'field_image', 'entity_type' => 'node', 'bundle' => 'article', 'label' => 'Image'])->save();
}
$d = EntityViewDisplay::load('node.article.default') ?: EntityViewDisplay::create(['targetEntityType' => 'node', 'bundle' => 'article', 'mode' => 'default', 'status' => TRUE]);
$d->setComponent('field_image', ['type' => 'image', 'label' => 'hidden'])->save();
$i = imagecreatetruecolor(800, 600);
@mkdir('public://', 0775, TRUE);
imagejpeg($i, \Drupal::service('file_system')->realpath('public://') . '/essai.jpg');
$f = File::create(['uri' => 'public://essai.jpg', 'status' => 1]);
$f->save();
$n = Node::create(['type' => 'article', 'title' => 'Titre d origine', 'status' => 1, 'promote' => 1, 'field_image' => ['target_id' => $f->id(), 'alt' => 'essai']]);
$n->save();
echo "\n" . $n->id() . "\n";
