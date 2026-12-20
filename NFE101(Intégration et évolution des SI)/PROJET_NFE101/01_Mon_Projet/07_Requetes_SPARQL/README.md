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

## Manipulation et lecture du résultat
Dans Protégé : Reasoner → Ontop ; Reasoner → Start reasoner (pas HermiT). Window → Tabs → Ontop SPARQL. Query Manager → ajouter une requête et la nommer, sélectionner ; coller le contenu personnel d'un fichier .rq (les commentaires # sont acceptés), cliquer Run. [Documentation Ontop](https://ontop-vkg.org/tutorial/basic/university-1.html) indique qu'un clic droit dans l'éditeur de requête permet de voir le SQL généré selon version.
- Une variable commence par ? ; le même nom dans deux motifs impose la même ressource. Un SELECT avec ?film ne donne pas une colonne SQL directement ; il traverse les triplets virtuels.
- Exercice fictif bibliothèque : `?livre ex:aTheme ?theme . ?theme ex:nom ?nom .` : ?theme est commun. Un SQL JOIN utilise les FK et ON ; SPARQL utilise les IRI identiques.
- Test par étapes : d'abord liste une classe ; ensuite une propriété ; puis relie deux motifs. Pour un filtre numérique, assure-toi que la donnée est typée xsd:integer (pas une chaîne). Pour filtrer un texte, utiliser des guillemets. N'invente pas de score ou d'information absente.
- Chaque fois : note la question, écris une prédiction (combien/quel cas), exécute SQL de comparaison, compare ensembles de résultats (ordre libre sans ORDER BY, DISTINCT si voulu). Conserve uniquement une preuve réelle dans ton journal. Si résultat vide, enlève un motif/filtre à la fois pour localiser ; vérifie le Reasoner, IRI et datatype.
**Question** : pour une requête de relation N-N, pourquoi le résultat peut-il avoir plusieurs lignes pour un anime ? Pourquoi un filtre sur string n'est-il pas un filtre numérique ?
**Suite :** [contrôles](../08_Tests_et_validation/README.md).
