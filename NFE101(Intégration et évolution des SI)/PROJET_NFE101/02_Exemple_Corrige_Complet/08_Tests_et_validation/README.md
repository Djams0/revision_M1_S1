# Validation réellement exécutée — 20/12/2026
**Moteur Ontop CLI 5.5.0 + H2 2.3.232 (mode MySQL) + OpenJDK 21 Linux.**
Les scripts DDL/INSERT SQL de l'exemple et les trois mappings natifs OBDA ont été exécutés sans modification dans ce moteur de validation. Les fichiers ci-dessous sont les sorties réelles produites par Ontop, et non des résultats inventés ou des captures graphiques.

| Test | Résultat observé |
|---|---|
| SQL CREATE TABLE / INSERT | 3 tables : 2 genres, 2 éditeurs, 4 livres |
| Contrôle des FK | 0 orphelin des deux côtés |
| Requête instances | 4 IRI et titres |
| Jointure implicite | 4 lignes, noms genre/éditeur cohérents avec SQL |
| Filtre > 250 | 2 livres : 101 et 103 |
| Inférence Livre ⊆ Document | 4 IRI de documents |
| OWL Turtle et OBDA | chargés par le moteur Ontop |
| Configuration réelle MySQL Windows / interface Protégé Desktop | non testées dans cet environnement |
| Capture plein écran | non générée ; faire soi-même dans Protégé |

La première tentative avec H2 configuré DATABASE_TO_LOWER=TRUE a échoué à cause de la casse des identifiants. Le second test a utilisé H2 standard (mode MySQL, identifiants non cités en majuscules) et tous les résultats ont été obtenus. Ce choix du moteur de test ne change pas la méthode MySQL recommandée pour le projet.

## Résultats effectivement obtenus
- [SQL (trace H2)](resultats/sql-controles.txt)
- [Q1 instances](resultats/01_instances.csv)
- [Q2 jointure](resultats/02_jointure.csv)
- [Q3 filtre](resultats/03_filtre.csv)
- [Q4 inférence](resultats/04_inference.csv)

## Reproduire indépendamment
Sur Windows, suivre les étapes MySQL + Protégé, tester JDBC et reproduire les 4 requêtes avec les mêmes résultats. Si tu veux refaire le contrôle CLI indépendant, le script [tester_cli_h2.py](tester_cli_h2.py) utilise Python standard et les distributions officielles [Ontop 5.5.0](https://github.com/ontop/ontop/releases/tag/ontop-5.5.0) et [H2 2.3.232](https://repo.maven.apache.org/maven2/com/h2database/h2/2.3.232/h2-2.3.232.jar) déjà téléchargées, Java compatible et accessibles. Il crée une base H2 temporaire, exécute les SQL, lance le moteur, compare les résultats, ne modifie pas les fichiers d'origine.
Ce test de l'exemple ne valide pas ton propre projet. Le contrôle final reste à réaliser par toi.

## Nouvelle exécution corrective
Les scripts DDL/INSERT, mappings et requêtes de référence sont inchangés. Nouvelle exécution réelle sur Linux avec OpenJDK 21, Ontop CLI 5.5.0 et H2 2.3.232 : 4/4 (4 instances, 4 jointures, 2 filtres et 4 inférences), 0 orphelin de chaque FK. Voir [preuve/retest](resultats/retest_correctif.txt). 
Les exemples supplémentaires sont contrôlés séparément ; aucune validation graphique de Protégé Desktop ni du MySQL Windows. Pour utiliser le corrigé en GUI, ouvre l'ontologie dans Protégé, importe ou saisis l'OBDA de l'exemple (voir 06_Mappings/README.md) et connecte une base de test, jamais tes données personnelles.
