# 0. Préparer Windows et VS Code

Source du cours : [Moodle](https://par.moodle.lecnam.net/mod/resource/view.php?id=997033). [Correction analogue](../../02_Exemple_Corrige_Complet/00_Installation/README.md).
**Travaille dans ce dossier.** Les exemples illustrent la méthode, pas la solution de ton projet.


1. Dans PowerShell : `git clone https://github.com/Djams0/revision_M1_S1.git` (si tu ne l'as pas déjà). Puis `git fetch origin`, `git switch -c mon-projet-nfe101 origin/pedagogie/nfe101-projet-guide-complet` (après publication de cette branche). Ouvre le dossier PROJET_NFE101 dans VS Code.
2. **SGBD :** cours = MySQL avec XAMPP/phpMyAdmin, mais autre SGBD autorisé. Recommandation : MySQL Community 8.4 LTS ([Windows MSI](https://dev.mysql.com/downloads/mysql/8.4.html)), ou conserve MySQL déjà fonctionnel. Choisis un mot de passe local et service démarré, port 3306 par défaut. Test : `mysql -u root -p -e "SELECT VERSION();"` si mysql est dans PATH ; sinon utilise le client SQL existant. Ne pas réinstaller si tu as un environnement compatible.
3. **Protégé Desktop + Ontop :** [release officielle Ontop](https://github.com/ontop/ontop/releases/tag/ontop-5.5.0). Archive Windows 5.5.0 avec JRE 11 intégré ; dézippe et ouvre run.bat ou Protege.exe. Version recommandée, non imposée et non testée sur ton Windows. Alternative officielle : [Protégé](https://protege.stanford.edu/) avec plugin correspondant ; ne pas utiliser WebProtégé.
4. **Pilote MySQL :** [Connector/J official](https://dev.mysql.com/downloads/connector/j/), compatible MySQL 8.4 (choisir version supportant ton Java, ex. série 8.4 LTS dans archives). Extrais JAR. Dans Protégé File/Preferences → JDBC Drivers → Add : description MySQL, classe `com.mysql.cj.jdbc.Driver`, fichier JAR. Le JAR n'est pas le nom de classe ! Voir [installation Ontop](https://ontop-vkg.org/tutorial/basic/setup.html) et [FAQ](https://ontop-vkg.org/guide/troubleshooting/faq.html).
5. Window → Tabs : active Ontop Mappings et Ontop SPARQL. Le premier définit comment lire SQL, le second exécute les questions.
6. Si tu conserves PostgreSQL, installe [pgJDBC](https://jdbc.postgresql.org/download/) ; classe `org.postgresql.Driver`, URL `jdbc:postgresql://localhost:5432/nom_base`. Adapte les commandes SQL/import. Pas besoin de Docker.

Les versions compatibles sur ta machine doivent être notées : SGBD, plugin, Java et driver. Si le driver n'apparaît pas, vérifier le JAR, la classe puis redémarrer.


## Point de contrôle
- [ ] Le serveur SQL répond.
- [ ] Protégé Desktop démarre.
- [ ] Onglets Ontop visibles et pilote inscrit.

**Suite :** [étape suivante](../01_Choix_des_donnees/README.md).
