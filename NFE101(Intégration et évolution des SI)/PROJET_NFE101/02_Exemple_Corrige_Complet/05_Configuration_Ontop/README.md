# Connexion JDBC pour l'exercice
Dans Protégé avec Ontop (Window → Tabs), ouvrir ontologie.ttl. Ontop Mappings → Connection parameters :
- URL : jdbc:mysql://localhost:3306/bibliotheque_obda?serverTimezone=UTC
- JDBC driver class : com.mysql.cj.jdbc.Driver (le JAR a été enregistré dans Preferences → JDBC Drivers).
- Compte et mot de passe locaux. Clique Test Connection et vérifier le succès.
- Le modèle de fichier [ontop.properties.example](ontop.properties.example) ne contient aucun secret ; en cas d'usage CLI, copie locale et renseigne seulement chez toi. Ne partage jamais la configuration réelle.
- Ne pas réutiliser cette base pour le projet personnel.
[Suite](../06_Mappings/README.md).
