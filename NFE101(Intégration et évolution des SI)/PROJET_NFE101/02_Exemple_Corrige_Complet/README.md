# Exemple corrigé — bibliothèque fictive
**Exercice indépendant et synthétique : ne pas remettre.** Il est volontairement distinct du COG ; sa seule fonction est l'apprentissage. Le projet officiel doit utiliser une source ouverte réelle.

## Reproduire sur Windows (MySQL + Protégé Desktop)
1. [Installation](00_Installation/README.md).
2. [Données](02_Datasets/README.md), puis [SQL](03_Base_de_donnees/README.md) dans une base de test dédiée.
3. [Ontologie](04_Ontologie/ontologie.ttl) dans Protégé ; [JDBC](05_Configuration_Ontop/README.md) sur la base de test.
4. [Mappings](06_Mappings/README.md), démarrer Reasoner → Ontop.
5. [Requêtes](07_Requetes_SPARQL/README.md) ; comparer aux [résultats contrôlés](08_Tests_et_validation/README.md).
6. [Captures](09_Captures_ecran/README.md) et [illustration de rédaction](10_Rapport_final/README.md).

Exemple expliqué :
```mermaid
flowchart LR
    L["livre id 101, genre_id 2, editeur_id 1"] --> S["mapping SELECT id, titre, ..."]
    S --> T["IRI /livre/101"]
    T -->|a| C[Livre]
    T -->|aGenre| G["IRI /genre/2"]
    T -->|publiePar| P["IRI /editeur/1"]
    T -->|pages| V["280 (entier)"]
```
Le genre 2 est identifié exactement de la même façon dans les deux règles. La requête SPARQL utilise la variable ?genre pour traverser le lien et lire le nom. Le moteur Ontop réécrit en SQL.
