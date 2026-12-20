# Ontologie OWL
Ouvre [ontologie.ttl](ontologie.ttl) avec Protégé. Classes = concepts, propriétés objet = lien à deux concepts, données = valeurs.
| Élément | SQL | sens |
|---|---|---|
| Livre | livre.id | un livre |
| Genre | genre.id | catégorie |
| Editeur | editeur.id | éditeur |
| titre | livre.titre | littéral string |
| nomGenre / nomEditeur | genre.nom / editeur.nom | littéral string |
| pages | livre.pages | littéral integer |
| aGenre | livre.genre_id → genre.id | IRI genre |
| publiePar | livre.editeur_id → editeur.id | IRI éditeur |
| Document | super-classe Livre | inférence Livre ⊆ Document |

Dans Classes, observe Livre sous Document. Dans Object properties, observe les domaines/portées. Dans Data properties, les types XSD. Dans Ontop, les individus ne sont pas stockés dans le fichier de TBox : le moteur les expose via mappings. Si une requête demande les Documents, les Livres satisfont la sous-classe (test facultatif Q4).
