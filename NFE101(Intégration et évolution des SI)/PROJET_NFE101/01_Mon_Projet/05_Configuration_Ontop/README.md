# 5. Connecter SQL à Protégé

Source du cours : [Moodle](https://par.moodle.lecnam.net/mod/resource/view.php?id=997033). [Correction analogue](../../02_Exemple_Corrige_Complet/05_Configuration_Ontop/README.md).
**Travaille dans ce dossier.** Les exemples illustrent la méthode, pas la solution de ton projet.


Ouvre ton ontologie (pas celle de l'exemple), Window → Tabs → Ontop Mappings → Connection parameters. Renseigne JDBC URL `jdbc:mysql://localhost:3306/NOM_BASE?serverTimezone=UTC`, class `com.mysql.cj.jdbc.Driver`, compte et mot de passe locaux. Le JAR est déjà inscrit à l'étape 0. Si possible utilise un compte local en lecture sur la base de projet.
Clique **Test Connection**. Ce test prouve seulement que JDBC accède au serveur, pas que les mappings sont bons. Capture le succès et URL (aucun secret affiché). Le fichier [ontop.properties.example](ontop.properties.example) montre les champs ; copie localement vers `ontop.properties` si nécessaire, ne le pousse jamais.


## Point de contrôle
- [ ] Test Connection réussi.
- [ ] Base correcte, identifiants hors Git et captures.

**Suite :** [étape suivante](../06_Mappings/README.md).
