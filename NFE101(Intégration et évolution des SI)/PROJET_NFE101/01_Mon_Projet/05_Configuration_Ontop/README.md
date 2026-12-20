# 5. Connecter SQL à Protégé

Source du cours : [Moodle](https://par.moodle.lecnam.net/mod/resource/view.php?id=997033). [Correction analogue](../../02_Exemple_Corrige_Complet/05_Configuration_Ontop/README.md).
**Travaille dans ce dossier.** Les exemples illustrent la méthode, pas la solution de ton projet.


Ouvre ton ontologie (pas celle de l'exemple), Window → Tabs → Ontop Mappings → Connection parameters. Renseigne JDBC URL `jdbc:mysql://localhost:3306/NOM_BASE?serverTimezone=UTC`, class `com.mysql.cj.jdbc.Driver`, compte et mot de passe locaux. Le JAR est déjà inscrit à l'étape 0. Si possible utilise un compte local en lecture sur la base de projet.
Clique **Test Connection**. Ce test prouve seulement que JDBC accède au serveur, pas que les mappings sont bons. Capture le succès et URL (aucun secret affiché). Le fichier [ontop.properties.example](ontop.properties.example) montre les champs ; copie localement vers `ontop.properties` si nécessaire, ne le pousse jamais.


## Point de contrôle
- [ ] Test Connection réussi.
- [ ] Base correcte, identifiants hors Git et captures.

**Suite :** [étape suivante](../06_Mappings/README.md).

## Manipulation détaillée
1. Laisse MySQL démarré ; teste `SELECT DATABASE();` après USE et `SHOW TABLES;`. Note le nom exact, hôte et port. Si le driver n'est pas inscrit, retourne à [installation](../00_Installation/README.md).
2. Ouvre **ton** ontologie sauvegardée ; Window → Tabs → Ontop Mappings. Repère Connection Parameters (onglet interne Data source/connexion selon version).
3. Dans les champs, URL = URL JDBC de la base réelle, Database username = compte local autorisé, Password = mot de passe local (ne mets pas le vrai ici), Driver class = choisie. Clique Test Connection. Si succès, enregistre l'ontologie/projet ; ne publie aucun fichier .properties réel. 
4. Si Access denied, vérifie nom d'utilisateur/mot de passe dans le client et droits sur cette base ; si Communications link failure, vérifie service/hôte/port ; si No suitable driver, retourne Preferences/JDBC Drivers ; si Unknown database, vérifie SHOW DATABASES. Ne modifie pas les paramètres de sécurité au hasard. 
5. Capture l'écran entier seulement après avoir masqué le mot de passe/identifiants sensibles ; le champ doit être masqué avant de capturer. Les captures sont tes preuves, pas les schémas du guide.
**Vérification** : connexion réussie et bonne base, mais pas encore de RDF. Un test JDBC ne prouve pas qu'une IRI ou une requête fonctionne.
**Question** : quelle différence entre fichier JAR, nom de classe du pilote et URL JDBC ? 
**Suite :** [mappings](../06_Mappings/README.md). [FAQ officielle](https://ontop-vkg.org/guide/troubleshooting/faq.html).
