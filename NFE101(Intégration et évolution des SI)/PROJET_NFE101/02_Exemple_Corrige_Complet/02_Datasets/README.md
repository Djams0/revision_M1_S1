# Données de démonstration
CSV UTF-8 synthétiques, réalisés pour ce tutoriel : aucune personne réelle ni données privées. Les fichiers sources sont inchangés ; les INSERT de l'étape SQL reproduisent ces mêmes valeurs. Une table Genre, une Editeur et une Livre. Le livre 101 a le genre 2 et l'éditeur 1 ; vérifier la cohérence dans les CSV.
- [genre.csv](genre.csv) — deux lignes, id et nom (clé primaire id).
- [editeur.csv](editeur.csv) — deux lignes, id et nom (clé primaire id).
- [livre.csv](livre.csv) — quatre lignes, id, titre, pages, genre_id et editeur_id.
Pas de nettoyage ni de rejet ici. Le script SQL importe les parents d'abord, puis les livres. Réutilisation pédagogique autorisée ; jeu fictif, ne pas présenter comme open data.

## Atelier complémentaire
- [JSON → CSV, exercice de liaison fictif](JSON_vers_CSV/README.md) : normaliser une liste en trois petites tables.
- [Vraie source ouverte](Source_ouverte.md) : lire provenance et contrôler relations dans des CSV réels. Ni l'un ni l'autre n'est ton projet évalué.
