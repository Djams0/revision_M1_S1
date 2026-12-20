# Mini-projet NFE101 · De SQL à SPARQL avec Protégé et Ontop

**Commence ici.** Fais répondre Ontop sur une petite base d’entraînement. Quand tu sais expliquer le résultat, reconstruis la démarche sur tes propres données ouvertes et rédige ton rapport à partir de tes essais.

**Échéance annoncée : mardi 22 décembre 2026 à 23 h 59.** Termine le PDF le 21 si possible. Lors du contrôle du 9 décembre, une date en 2027 figurait dans les activités et le bouton de dépôt était absent. Vérifie le statut actuel de l’activité. Si le décalage persiste, demande à l’enseignante le canal de remise avant l’échéance annoncée. [Fiche du projet](https://par.moodle.lecnam.net/mod/resource/view.php?id=997100) · [Annonce](https://par.moodle.lecnam.net/mod/forum/discuss.php?d=84676) · [Dépôt](https://par.moodle.lecnam.net/mod/assign/view.php?id=997101)

## 1. Comprendre le montage (15 min)

- **SQL** contient les données. Ici, une ligne de transport a un identifiant et un nom. Un trajet référence une ligne et a une durée.
- **OWL** décrit le vocabulaire : `Ligne`, `Trajet`, `surLigne` et `dureeMinutes`.
- **Un mapping** explique comment lire une table et construire un fait RDF. Par exemple, la ligne SQL `trajet_id=101, ligne_id=1` produit le lien RDF entre l’IRI du trajet 101 et l’IRI de la ligne 1.
- **Ontop** traduit une question SPARQL en SQL. **Protégé Desktop** permet de voir l’ontologie, créer les mappings, lancer le raisonneur et tester les requêtes.

```mermaid
flowchart LR
  Q[Question SPARQL] --> O[Ontop]
  T[Ontologie OWL] --> O
  M[Mappings SQL vers RDF] --> O
  O -->|Requête SQL via JDBC| D[(Base relationnelle)]
  D -->|Lignes SQL| O
  O --> R[Résultat SPARQL]
```

**Sur feuille.** Pour une ligne 2 et un trajet 103 qui y appartient, dessine deux nœuds et la flèche `surLigne`. Quelle clé donne l’IRI de chaque nœud ? Vérifie avec les mappings de l’étape 4.

## 2. Faire tourner la base d’entraînement (45 à 75 min)

L’exemple utilise **PostgreSQL local**. Si le TP Moodle fonctionne déjà avec un autre SGBD, garde cette installation et adapte uniquement l’URL, le pilote et le script d’exemple à ce SGBD. [TP RDB to RDF](https://par.moodle.lecnam.net/mod/resource/view.php?id=997033)

1. Si PostgreSQL est installé, lance son service et ouvre pgAdmin ou ton client SQL habituel. Sinon, installe PostgreSQL depuis le site officiel. Dans pgAdmin, crée une base `revisions_obda` ou utilise une base d’entraînement existante.
2. Ouvre l’outil de requête dans cette base et exécute [atelier.sql](atelier.sql). Il crée un schéma `atelier_obda` avec deux tables et cinq lignes au total.
3. Vérifie le résultat avec la requête ci-dessous. Elle doit renvoyer **101 / Campus / 25**, **102 / Campus / 45** et **103 / Gare / 60**.

```sql
SELECT t.trajet_id, l.nom, t.duree_minutes
FROM atelier_obda.trajet AS t
JOIN atelier_obda.ligne AS l ON l.ligne_id = t.ligne_id
ORDER BY t.trajet_id;
```

4. Lance **Protégé Desktop avec le plugin Ontop**. Le tutoriel officiel indique comment installer le bundle. Ajoute le pilote JAR pgJDBC dans `Preferences → JDBC Drivers` avec la classe `org.postgresql.Driver`. Dans `Window → Tabs`, active les onglets Ontop Mappings et Ontop SPARQL si nécessaire. [PostgreSQL](https://www.postgresql.org/download/) · [pgJDBC](https://jdbc.postgresql.org/download/) · [Installation d’Ontop pour Protégé](https://ontop-vkg.org/tutorial/basic/setup.html)
5. Ouvre [atelier.ttl](atelier.ttl) dans Protégé. Dans la source de données Ontop, configure `jdbc:postgresql://localhost:5432/revisions_obda`, le pilote et le compte de ta base. Lance **Test Connection**. Si ta base utilise un autre nom ou port, change l’URL en conséquence. Garde tes identifiants locaux hors du dépôt et du rapport. [Format JDBC](https://jdbc.postgresql.org/documentation/use/)

**Résultat à obtenir avant de continuer.** Tu vois trois lignes dans le client SQL et « connexion réussie » dans Ontop.

## 3. Lire et refaire l’ontologie (20 min)

Dans Protégé, retrouve `Ligne` et `Trajet` dans **Classes**. Retrouve `surLigne` dans **Object properties**, puis `nomLigne` et `dureeMinutes` dans **Data properties**. `surLigne` relie un trajet à une ligne. `dureeMinutes` relie un trajet à un entier. Dans ton propre projet, crée ces éléments pour ton vocabulaire avant d’écrire les mappings. Donne-leur des IRI cohérentes et documente leur sens.

La clé étrangère SQL garantit que chaque trajet référence une ligne existante. Le domaine et la portée OWL donnent une signification à la propriété `surLigne`. Sur ta feuille, explique pourquoi ces deux mécanismes n’ont pas le même rôle.

## 4. Créer deux mappings (30 à 45 min)

Dans **Ontop Mappings → Mapping Manager**, crée les mappings ci-dessous. Chaque mapping a un nom, une requête SQL source et une cible en syntaxe proche de Turtle. Les noms entre accolades correspondent exactement aux colonnes du `SELECT`. Les IRI utilisent le même gabarit pour une ligne dans les deux mappings. [Tutoriel officiel des mappings](https://ontop-vkg.org/tutorial/basic/university-1.html#mappings)

**Mapping `ligne`** — SQL source :

```sql
SELECT ligne_id, nom FROM atelier_obda.ligne
```

Cible :

```turtle
<https://example.org/obda/id/ligne/{ligne_id}> a <https://example.org/obda#Ligne> ;
    <https://example.org/obda#nomLigne> {nom}^^<http://www.w3.org/2001/XMLSchema#string> .
```

**Mapping `trajet`** — SQL source :

```sql
SELECT trajet_id, ligne_id, duree_minutes FROM atelier_obda.trajet
```

Cible :

```turtle
<https://example.org/obda/id/trajet/{trajet_id}> a <https://example.org/obda#Trajet> ;
    <https://example.org/obda#surLigne> <https://example.org/obda/id/ligne/{ligne_id}> ;
    <https://example.org/obda#dureeMinutes> {duree_minutes}^^<http://www.w3.org/2001/XMLSchema#integer> .
```

Valide chacun des mappings, puis **sauvegarde** et retrouve tes deux mappings après réouverture si besoin. Dans le menu **Reasoner**, choisis **Ontop** et démarre-le. Si tu modifies les mappings, redémarre le raisonneur pour retester. [Séquence de test Ontop](https://ontop-vkg.org/tutorial/basic/university-1.html#sparql)

## 5. Exécuter trois requêtes (25 min)

Exécute chaque bloc **séparément** dans **Ontop SPARQL**. Écris d’abord le résultat attendu sur papier, puis compare. Pour comprendre une requête, lis les motifs avant le `SELECT`.

1. **Instances d’une classe.** Le `a` indique le type. Attendu : trois IRI de trajets.

   ```sparql
   PREFIX ex: <https://example.org/obda#>
   SELECT ?trajet WHERE {
     ?trajet a ex:Trajet .
   }
   ORDER BY ?trajet
   ```

2. **Relation entre deux objets.** La variable `?ligne` relie le trajet au nom de la ligne. Attendu : deux trajets Campus, un trajet Gare.

   ```sparql
   PREFIX ex: <https://example.org/obda#>
   SELECT ?trajet ?nom WHERE {
     ?trajet a ex:Trajet ; ex:surLigne ?ligne .
     ?ligne a ex:Ligne ; ex:nomLigne ?nom .
   }
   ORDER BY ?trajet
   ```

3. **Condition numérique.** Le seuil est inclus. Attendu : les trajets 102 et 103, soit 45 et 60.

   ```sparql
   PREFIX ex: <https://example.org/obda#>
   SELECT ?trajet ?minutes WHERE {
     ?trajet a ex:Trajet ; ex:dureeMinutes ?minutes .
     FILTER (?minutes >= 40)
   }
   ORDER BY ?minutes
   ```

**Variante autonome.** Écris une requête qui trouve le nom de la ligne des trajets de plus de 50 minutes. Compare à une jointure SQL filtrée sur la durée. Après l’essai, vérifie que le seul résultat de l’exemple est Gare. Puis change le seuil à 20, essaie de prédire le résultat avec et sans `DISTINCT` avant de relancer.

| Si tu bloques… | Vérifie d’abord… |
|---|---|
| « No suitable driver » ou pilote introuvable | Le JAR enregistré et `org.postgresql.Driver`. |
| Connexion refusée | Le service PostgreSQL, le nom de base et le port. Teste le même compte dans le client SQL. |
| Table ou colonne introuvable | Le schéma `atelier_obda`, l’orthographe et les colonnes renvoyées par le `SELECT`. |
| La requête simple marche, la jointure est vide | Le gabarit de l’IRI de ligne et la valeur de `ligne_id` dans les deux mappings. |
| Le filtre donne un résultat inattendu | Le type entier de la colonne SQL, le datatype du mapping et le seuil choisi. |

## 6. Passer à tes données réelles

1. **Choisis une source ouverte et documentée.** Repère deux tables reliées, la licence et la date d’extraction. Exemple de piste : un flux GTFS d’un réseau de taille modeste, avec `routes` et `trips` reliées par `route_id`. Si tu pars de fichiers texte, que tu comptes importer dans SQL, confirme l’acceptation de ce procédé avec l’enseignante si elle n’est pas précisée. [Catalogue GTFS](https://transport.data.gouv.fr/datasets?format=GTFS&locale=fr&type=public-transit) · [Spécification des identifiants](https://gtfs.org/documentation/schedule/reference/)
2. **Garde un sous-ensemble cohérent.** Préserve les identifiants source, importe les tables parentes avant les tables enfants et valide les clés. Sur GTFS, tu peux conserver trois à dix routes et des trajets qui pointent vers ces routes. Le schéma fictif ajoute une durée pour l’exercice. La durée d’un trajet GTFS n’est pas un champ de `trips`. Pour ta requête filtrée, choisis une valeur réellement présente dans ton jeu ou explique comment tu l’as calculée et contrôlée.
3. **Écris un tableau de correspondance.** Pour chaque classe ou propriété, note la table, la clé ou colonne, le gabarit IRI et le type attendu. Crée ton ontologie, tes mappings et tes propres requêtes à partir de ce tableau.
4. **Prépare trois questions utiles.** Une liste d’instances, une question qui traverse la relation et une qui filtre. Pour chaque réponse, compare au moins un résultat à la requête SQL équivalente. Capture les résultats de ta propre exécution.

## 7. Assembler le PDF et vérifier que tu peux l’expliquer

L’énoncé demande **un seul PDF**, maximum **5 pages de rapport et 3 pages d’annexes**. Mets ton nom sur le rapport et dans le nom du fichier. Rédige le rapport avec tes propres mots. Si tu as utilisé l’IA pour comprendre une étape ou analyser une erreur, précise au début les parties concernées selon la consigne. Prépare-toi à expliquer tes résultats si l’enseignante demande une soutenance. [Énoncé officiel](https://par.moodle.lecnam.net/mod/resource/view.php?id=997100)

| Partie | À montrer avec tes propres essais |
|---|---|
| Source et schéma | URL, provenance, tables, clés et raison de ton choix. |
| Ontologie et JDBC | Classes, propriétés et connexion testée. Masque les secrets à la source avant de prendre la capture. |
| Mappings | Deux mappings expliqués, notamment la clé qui construit chaque IRI et la relation entre les objets. |
| Requêtes et résultats | Trois questions en français, les trois requêtes, leurs résultats et une vérification SQL. |
| Retour d’expérience et annexes | Une difficulté rencontrée, comment tu l’as isolée et résolue, SQL et Turtle en annexe du PDF. |

- [ ] Mes captures montrent l’écran complet, y compris les barres et rubans demandés. Le texte utile reste lisible.
- [ ] Mon PDF respecte le nombre de pages et inclut le SQL et le Turtle demandés.
- [ ] Je peux expliquer en deux minutes une relation SQL, son IRI, sa requête SPARQL et le résultat.
- [ ] J’ai contrôlé que Moodle confirme la remise du PDF ou que l’enseignante m’a indiqué un canal de secours.

[Retour à la révision écrite NFE101](../README.md)
