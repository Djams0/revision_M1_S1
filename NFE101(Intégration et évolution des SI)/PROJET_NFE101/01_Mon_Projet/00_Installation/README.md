# 0. Préparer Windows et VS Code

Source du cours : [Moodle](https://par.moodle.lecnam.net/mod/resource/view.php?id=997033). [Correction analogue](../../02_Exemple_Corrige_Complet/00_Installation/README.md).
**Travaille dans ce dossier.** Les exemples illustrent la méthode, pas la solution de ton projet.


1. Dans PowerShell : `git clone https://github.com/Djams0/revision_M1_S1.git` (si tu ne l'as pas déjà). Puis `git fetch origin`, `git switch -c mon-projet-nfe101 origin/pedagogie/nfe101-projet-guide-complet` (après publication de cette branche). Ouvre le dossier PROJET_NFE101 dans VS Code.
2. **SGBD :** cours = MySQL avec XAMPP/phpMyAdmin, mais autre SGBD autorisé. Recommandation : MySQL Community 8.4 LTS ([Windows MSI](https://dev.mysql.com/downloads/mysql/8.4.html)), ou conserve MySQL déjà fonctionnel. Choisis un mot de passe local et service démarré, port 3306 par défaut. Test : `mysql -u root -p -e "SELECT VERSION();"` si mysql est dans PATH ; sinon utilise le client SQL existant. Ne pas réinstaller si tu as un environnement compatible.
3. **Protégé Desktop + Ontop :** [release officielle Ontop](https://github.com/ontop/ontop/releases/tag/ontop-5.5.0). Archive Windows 5.5.0 avec environnement Java fourni ; dézippe et ouvre run.bat (nom documenté par Ontop). Version recommandée, non imposée et non testée sur ton Windows. Alternative officielle : [Protégé](https://protege.stanford.edu/) avec plugin correspondant ; ne pas utiliser WebProtégé.
4. **Pilote MySQL :** [Connector/J official](https://dev.mysql.com/downloads/connector/j/), compatible MySQL 8.4 (choisir version supportant ton Java, ex. série 8.4 LTS dans archives). Extrais JAR. Dans Protégé File → Preferences → JDBC Drivers → Add : description MySQL, classe `com.mysql.cj.jdbc.Driver`, fichier JAR. Le JAR n'est pas le nom de classe ! Voir [installation Ontop](https://ontop-vkg.org/tutorial/basic/setup.html) et [FAQ](https://ontop-vkg.org/guide/troubleshooting/faq.html).
5. Window → Tabs : active Ontop Mappings et Ontop SPARQL. Le premier définit comment lire SQL, le second exécute les questions.
6. Si tu conserves PostgreSQL, installe [pgJDBC](https://jdbc.postgresql.org/download/) ; classe `org.postgresql.Driver`, URL `jdbc:postgresql://localhost:5432/nom_base`. Adapte les commandes SQL/import. Pas besoin de Docker.

Les versions compatibles sur ta machine doivent être notées : SGBD, plugin, Java et driver. Si le driver n'apparaît pas, vérifier le JAR, la classe puis redémarrer.


## Point de contrôle
- [ ] Le serveur SQL répond.
- [ ] Protégé Desktop démarre.
- [ ] Onglets Ontop visibles et pilote inscrit.

**Suite :** [étape suivante](../01_Choix_des_donnees/README.md).

## Atelier pas à pas — Windows (documentation officielle, pas de test graphique Windows ici)
**Objectif :** disposer d'un serveur SQL et d'un client, puis faire fonctionner le plugin. Si un MySQL existe déjà, ne réinstalle pas et ne lance pas un second serveur sur 3306.
1. Télécharge [MySQL Community Server MSI 8.4 LTS](https://dev.mysql.com/downloads/mysql/8.4.html), installe et ouvre MySQL Configurator. Configuration Development Computer, TCP/IP 3306 sur localhost ; crée un mot de passe que tu gardes en local, enregistre le service Windows. Le nom du service est variable. Ne désactive pas le pare-feu, n'expose pas le serveur sur Internet. Si tu suis XAMPP/phpMyAdmin du cours : ouvre XAMPP Control Panel, Start sur MySQL (selon version moteur MariaDB), Admin ouvre phpMyAdmin. Vérifie le moteur et choisis le pilote adapté ; le tutoriel ci-dessous suppose MySQL natif 8.4.
2. Menu Windows → Services (services.msc), cherche le service MySQL que tu viens d'installer, état Running/En cours d'exécution. S'il est arrêté, clic droit → Start. S'il ne démarre pas, vérifier port et journal plutôt que réinstaller. Windows PowerShell : `Get-Service *mysql*`, `Test-NetConnection localhost -Port 3306`.
3. Ouvre MySQL Command Line Client (menu Windows) ou MySQL Workbench si déjà installé. Entre le mot de passe **dans le prompt**, jamais dans une commande enregistrée. Exécute `SELECT VERSION();` et `SHOW DATABASES;`. Si le terminal ne connaît pas mysql, utilise l'exécutable dans le dossier bin de ton installation : `& 'C:/Program Files/MySQL/MySQL Server 8.4/bin/mysql.exe' -u root -p` (adapter chemin réel). Pas besoin de Workbench si CLI disponible.
4. [ZIP Windows Ontop-Protégé 5.5.0 direct](https://github.com/ontop/ontop/releases/download/ontop-5.5.0/ontop-protege-bundle-win-5.5.0.zip). Décompresse tout dans un dossier accessible à ton compte (par exemple C:/NFE101/ontop), pas dans le ZIP. Double-clique run.bat. Si erreur, lance run.bat depuis PowerShell pour conserver le message. Utilise le Java inclus ; ne mélange pas différentes versions de Protégé/plugin. Télécharge [Connector/J](https://dev.mysql.com/downloads/connector/j/) Platform Independent, extrais le .jar, note son chemin. Ne déplace pas le JAR après enregistrement.
5. Ouvre Protégé Desktop. File → Preferences → JDBC Drivers → Add. Description MySQL, Class Name com.mysql.cj.jdbc.Driver, Driver file = chemin du .jar. OK. Window → Tabs → Ontop Mappings, puis Ontop SPARQL. Relance Protégé si nécessaire. [Documentation officielle](https://ontop-vkg.org/tutorial/basic/setup.html) et [FAQ pilotes](https://ontop-vkg.org/guide/troubleshooting/faq.html).
6. Pour tester une première connexion, suis la [bibliothèque](../../02_Exemple_Corrige_Complet/03_Base_de_donnees/README.md) et [configuration](../../02_Exemple_Corrige_Complet/05_Configuration_Ontop/README.md). Le parcours personnel crée sa propre base à l'étape 3 ; ne cherche pas à te connecter à une base inexistante.
**TODO** : noter versions SGBD, Protégé, Ontop, Java et pilote. 
**Vérifier** : serveur répond, onglets présents, JDBC Driver inscrit ; poursuivre vers choix de source et ne pas attendre la résolution de la réserve JSON pour apprendre sur la bibliothèque.
**Auto-question** : le pilote JDBC est-il le serveur SQL ou le composant Java qui lui parle ?
**Suite** : [1. Choix](../01_Choix_des_donnees/README.md).
