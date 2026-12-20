# 6. Fabriquer MES mappings

Source du cours : [Moodle](https://par.moodle.lecnam.net/mod/resource/view.php?id=997033). [Correction analogue](../../02_Exemple_Corrige_Complet/06_Mappings/mappings.obda).
**Travaille dans ce dossier.** Les exemples illustrent la méthode, pas la solution de ton projet.


OBDA = règle source/cible, comme un ETL virtuel. Une source est un SELECT SQL ; la cible est un gabarit RDF. Exemple fictif : SELECT id, nom FROM animal, target <https://example.org/id/animal/{id}> a ex:Animal ; ex:nom {nom}^^xsd:string .
Le placeholder entre accolades doit être exactement le nom/alias du SELECT. Pour une FK, construire l'IRI du parent en réutilisant exactement le gabarit du parent. Ne pas mettre de guillemets autour d'une IRI.
1. Ontop Mappings → Mapping Manager → +/New. Identifiant unique, target et source. Bouton Execute the SQL query, vérifier les colonnes ; enregistrer.
2. Répète suivant tes tables et relations. Écris tes essais et le tableau dans [mappings-a-completer.md](mappings-a-completer.md). Le [gabarit OBDA](mappings.obda.example) n'est pas exécutable avant complétion ; sa syntaxe n'accepte pas tous les commentaires Turtle.
3. Sauvegarder le projet (ontologie, OBDA et fichier properties local). Pour R2RML : menu Ontop → Export R2RML Mapping, option pédagogique, non obligatoire pour le mini-projet.
4. Reasoner → Ontop → Start reasoner. Après changement, arrêter/redémarrer le reasoner. Ne pas confondre avec HermiT du TP3.
5. Capture le Mapping Manager et la fenêtre de saisie (SQL + target), puis le raisonneur démarré. Explique un fait de bout en bout.


## Point de contrôle
- [ ] SQL de chaque mapping exécuté.
- [ ] Classes/propriétés identiques à la TBox.
- [ ] FK crée l'IRI attendue du parent.
- [ ] Reasoner Ontop démarre.

**Suite :** [étape suivante](../07_Requetes_SPARQL/README.md).

## De la ligne SQL au triplet : exemple autonome
Imagine dans la bibliothèque une ligne fictive : livre_id=L7 et theme_id=T2. Le SQL SELECT récupère la ligne. Le target produit une IRI de livre et une IRI de thème, avec **le même modèle** que le mapping des parents. 
```mermaid
flowchart LR
 SQL["SQL : L7,T2"] --> MAP["mapping : règle source / cible"]
 MAP --> RDF["IRI livre/L7 — aTheme → IRI theme/T2"]
 RDF --> Q["SPARQL : traverser aTheme"]
```
La base SQL contient toujours les données ; Ontop réécrit la question SPARQL en SQL, sans matérialiser tous les triples. Un mapping pour une entité peut produire plusieurs triplets (classe + attributs). Un mapping de table d'association peut produire une propriété objet entre deux IRI sans classe Association si le lien ne porte pas de valeur indépendante.
### Action dans le plugin
- Onglet Ontop Mappings → Mapping Manager. Nouveau mapping (bouton + / New). Saisis un identifiant unique descriptif ; dans le champ Source, écris ton SELECT limité aux colonnes nécessaires. Clique Execute SQL query (selon version : Execute). Vérifie colonnes, noms, valeurs et absence de NULL non prévu ; compare au SQL dans le client.
- Target : écris tes triplets avec ton IRI de vocabulaire et ton gabarit d'IRI. Le champ {colonne} doit correspondre exactement à une colonne/alias retourné. Littéral typé et IRI parent sont différents. Enregistre avec OK/Create ; vérifie Mapping Manager.
- Commence par mapper chaque parent (classe et une donnée) ; ensuite mappe les relations. Si les associations utilisent deux FK, réutilise les deux modèles des parents. Écris ton propre SQL et target dans [carnet](mappings-a-completer.md). Ne copie pas l'exemple une fois pour toutes.
- Sauvegarde l'ontologie ; vérifie les fichiers OBDA/properties associés si le plugin les produit. Stop puis start du raisonneur Ontop après modification. Captures exigées : **saisie** dans Protégé, pas uniquement un fichier OBDA texte. 
- Contrôle : choisis une ligne témoin et écris à la main le triplet attendu ; compare son sujet/objet au gabarit des mappings parents puis à SPARQL. Erreur de placeholder : compare casse et alias ; relation vide : vérifier modèle d'IRI identique et FK existante. 
**Question** : quelle différence entre un mapping d'attribut et de relation ? Si tu changes un titre SQL, dois-tu reconstruire le graphe ?
**Suite :** [interroger](../07_Requetes_SPARQL/README.md). [Tutoriel officiel Ontop](https://ontop-vkg.org/tutorial/basic/university-1.html).
