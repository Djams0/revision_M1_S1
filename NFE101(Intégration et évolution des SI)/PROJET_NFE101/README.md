# NFE101 — Projet guidé (anime)

**Commence ici, puis suis les étapes dans l'ordre.** Tout ton travail va dans [Mon_Projet](Mon_Projet/). [Exemple_Termine](Exemple_Termine/) contient un vrai exemple indépendant (régions et départements), à ouvrir quand tu as besoin d'un modèle. Ne remets pas le corrigé.

- [Énoncé de la professeure (2 pages)](../Projet-NFE101.pdf) · [TP RDB to RDF](https://par.moodle.lecnam.net/mod/resource/view.php?id=997033) · [Correction du TP](https://par.moodle.lecnam.net/mod/page/view.php?id=997035)
- [Remise Moodle](https://par.moodle.lecnam.net/mod/assign/view.php?id=997101) : dernière échéance constatée, **22/12/2026 à 23 h 59**, à revérifier dans Moodle.
- **Avant ton projet anime :** demande si une source JSON ouverte normalisée en SQL est autorisée. Le sujet exige une base relationnelle réelle issue d'open data ; il ne confirme pas explicitement cette conversion. En attendant, fais les étapes d'installation et l'exemple. Si la réponse est non, demande une source SQL acceptable ; le CSV géographique pose la même question.
- IA : aide à la compréhension et correction d'erreurs uniquement. Crée tes fichiers et tes résultats toi-même, rédige ton rapport et déclare l'usage de l'IA.

**Le parcours :** données ouvertes → tables SQL et FK → ontologie OWL → JDBC et mappings Ontop → trois requêtes SPARQL → ton PDF.

**Comment utiliser le TP officiel :** suis les pages 2 à 5 en parallèle des étapes ci-dessous. Le TP regroupe RH et projets dans une seule base pour Protégé. Les pages 6 à 8 (multi-sources en CLI) sont un approfondissement, pas une étape du mini-projet. L'exemple du dossier est autonome : inutile de refaire tout le TP avant de commencer.

## 0. Installer — 45 à 90 min

**Objectif :** disposer de MySQL et de Protégé Desktop avec Ontop (TP p. 2, étape 1 ; README de `1base.zip`, prérequis). Pas de WebProtégé.

1. Si MySQL est déjà installé, garde-le. Sinon installe [MySQL Community Server 8.4 LTS pour Windows](https://dev.mysql.com/downloads/mysql/8.4.html), port local 3306, service démarré ; garde ton mot de passe en local. Ouvre MySQL Command Line Client, connecte-toi et exécute `SELECT VERSION();`. Si tu utilises déjà XAMPP du cours, vérifie le moteur (MySQL/MariaDB) et son pilote JDBC ; ne lance pas un second serveur.
2. Télécharge [Ontop-Protégé Desktop 5.5.0 (Windows)](https://github.com/ontop/ontop/releases/tag/ontop-5.5.0), extrais le bundle Windows puis lance `run.bat`. [Documentation d'installation](https://ontop-vkg.org/tutorial/basic/setup.html). Le README du TP recommande Java 11 ou 17 : utilise le Java inclus dans le bundle, s'il est fourni. Version conseillée, non imposée et non testée ici sur Windows.
3. Télécharge [Connector/J](https://dev.mysql.com/downloads/connector/j/) (version compatible avec ton Java/MySQL), extrais le JAR. Dans Protégé : Preferences/Settings → JDBC Drivers → Add, classe `com.mysql.cj.jdbc.Driver`, fichier JAR. La classe Java et le nom du fichier `.jar` sont deux champs différents. Dans Window → Tabs, active Ontop Mappings et Ontop SPARQL.
4. Si nécessaire, dans le terminal PowerShell de ton dépôt : `git fetch origin`, puis `git switch nfe101-parcours-simple` (si absent localement : `git switch --track origin/nfe101-parcours-simple`). Ouvre le dossier PROJET_NFE101 dans VS Code.

- [ ] MySQL répond et les onglets Ontop sont visibles.

## 1. Choisir et récupérer les données — 30 à 60 min

**Objectif :** deux tables réelles reliées. Débute par un petit périmètre, pas par toute la base.

**Exemple :** les fichiers [regions.csv](Exemple_Termine/regions.csv) et [departements.csv](Exemple_Termine/departements.csv) viennent du [COG 2026 Insee](https://www.insee.fr/fr/information/8740222) (Licence Ouverte). Le code région relie les deux fichiers.

**À toi (après accord sur JSON → SQL) :**
1. Source : [Manami anime-offline-database, release 2026-27](https://github.com/manami-project/anime-offline-database/releases/tag/2026-27), [licence ODbL/DbCL](https://github.com/manami-project/anime-offline-database/blob/2026-27/LICENSE). Respecte l'attribution et les conditions de réutilisation. Ne télécharge pas d'images.
2. Clic droit sur Mon_Projet dans VS Code → Open in Integrated Terminal (PowerShell) :
   ```powershell
   Invoke-WebRequest 'https://github.com/manami-project/anime-offline-database/releases/download/2026-27/anime-offline-database-minified.json' -OutFile anime.json
   Get-FileHash anime.json -Algorithm SHA256
   ```
   Hash vérifié lors de l'audit précédent : `395be786fb2f98f1fca9e963911b9332110098a080e7e2569902bbc5641d1a41`. Si différent, vérifie la release. Le fichier (~62 Mo) reste local.
3. Pour **inspecter** sans transformer, tape `python` puis :
   ```python
   import json
   with open("anime.json", encoding="utf-8") as f:
       data = json.load(f)["data"]
   for item in data[:5]:
       print(item["title"], item["sources"], item["episodes"], item["studios"])
   ```
   Quitte avec `exit()`. `sources` contient des liens, `studios` une liste ; ne prends pas le titre comme identifiant.
4. Choisis toi-même 10 à 20 anime ayant **un seul studio renseigné et un identifiant fournisseur unique et vérifié**, par exemple dans une URL MyAnimeList. C'est une simplification volontaire (1 studio par anime dans ton extrait). Écarte et explique les cas ambigus/multistudios. Préserve les valeurs originales.
5. Crée toi-même dans Mon_Projet deux CSV UTF-8 : un pour les studios distincts, un pour les anime (identifiant, titre, épisodes, référence studio). Aide-toi des deux CSV de l'exemple pour comprendre l'identifiant et la référence. Vérifie que chaque référence existe, que les IDs sont uniques et que le nombre d'épisodes est connu si tu l'utilises comme filtre. Note source, version, date, licence et critères de sélection pour ton rapport.

- [ ] Deux CSV cohérents, valeurs réelles, références valides. Je sais justifier le périmètre.

## 2. Créer et remplir ma base SQL — 45 min

**Objectif :** une PK identifie un objet, une FK permet de le relier à un autre (TP p. 2, étape 2).

Si tu ouvres le ZIP de la professeure, le véritable script fourni est `1base/scripts/integration-rh-projets.sql` ; il crée une seule base `integration-rh-projets` avec 4 tables. Le README du ZIP cite aussi des fichiers `rh.sql` et `projets.sql` qui ne sont pas présents : ignore ces références. Ne lance pas ce script dans ta base personnelle (il supprime/recrée les tables du TP).

**Essai sur le corrigé :** dans MySQL Command Line Client, crée une base de test neuve :
```sql
CREATE DATABASE nfe101_exemple CHARACTER SET utf8mb4;
USE nfe101_exemple;
```
Puis exécute le fichier [base.sql](Exemple_Termine/base.sql) : dans le client MySQL, `source C:/chemin/Exemple_Termine/base.sql` (remplace le chemin, utilise des /), ou phpMyAdmin/Workbench : sélectionne nfe101_exemple et importe/exécute le fichier SQL. Le fichier contient les deux CREATE TABLE, les INSERT issus des CSV et les contrôles. Attendu : 2 régions, 12 départements, zéro orphelin. Si rejoué, utiliser une nouvelle base de test (pas de suppression automatique).

**À toi :** crée une autre base vide pour tes anime. Crée Mon_Projet/base.sql avec tes propres tables, clés et INSERT, en t'inspirant du corrigé. Insère les studios avant les anime. Codes texte si nécessaire, nombres en INT si le champ est numérique. Vérifie `SHOW TABLES;`, comptes de lignes, absence d'orphelins avec LEFT JOIN et résultat d'un JOIN.

- [ ] Mes tables, ma FK et ma jointure SQL fonctionnent. Conserve une capture et le SQL pour l'annexe.

## 3. Construire mon ontologie OWL — 45 min

**Objectif :** décrire le sens des données, pas copier toutes les lignes SQL (TP p. 2–3, étape 3). RDF = sujet, propriété, objet ; une IRI identifie une ressource. L'ontologie décrit le domaine, indépendamment du nom des tables.

**Exemple :** ouvre [ontologie.ttl](Exemple_Termine/ontologie.ttl) dans Protégé. Deux classes (Region, Departement), une propriété objet (appartientA), deux propriétés de données (nomRegion, nomDepartement).

**À toi :**
1. File → New OWL ontology, choisis une IRI de vocabulaire stable. Classes → owl:Thing → Add subclass : ajoute les classes de ton domaine.
2. Object properties → topObjectProperty → Add subproperty : décris ta relation, Domain = classe enfant, Range = classe parent.
3. Data properties → topDataProperty → Add subproperty : décris un attribut, Domain = classe, Range = xsd:string ou xsd:integer selon ton type.
4. File → Save as → Turtle : Mon_Projet/ontologie.ttl. Ne saisis pas manuellement les individus : ils viendront de SQL par Ontop. [TP OWL et correction Moodle](https://par.moodle.lecnam.net/course/section.php?id=446864).

- [ ] Je vois mes classes et mes propriétés, mon TTL se rouvre. Capture plein écran et conserve le TTL pour l'annexe.

## 4. Connecter Ontop — 15 à 30 min

**Objectif :** JDBC est le pont entre Protégé et MySQL (TP p. 4, étape 5). On connecte la base avant de tester les SELECT des mappings. Le TP indique une URL de connexion, un compte et un pilote ; adapte-les à ta machine. Utilise une seule base pour le plugin Protégé.

1. Ouvre l'ontologie du corrigé, Ontop Mappings → Connection parameters. URL : `jdbc:mysql://localhost:3306/nfe101_exemple?serverTimezone=UTC`, driver : `com.mysql.cj.jdbc.Driver`, utilisateur et mot de passe locaux. Clique Test Connection.
2. Reproduis sur ton ontologie personnelle avec **ta** base. Ne stocke ni n'affiche de mot de passe dans le dépôt ou le rapport. Si échec, vérifie serveur, port, nom de base et pilote.

- [ ] Test Connection réussi pour ma base. Capture plein écran sans secrets.

## 5. Créer mes mappings — 45 min

**Objectif :** un mapping dit à Ontop où lire la donnée (SOURCE = SQL) et comment la transformer (TARGET = RDF) (TP p. 3, étape 4).

**Attention au corrigé officiel :** le fichier `1base/obda/integration-rh-projets.obda` brut n'a pas été chargé par Ontop CLI 5.5.0 lors de mon contrôle (commentaires et déclaration de préfixes). Pour apprendre, privilégie la saisie des règles dans les menus Protégé ou notre OBDA validé, plutôt qu'importer sans vérification le fichier ancien. N'utilise pas ses identifiants de connexion.

**Exemple :** lis [ontologie.obda](Exemple_Termine/ontologie.obda). Le mapping région construit l'IRI `.../region/{code_region}`. Le mapping département utilise exactement cette même IRI comme objet de `ex:appartientA` : c'est ainsi que la FK devient une relation RDF.

1. Dans Protégé, Ontop Mappings → Mapping Manager → +/New. Exemple : SOURCE `SELECT code_region, nom FROM region` ; TARGET : voir fichier OBDA. Clique Execute the SQL query, vérifie les colonnes, enregistre. Si le fichier est déjà chargé, inspecte les règles plutôt que les dupliquer. Si `ex:` n'est pas reconnu, vérifie le préfixe du vocabulaire ou utilise les IRI complètes du fichier.
2. Reproduis la méthode pour les deux tables de ton projet. Chaque `{colonne}` du target doit exister dans le SELECT. Utilise exactement le même gabarit d'IRI du parent dans les deux mappings.
3. Sauvegarde (ontologie + fichier .obda), puis Reasoner → Ontop → Start reasoner. Après changement, stop/start. Ne sélectionne pas HermiT pour ce TP. Le TP p. 5 propose aussi Ontop → Export R2RML mapping : option de sauvegarde supplémentaire ; le mini-projet impose les mappings OBDA, pas la matérialisation ni le serveur multi-sources. Garde le fichier de configuration JDBC en local.

- [ ] Mes SELECT sources fonctionnent, les mappings sont enregistrés et Ontop démarre. Capture la saisie des mappings dans Protégé.

## 6. Mes trois requêtes SPARQL — 30 à 45 min

**Objectif :** interroger le vocabulaire OWL sans écrire directement du SQL (Ontop le traduit, TP p. 4–5, étape 6). L'interrogation repose sur les données SQL, pas un graphe statique.

Ouvre [requetes.sparql](Exemple_Termine/requetes.sparql). Dans l'onglet Ontop SPARQL du corrigé, colle chaque bloc séparément, puis Run query. [Résultats vérifiés](Exemple_Termine/RESULTATS.md) : 12 instances, 12 relations, 4 après filtre.

**À toi :** écris dans Mon_Projet/requetes.sparql trois questions adaptées à tes données, puis exécute-les séparément dans Protégé :
1. Instances d'une classe : par exemple, les anime.
2. Jointure implicite par propriété objet : associer chaque anime à un studio.
3. Filtre : une condition pertinente sur une valeur réelle, par exemple un nombre d'épisodes connu.

Compare chaque résultat à ton SQL et explique ce que tu observes. Le troisième exemple RH du TP peut associer le rôle d'un employé au mauvais projet lorsque l'employé participe à plusieurs projets (constaté en test local). Notre exemple à deux tables évite ce problème ; ne copie pas cette modélisation des rôles pour les anime. Si vide, vérifie le préfixe, la FK et les IRI. Si filtre incorrect, vérifie type et valeur. [TP SPARQL et corrigé](https://par.moodle.lecnam.net/course/section.php?id=446865).

- [ ] Trois requêtes personnelles exécutées dans Protégé, trois captures plein écran, résultats vérifiés.

## 7. Faire mon rapport et rendre — 60 à 90 min

**Un seul PDF**, maximum 5 pages de rapport + 3 pages d'annexes. Nom et prénom dans le rapport et le nom du fichier : `nom_prenom_projetNFE101.pdf`.

Écris avec tes propres mots, sur la base de tes opérations réelles :
- Présentation de la source, URL et schéma de la base (SQL en annexe).
- Description de l'ontologie (TTL en annexe).
- Configuration Ontop/JDBC.
- Description et saisie des mappings.
- Trois requêtes SPARQL et leurs résultats.
- Difficultés réellement rencontrées et solutions.

Les captures doivent montrer l'intégralité de l'écran, barres/rubans du haut et du bas inclus. Prépare l'écran pour ne montrer aucun secret. Place dès le début les précisions sur les parties où l'IA a servi. Ne copie pas un rapport ou une preuve de l'exemple.

- [ ] PDF personnel lisible, limite de pages respectée, SQL et TTL en annexes.
- [ ] Je peux expliquer quelle FK produit quel triplet, et comment SPARQL obtient le résultat.
- [ ] Je dépose le PDF moi-même sur [Moodle](https://par.moodle.lecnam.net/mod/assign/view.php?id=997101) et vérifie le statut.

**Sources pédagogiques :** énoncé officiel et TP RDB/RDF en tête de page ; [RDF/RDFS](https://par.moodle.lecnam.net/course/section.php?id=446863), [OWL](https://par.moodle.lecnam.net/course/section.php?id=446864), [SPARQL](https://par.moodle.lecnam.net/course/section.php?id=446865). Le TP (8 pages) et le ZIP `1base` fournis par l'étudiant ont été relus directement. Contrôle de compatibilité de l'OBDA officiel : Ontop CLI 5.5.0 + H2 en mode MySQL ; après normalisation locale du fichier OBDA, la première requête fonctionne, mais la troisième renvoie 7 lignes pour 5 participations (association des rôles). Le TP demeure la référence de méthode ; son import sous Protégé Desktop Windows n'a pas été testé. Le précédent audit Moodle a couvert les supports accessibles ; certains enregistrements et archives SharePoint n'ont pas été vérifiés.
