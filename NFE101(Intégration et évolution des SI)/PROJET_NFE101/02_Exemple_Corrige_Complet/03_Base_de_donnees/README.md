# SQL — stockage et contrôle
```mermaid
erDiagram
    GENRE ||--o{ LIVRE : classe
    EDITEUR ||--o{ LIVRE : publie
    GENRE { int id PK
    string nom }
    EDITEUR { int id PK
    string nom }
    LIVRE { int id PK
    string titre
    int pages
    int genre_id FK
    int editeur_id FK }
```
La relation est vérifiée par une FK : impossible d'insérer un livre avec un genre absent. Les deux parents sont indépendants. SQL utilise deux FK, mais l'OWL a deux propriétés objet, non la structure physique.
Dans ton client MySQL, crée une base neuve réservable à cet exemple : `CREATE DATABASE bibliotheque_obda CHARACTER SET utf8mb4;`, sélectionne-la (`USE bibliotheque_obda;`). Dans MySQL CLI, `source C:/chemin/schema.sql`, puis `source C:/chemin/import.sql`, puis `source C:/chemin/controle.sql` (remplacer les chemins ; sous phpMyAdmin importer dans l'ordre). Ces scripts sont volontairement non destructifs mais ne sont pas idempotents : en cas de réexécution, sélectionner une nouvelle base de test, ne pas effacer de base personnelle.
Attendu : 2 genres, 2 éditeurs, 4 livres, zéro orphelin et 4 jointures. Le filtre strict >250 donne 101 et 103, 104 égale 250 et est exclu.
[DDL](schema.sql) · [import](import.sql) · [contrôles](controle.sql) · [suite](../04_Ontologie/README.md).
