# Mapping OBDA : SQL → triplets
[Fichier natif importable](mappings.obda). Les commentaires explicatifs sont ici pour préserver la syntaxe du mapping.
- PrefixDeclaration : raccourcis d'IRI du vocabulaire et XSD. MappingDeclaration : collection de règles.
- Mapping ID genre : SELECT id, nom lit les deux lignes. Target construit /genre/{id}, déclare a Genre et nomGenre. Si id=2, IRI /genre/2 et nom Roman.
- Mapping ID editeur : même principe, mais espace d'IRI distinct afin que genre 1 et éditeur 1 ne se confondent pas.
- Mapping ID livre : SELECT toutes colonnes utilisées. IRI /livre/{id}, titre et pages typés ; les FK construisent **exactement les mêmes** IRI que les deux règles parentes. Si on change /genre/ vers /genres/, la requête de jointure ne retrouve plus nomGenre.
- Un littéral n'est pas une IRI. Transformer pages en chaîne ferait échouer/altérer le filtre numérique.
- Pour chaque mapping, exécuter le SQL dans Mapping Manager avant d'enregistrer. Cible et source doivent correspondre colonne par colonne.

Dans Protégé : ouvre ontologie.ttl et configure JDBC. Si le menu Ontop permet Import native mapping, sélectionne mappings.obda ; sinon saisis chaque mapping manuellement via Mapping Manager → + (ID, Target, Source). Alternative : dans un dossier de test, renommer une copie du mapping `ontologie.obda` et la placer à côté de ontologie.ttl, puis rouvrir ; le plugin peut charger le fichier associé. Vérifie les trois entrées dans le manager, exécute les SQL, sauvegarde. Reasoner → Ontop → Start reasoner.
Pas besoin d'un graphe matérialisé. L'export R2RML est possible via le menu Ontop ; voir cours p. 23–31.
