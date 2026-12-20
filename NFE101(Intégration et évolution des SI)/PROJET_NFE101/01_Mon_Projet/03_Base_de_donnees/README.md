# 3. Construire MA base relationnelle — le montage avant l'ontologie
[TP RDB/RDF](https://par.moodle.lecnam.net/mod/resource/view.php?id=997033) · [Correction SQL bibliothèque](../../02_Exemple_Corrige_Complet/03_Base_de_donnees/README.md) · [Exercice JSON vers CSV](../../02_Exemple_Corrige_Complet/02_Datasets/JSON_vers_CSV/README.md).
**Objectif** : base SQL issue de tes données publiques, au moins deux tables réellement reliées par FK (obligation). Trois tables anime/studio/association proposées, car plusieurs studios peuvent produire un même anime. C'est ton choix de conception à expliquer, pas une solution imposée.

## 1. Comprendre les relations
La PK identifie une ligne ; FK vérifie qu'une référence existe ; une relation N-N nécessite des associations. Exemple fictif : un livre peut avoir plusieurs thèmes, un thème peut appartenir à plusieurs livres ; la paire de références identifie un lien. La [correction JSON](../../02_Exemple_Corrige_Complet/02_Datasets/JSON_vers_CSV/README.md) illustre la transformation. Les IDs SQL devront produire des IRI stables au mapping ; une colonne texte préserve des identifiants non numériques.
```mermaid
flowchart LR
 L["Livre fictif : L7"] --> A["Association L7,T1"]
 L --> B["Association L7,T2"]
 A --> T["Thème T1"]
 B --> U["Thème T2"]
```

## 2. Schéma : action
- Dans [schema.md](schema.md), dessine tes tables, PK, types, FK, cardinalités. Vérifie que le type et longueur FK sont identiques à la colonne cible, mêmes charset/collation pour les textes. Une table de liaison peut avoir PK composite ; ne duplique pas les anime pour représenter plusieurs studios.
- Ouvre [schema.sql](schema.sql). Remplace les TODO par **ton** SQL ; crée les parents avant liens.
- Ouvre MySQL CLI (étape 0). Crée un nom de base unique réservé au projet : exemple fictif `CREATE DATABASE atelier_test CHARACTER SET utf8mb4;` puis `USE atelier_test;` (choisis ton nom, ne crée pas la base d'exemple par erreur).
- Dans Workbench si déjà installé : File → Open SQL Script, choisis schema.sql, sélectionne ta base (SCHEMAS, double clic), exécute les instructions avec éclair (ou sélection). Dans CLI : depuis l'invite mysql>, utilise `source C:/NFE101/schema.sql` avec le vrai chemin absolu (copie dans C:/NFE101 si chemin difficile). Vérifie `SHOW TABLES;`, puis `SHOW CREATE TABLE NOM_TABLE;` avec le vrai nom. Ne supprime pas une base existante.
- Vérification : les trois tables attendues existent ; SHOW CREATE TABLE montre la vraie contrainte FOREIGN KEY. Une colonne appelée id_studio seule n'est pas une FK.

## 3. Import : action
Ouvre [import.sql](import.sql). Utilise les CSV que tu as préparés. Parents puis association. Pour un petit périmètre, tu peux produire des INSERT **que tu écris** en conservant le lien avec le CSV ; pour importer via UI, garde les tables créées.
- phpMyAdmin (si déjà installé) : sélectionne base puis table parent → Importer → choisir le CSV → format CSV → jeu caractères utf-8, séparateur virgule, délimiteur double quote, première ligne noms des colonnes si option présente. Vérifie l'ordre des colonnes et le rapport d'import ; recommence pour chaque table. Ne choisis pas « ignorer les clés étrangères ».
- Workbench : clic droit sur table → Table Data Import Wizard → choisir CSV → Use existing table → correspondance colonnes → aperçu → Start Import. Vérifie que l'assistant ne crée pas une nouvelle table en perdant PK/FK. Les libellés peuvent varier suivant version.
- CLI : si LOCAL INFILE est déjà activé sur ton serveur local de confiance, les lignes de [import.sql](import.sql) montrent un exemple indépendant. Sinon, préfère GUI ou INSERT ; ne désactive pas de protections globales pour ce devoir.
- Attention : si tu importes un sous-ensemble, les CSV parents doivent inclure chaque parent référencé. Si import partiel échoue, vérifie ce qui a été réellement inséré avant toute nouvelle tentative. Travaille dans la base dédiée.
- Garder le SQL exécuté (DDL/import), nombres de lignes et noms de CSV ; annexes max 3 pages, choisir périmètre compact, clarifier avec la prof si import trop long.

## 4. Contrôles
Ouvre [controle.sql](controle.sql) et complète les requêtes. Prévois PK uniques, zéro orphelin pour **chaque** FK, paires uniques, nombres comparés à tes CSV et une vraie jointure. Teste aussi un cas avec plusieurs studios si tu l'as choisi. Conserve le résultat SQL et le schéma.
- [ ] Les tables réelles et FK existent ; nombres contrôlés.
- [ ] Les parents précèdent les associations ; 0 doublon et 0 orphelin.
- [ ] Je peux expliquer pourquoi supprimer un parent référencé échoue.
- [ ] Je sais distinguer une PK composite et une association plusieurs-à-plusieurs.
**Suite :** [ontologie](../04_Ontologie/README.md).
