// Contenu de banc : un document Markdown d'environ 6 Ko et une liste de 500 articles.
const para = "Le rendu côté serveur produit le HTML avant l'envoi ; le navigateur n'a plus qu'à l'afficher. ";
export const markdown = Array.from({ length: 12 }, (_, i) =>
  `## Section ${i + 1}\n\n${para.repeat(4)}\n\n- point **${i}a** avec \`code\`\n- point *${i}b* et [lien](https://exemple.com/${i})\n`
).join("\n");
export type Article = { id: number; titre: string; resume: string };
export const articles: Article[] = Array.from({ length: 500 }, (_, i) => ({
  id: i,
  titre: `Article numéro ${i} avec un titre de longueur moyenne`,
  resume: "Résumé ".repeat(20),
}));
