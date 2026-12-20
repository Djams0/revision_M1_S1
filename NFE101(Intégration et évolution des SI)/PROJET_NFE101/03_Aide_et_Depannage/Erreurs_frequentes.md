# Dépannage — isoler l'étape avant de modifier
| Symptôme | Vérification | Action |
|---|---|---|
| No suitable driver | JAR enregistré et classe correcte | Preferences → JDBC Drivers, MySQL com.mysql.cj.jdbc.Driver ; redémarrer |
| Connexion refusée | service démarré, localhost/port | tester client SQL, vérifier URL |
| Access denied | compte/base et secret | corriger localement, jamais Git |
| Ontop tabs absents | bundle/plugin | Window → Tabs ; vérifier version, FAQ officielle |
| Un fichier CSV est en une colonne | séparateur | virgule, UTF-8 |
| Zéros initiaux disparus | type numérique automatique | repartir du CSV, code VARCHAR |
| FK violation | existe-t-il un parent ? | importer parent d'abord, filtrer périmètre cohérent |
| Mapping unknown column | source SELECT et accolades | tester SELECT, alias identique |
| Aucune instance | reasoner, namespace, classe | vérifier préfixe et mapping, redémarrer |
| Jointure vide | IRI parent différente | comparer gabarits exacts et clés |
| Filtre incorrect | type littéral / condition | comparer avec SQL, distinguer > et >= |
| Domaine/portée incohérents | OWL et relations métier | vérifier la TBox, éviter axiomes complexes |
| Capture illisible | taille/zoom | réorganiser fenêtre, garder plein écran |

[FAQ Ontop](https://ontop-vkg.org/guide/troubleshooting/faq.html) · [TP officiel](https://par.moodle.lecnam.net/mod/resource/view.php?id=997033)

| JSON non lisible ou hash incorrect | version, longueur, source | recopier le lien du tag et re-télécharger ; ne pas analyser une page HTML |
| Plusieurs studios dans une cellule | relation N-N | réfléchir à une table de liaison, conserver les noms sources |
| Studio sans identifiant | noms absents/variantes | documenter une règle locale et valider les paires avant import |
