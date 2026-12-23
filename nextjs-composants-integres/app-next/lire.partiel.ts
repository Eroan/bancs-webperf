export async function lire(id: string) {
  "use cache";
  return { nom: `Produit ${id}`, texte: `marque-contenu-${id} `.repeat(60) };
}
