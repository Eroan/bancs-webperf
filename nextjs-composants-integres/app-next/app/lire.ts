export async function lire(id: string) {
  return { nom: `Produit ${id}`, texte: `marque-contenu-${id} `.repeat(60) };
}
