# Requêtes de l'exercice
Onglet Ontop SPARQL → coller UNE requête et Run. Pour comprendre, lis WHERE d'abord, ensuite SELECT. Compare au fichier [controle.sql](../03_Base_de_donnees/controle.sql).
1. [Instances](01_instances.rq) : 4 livres avec leur titre.
2. [Jointure](02_jointure.rq) : 4 résultats, chaque livre avec genre et éditeur. Une variable partagée impose l'identité de ressource ; les deux relations sont suivies.
3. [Filtre](03_filtre.rq) : 2 résultats pour pages > 250 ; la ligne 104 égale 250 et est exclue.
4. [Inférence](04_inference.rq) : 4 Documents ; facultatif, justifié par Livre sous-classe de Document.
Change toi-même le seuil à 250 inclus ; vérifie que 104 s'ajoute. Note comment SQL et SPARQL expriment la même intention sans écrire les mêmes jointures.
