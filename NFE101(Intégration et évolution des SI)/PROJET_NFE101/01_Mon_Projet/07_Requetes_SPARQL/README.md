# 7. Écrire MES trois requêtes SPARQL

Source du cours : [Moodle](https://par.moodle.lecnam.net/mod/resource/view.php?id=997028). [Correction analogue](../../02_Exemple_Corrige_Complet/07_Requetes_SPARQL/README.md).
**Travaille dans ce dossier.** Les exemples illustrent la méthode, pas la solution de ton projet.


Dans Protégé → Ontop SPARQL → nouvelle requête. Chaque fichier .rq est un guide indépendant à compléter. Colle une requête à la fois, Run query. Avant l'exécution, prédis le résultat ; compare à SQL. Ne mélange pas le préfixe des individus et celui des classes.
- [01_instances.rq](01_instances.rq) : lister les instances d'une classe.
- [02_jointure.rq](02_jointure.rq) : même variable pour relier deux motifs, objet IRI.
- [03_filtre.rq](03_filtre.rq) : FILTER avec le type correct ou condition littérale/IRI.
La professeure utilise SELECT et motifs du graphe, pas une jointure SQL écrite en SPARQL. Ontop calcule le SQL. Une requête vide n'est pas automatiquement fausse : vérifie que des lignes satisfont la condition.
Conserve les captures avec requête et résultats et indique les lignes de vérification SQL dans ton journal.


## Point de contrôle
- [ ] 3 requêtes personnelles exécutées dans Ontop.
- [ ] Une jointure implicite et un filtre/condition réel.
- [ ] Comparaison SQL pour chaque.

**Suite :** [étape suivante](../08_Tests_et_validation/README.md).
