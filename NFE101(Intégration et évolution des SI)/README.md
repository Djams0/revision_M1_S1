# NFE101 — Intégration sémantique de données sur les animés

**Mansour Djamil NDIAYE — Master 1 SIBI, CNAM (2026-2027)**

Fan d'animés, j'ai choisi ce thème pour appliquer le TP RDB to RDF à des données qui m'intéressent.
L'objectif est d'interroger une base relationnelle MySQL en SPARQL grâce à une ontologie OWL et à Ontop.

## 1. Prérequis

- Python 3 (3.9 ou supérieur) et pandas pour la préparation ETL.
- MySQL et phpMyAdmin (j'ai utilisé WAMP avec MySQL 9.1.0).
- Protégé Desktop avec Ontop 5.5.0 et le pilote MySQL Connector/J.

Toutes les commandes ci-dessous sont à exécuter depuis `Mon_Projet/`.

## 2. Récupération et préparation des données

Source : [Manami — anime-offline-database](https://github.com/manami-project/anime-offline-database).
Le fichier JSON contient les animés, leurs informations, les studios et les liens entre œuvres.

Pour régénérer les CSV, télécharger et placer `anime-offline-database-minified.json` dans `Mon_Projet/`, puis :

```bash
python -m pip install pandas
python etl/02_transform.py
```

Le script [02_transform.py](etl/02_transform.py) sélectionne les colonnes utiles, écarte les données manquantes, normalise les noms de studios, récupère les identifiants MyAnimeList et supprime les liens en double.
J'ai conservé les animés associés à un seul studio connu pour simplifier le modèle. Le script produit trois CSV dans `etl/`. Ils sont déjà disponibles dans le dépôt.

## 3. Création et chargement de la base MySQL

1. Démarrer WAMP/MySQL et ouvrir phpMyAdmin.
2. Créer une base vide nommée `nfe101_mini projet`.
3. Exécuter uniquement les instructions CREATE TABLE de [03_load.sql](etl/03_load.sql).
4. Importer les CSV dans l'ordre : [studio](etl/studio.csv), [anime](etl/anime.csv), [relation](etl/relation.csv).
5. Choisir le format CSV, UTF-8, le séparateur virgule et ignorer la ligne d'en-tête.

`studio` contient les studios ; `anime` contient les œuvres et leur studio ; `relation` relie deux animés.
Les trois clés étrangères assurent l'intégrité de ces liens.

**Alternative rapide :** importer [l'export SQL complet](nfe101_mini_projet.sql) dans une base vide, sans refaire les étapes 3 et 4. Ne pas l'importer dans une base existante contenant des données à conserver.

Volumes obtenus lors du projet :
| Studios | Animés | Relations |
| ---: | ---: | ---: |
| 1 181 | 13 028 | 13 841 |

Les volumes peuvent varier si une nouvelle version du JSON est utilisée.

## 4. Création de l'ontologie OWL

Ouvrir [ntologie.ttl](ntologie.ttl) dans Protégé Desktop.
Cette ontologie décrit les classes `anime` et `studio`, les propriétés objet `produitPar` et `estLieA`, et les propriétés de données (titre, score, année, etc.).
Les Domain et Range décrivent les types de ressources reliées ; les types XSD précisent la nature des valeurs.

## 5. Connexion JDBC et mappings Ontop

1. Ajouter le JAR MySQL Connector/J dans les préférences JDBC de Protégé.
2. Ouvrir Ontop Mappings → Connection parameters.
3. URL JDBC : `jdbc:mysql://127.0.0.1:3306/nfe101_mini%20projet`.
4. Pilote : `com.mysql.cj.jdbc.Driver`. Indiquer les identifiants MySQL locaux, puis tester la connexion.
5. Les quatre mappings sont dans [ntologie.obda](ntologie.obda), à conserver à côté de l'ontologie : Studio, Anime, ProduitPar et EstLieA.
6. Valider les mappings, puis sélectionner Reasoner → Ontop → Start reasoner.

Chaque mapping utilise une requête SQL (source) et un modèle de triplets RDF (target).
Ontop traduit les requêtes SPARQL en SQL : le graphe RDF est virtuel, sans duplication des données.
En cas d'erreur, vérifier la correspondance des types XSD entre les mappings et l'ontologie.

## 6. Exécution des requêtes SPARQL

Ouvrir l'onglet Ontop SPARQL, sélectionner les requêtes enregistrées dans [ntologie.q](ntologie.q) (à conserver à côté du TTL) et cliquer sur Execute. Si nécessaire, copier les requêtes une par une.

- Test_Global : compter les instances de la classe anime et comparer avec `SELECT COUNT(*) FROM anime;` (13 028 lors du projet).
- Q1 : consulter le catalogue des animés.
- Q2 : retrouver leurs studios grâce à la relation produitPar.
- Q3 : classer les animés terminés selon leur score et leur nombre d'épisodes.
- Q4 : compter les productions des studios.
- Q5 : retrouver les animés associés plus récents.
- Q6 : consulter les informations de Death Note.
- Q7 : comparer cinq animés selon leur score.
- Q8 : retrouver les cinq autres animés les mieux notés du studio de Naruto.

## 7. Bilan

Ce projet relie mes compétences en ETL et SQL aux concepts du Web sémantique : OWL, RDF, OBDA et SPARQL.
L'intérêt est de pouvoir exploiter les relations entre les données à travers un vocabulaire commun aux requêtes.
Les fichiers de connexion contenant des identifiants restent locaux et ne doivent pas être publiés.
