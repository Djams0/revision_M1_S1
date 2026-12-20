# Environnement de l'exemple
Même procédure que le dossier personnel : [installation Windows](../../01_Mon_Projet/00_Installation/README.md). MySQL 8.4 LTS recommandé, Connector/J (classe com.mysql.cj.jdbc.Driver), Ontop 5.5.0 / Protégé Desktop avec Java 11 embarqué. Pas de Docker.
Utiliser une base de test isolée appelée `bibliotheque_obda`, distincte du projet personnel. Vérifier `SELECT VERSION();`. Une preuve CLI de moteur Ontop ne prouve pas l'interface Windows ; retester la connexion et les requêtes graphiquement sur ton PC.
