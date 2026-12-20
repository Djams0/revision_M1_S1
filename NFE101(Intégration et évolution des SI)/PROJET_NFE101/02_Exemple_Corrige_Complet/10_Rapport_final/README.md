# Illustration pédagogique de présentation (pas un rapport de devoir)
**Sujet fictif bibliothèque.** Exemple de contenu factuel à comprendre, pas de rapport généré prêt à remettre ; la fiche interdit la génération du rapport par IA.
| Partie | Ce qu'on expliquerait avec nos preuves |
|---|---|
| Source | 3 CSV synthétiques, 2 genres, 2 éditeurs et 4 livres. Aucun répertoire open data ; cela ne respecte pas cette condition pour le projet officiel. |
| Schéma | Livre référence genre et editeur par deux FK. Dans ce modèle un livre appartient à une catégorie et a un éditeur. |
| Ontologie | Livre est sous-classe de Document. aGenre / publiePar sont des propriétés objet ; pages est numérique. |
| Mapping | IRI /livre/101, /genre/2, /editeur/1 ; target relie les objets, SELECT lit les colonnes. |
| Interrogation | Q1 quatre livres, Q2 associe genre et éditeur, Q3 les deux livres strictement au-dessus de 250, Q4 inférence. Voir sorties du test et limites du moteur. |
| Difficulté à expliquer | Une IRI parent incohérente supprime une jointure ; vérifier le SELECT et la forme des IRI. Ceci est un cas pédagogique, pas la prétention d'une erreur personnelle rencontrée. |
| Annexes | Schema DDL / INSERT et Turtle du dossier ; le rapport officiel est rédigé par l'étudiant. |

Dans ton cas, rédige ton propre texte, insère tes propres captures, mets les données et le parcours de ton projet. [Journal des résultats](../08_Tests_et_validation/README.md).
