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
