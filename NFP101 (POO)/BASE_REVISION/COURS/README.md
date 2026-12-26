# Cartographie pédagogique par chapitre Moodle

Les définitions et compétences sont des **[SYNTHESE]** originales, alignées sur les supports mis à disposition en 2026–2027. Les pages sont celles des PDF téléchargés, pas des pages web. Les priorités **[DEDUCTION]** reposent sur les consignes, TD, tests relus et annales ; aucune exclusion ne se déduit d’une absence d’annale. Les indications « pas de question explicite » ne signifient pas « hors programme ». Identifiants dans [INDEX_SOURCES.csv](../INDEX_SOURCES.csv), TD et pages de correction dans [Exercices](../EXERCICES_CORRIGES/README.md).

## Vue d’ensemble

| Chapitre | Priorité pédagogique | Support(s) |
|---|---|---|
| 1. Introduction | Importante | M1007294 p.1–8 ; M1007295 |
| 2. Présentation des langages | Importante (prérequis prioritaires) | M1007296 p.1–24 ; M1007300 ; M1007301 |
| 3. Classes | Prioritaire | M1007307 p.1–19 ; M1007311 ; M1007310 |
| 4. Mémoire et références | Prioritaire | M1007316 p.1–21 ; M1007319 p.1–10 |
| 5. Vie des objets, documentation | Prioritaire (documentation importante) | M1007324 p.1–14 ; M1007329 p.1–8 |
| 6. Encapsulation | Prioritaire | M1007332 p.1–10 ; M1007336 p.1–8 |
| 7. Espaces de noms | Importante | M1007344 p.1–12 ; M1007348 p.1–12 |
| 8. Héritage simple | Prioritaire | M1007355 p.1–24 |
| 9. Polymorphisme | Prioritaire — central | M1007360 p.1–25 ; M1007362 p.1–10 ; ACT-01 30/11 |
| 10. Contrats | Prioritaire | M1007366 p.1–25 |
| 11. Héritage multiple | Importante | M1007375 p.1–25 |
| 12. Bien programmer objet | À confirmer | MOODLE-01 |
| 13. Coder avec une IA générative | À confirmer | MOODLE-01 |

## 1. Introduction

Socle théorique du QCM : objets, abstraction, encapsulation, héritage, polymorphisme, style objet et typage. Les exemples peuvent représenter des entités abstraites, pas seulement des choses physiques.

| Notion | Définition | Source (page) | Langage | Prérequis | Importance / justification | Annale | Type | Exercice | Correction | Compétence autonome |
|---|---|---|---|---|---|---|---|---|---|---|
| Objet, état, comportement et identité | Entité informatique regroupant données et opérations ; peut représenter un concept abstrait. | M1007294 p.1–2,7 | général | variables, fonctions | Prioritaire : bases de tous les exercices et QCM | ANN-01 E1 Q3, Q12 ; ANN-02 E1 Q9 | QCM/code | M1007310 E1–2 | M1007315 | Identifier état et méthode dans un exemple, distinguer deux instances. |
| Abstraction | Ne montrer que les propriétés utiles au problème et à l’utilisateur du service. | M1007294 p.2–4 | général | objet | Importante : quatre principes et contrat | ANN-01 E1 Q6 | QCM/théorie | EX-02 E1 | M1007374 E1 | Choisir ce que l’interface expose. |
| Encapsulation, héritage, polymorphisme | Protéger l’état, spécialiser un type, appeler un comportement adapté à l’objet réel : trois mécanismes distincts. | M1007294 p.2–5 | général | objet | Prioritaire : concepts transversaux | ANN-01 E1 Q1–2, Q6–7 ; trois sujets code | QCM/code | M1007334 ; M1007357 ; EX-01 | M1007342 ; M1007359 ; M1007365 | Expliquer le bénéfice et les limites de chaque mécanisme. |
| Cohésion, couplage, responsabilité unique | Une classe regroupe un rôle cohérent et dépend le moins possible d’implémentations externes. | M1007294 p.6–7 ; M1007355 p.18–24 ; M1007366 p.19–24 ; M1007375 p.2 | général | classe, API | Prioritaire : ANN-01 E3 et QCM fréquents | ANN-00 E1 Q1–3, Q19 ; ANN-01 E1 Q5, E3 | QCM/théorie/code | EX-02 E3 | M1007374 E3 | Diagnostiquer les dépendances et proposer séparation/délégation. |
| Typage et erreurs de type | Le type contraint les opérations admises ; vérification statique ou dynamique selon le langage. | M1007294 p.5–6 ; M1007296 p.2,19–24 | 4 langages | variables | Importante : QCM langage | ANN-01 E1 Q8 | QCM | M1007301 E2–3 | M1007306 | Classer les langages, identifier erreur de compilation ou exécution. |

## 2. Présentation des langages

Reconnaître le modèle des quatre langages, savoir programmer les bases Java/Python. L’historique est moins urgent que comprendre les instructions et les types.

| Notion | Définition | Source (page) | Langage | Prérequis | Importance / justification | Annale | Type | Exercice | Correction | Compétence autonome |
|---|---|---|---|---|---|---|---|---|---|---|
| Historique et modèles de POO | Distinguer modèles historiques de classes et prototypes, évolution de Simula, Smalltalk, C++, Java, Python, JS. | M1007296 p.1–3,19–24 | 4 langages | aucun | Secondaire : relectures M1007302, mais pas de code historique | ANN-01 E1 Q16 (modèle) | QCM | M1007302 | feedback relectures | Reconnaître modèles et traits essentiels, sans mémoriser uniquement des dates. |
| Syntaxe et unités d’exécution Java | Classe publique, main statique, compilation vers bytecode et exécution JVM ; packages et imports. | M1007296 p.3–11 | Java | variables, fonctions | Prioritaire : code sur papier et QCM | ANN-01 E1 Q13, Q15, Q19 | QCM/code | M1007301 | M1007306 | Écrire main et les déclarations, expliquer chaîne de compilation. |
| Primitives, wrappers et String | int, double et boolean sont primitifs ; Integer ou String sont classes ; String non mutable. | M1007296 p.3–8 ; M1007324 p.7–8 | Java | types | Importante : QCM et collections | ANN-01 E1 Q10, Q20 | QCM/code | M1007301 ; M1007327 E1 | M1007306 ; M1007331 | Choisir types et comparer correctement les chaînes. |
| Syntaxe Python et données | Noms liés à des objets, opérateurs and/or/not, //, conditions, boucles, fonctions et valeurs retour. | M1007296 p.11–18 ; M1007300 cellules 1–66 | Python | variables | Prioritaire : code des TD + relectures | ANN-01 E1 Q17, Q21 ; ANN-02 E2 Q2 | QCM/code | M1007300 ; M1007301 | cellules du notebook ; M1007306 | Traduire un petit algorithme et écrire le code sans IDE. |
| Collections Python : listes, tuples, dictionnaires | Liste mutable et indexée ; tuple non mutable dans sa structure ; dict associe clé à valeur. | M1007296 p.14–16 ; M1007311 cellules 1–56 | Python | boucles, références | Prioritaire : exercices collections et QCM | ANN-01 E1 Q18 ; ANN-02 E3 Q2 | QCM/code | M1007311 ; M1007310 E2 | cellules notebook ; M1007315 | Parcourir, rechercher, modifier et copier sans fuite. |
| C++ et JavaScript : différences fondamentales | C++ statique, multiparadigme, gestion de durée de vie ; JS dynamique, modèle prototypal. | M1007296 p.19–24 ; M1007307 p.9–19 | C++, JS | types, objet | Importante : explicitement au QCM (FOR-02) | ANN-01 E1 Q8, Q14, Q16 ; ANN-02 E1 Q15, Q18–20 | QCM | M1007302 | feedback relectures | Expliquer différences sans rédiger de code d’examen en C++/JS. |
| Approfondissement des outils et langages | Guides pratiques C++ et JS, installation, fonctions, collections et asynchronisme JS. | M1007304 p.1–6 ; M1007305 p.1–16 ; M1007291 ; M1007288 §5–6 | C++, JS, général | bases | Facultative : approfondissements déclarés non évalués ; IDE libre | Non identifié dans les trois sujets en tant qu’approfondissement | non attendu en code ; QCM socle oui | M1007291 | aucun distinct | Reconnaître la limite entre guide optionnel et socle. |

## 3. Classes

Une instance porte un état et des comportements. Distinguer méthodes/champs de classe et d’instance. Les objets JavaScript peuvent exister sans classe et ES6 conserve les prototypes.

| Notion | Définition | Source (page) | Langage | Prérequis | Importance / justification | Annale | Type | Exercice | Correction | Compétence autonome |
|---|---|---|---|---|---|---|---|---|---|---|
| Classe et instanciation | Une classe définit les attributs et méthodes partagés comme description ; instancier crée un objet particulier. | M1007307 p.1–6 | Java, Python, général | objet | Prioritaire : prérequis code et QCM | ANN-01 E1 Q3–4 ; ANN-00 E3 Q1 | QCM/code | M1007310 E1–2 | M1007315 | Écrire une classe, créer deux objets et suivre leurs états. |
| Attributs et méthodes d’instance | Chaque instance porte des valeurs propres ; les méthodes agissent sur celle qui reçoit l’appel. | M1007307 p.1–3,5–7 | Java, Python | classe | Prioritaire : tous les TD de code | ANN-02 E1 Q9–10 ; ANN-01 E2 Q2 | QCM/code | M1007310 E1 | M1007315 | Définir les champs avec this/self et modifier l’instance correcte. |
| Attribut et méthode de classe | Éléments liés à la classe plutôt qu’à une instance ; static Java, attribut de classe et classmethod Python. | M1007307 p.3–4,8–9 | Java, Python | classe, méthode | Importante : test classes et ANN-00 | ANN-00 E1 Q21 | QCM/code | M1007310 E1 partie 2 | M1007315 | Compter les instances sans confondre état partagé et individuel. |
| Constructeur, méthodes spéciales et conventions | Initialiser les attributs ; Java constructeur sans type de retour ; Python __init__, self et __str__ pour représentation. | M1007307 p.2–8 ; M1007324 p.1–5 | Java, Python | classe, fonction | Prioritaire : code et QCM | ANN-00 E1 Q14, E3 ; ANN-02 E1 Q3–4, E3 Q1 | QCM/code | M1007310 E1 | M1007315 | Écrire initialisation correcte, accesseur utile et représentation. |
| Prototypes, objets sans classe et classes ES6 | Une chaîne de prototypes permet la réutilisation des propriétés ; la syntaxe class ne change pas le modèle fondamental. | M1007307 p.9–19 | JS (comparaison Python/Java/C++) | classe et méthode | Importante : QCM 3 sujets | ANN-00 E1 Q8,Q12 ; ANN-01 E1 Q16 ; ANN-02 E1 Q11,Q18–19 | QCM | M1007312 | feedback relectures | Reconnaître création littérale, partage et modification dynamique. |
| Classes C++ approfondies | Structure de classe, séparation interface/implémentation, membres statiques et compilation. | M1007314 p.1–9 | C++ | classe | Facultative selon M1007288 §6 | Socle C++ présent, pas ces détails de code | non attendu en code | — | — | Savoir distinguer cette extension du socle. |

## 4. Mémoire et références

Suivre les cadres d’exécution, les références et la mutabilité avant de concevoir des objets. En Java le passage est toujours par valeur, y compris pour une référence ; Python lie le paramètre à l’objet transmis.

| Notion | Définition | Source (page) | Langage | Prérequis | Importance / justification | Annale | Type | Exercice | Correction | Compétence autonome |
|---|---|---|---|---|---|---|---|---|---|---|
| Pile, tas et cadres d’appel | La pile contient les cadres des appels et variables locales dans le modèle du cours ; le tas accueille les objets alloués dynamiquement. | M1007316 p.1–9 | Java, Python, général | appel de fonction | Prioritaire : trace et QCM | ANN-00 E1 Q15,Q20 ; ANN-02 E1 Q12–13 | QCM/trace | M1007318 E1–2 | M1007322 E1–2 | Dessiner pile, objets et liens à chaque appel. |
| Références et alias | Deux variables peuvent désigner le même objet ; affecter une référence ne clone pas l’objet. | M1007316 p.6–12,16–19 | Java, Python, JS | objet, mémoire | Prioritaire : fuites et analyse du code | ANN-00 E1 Q18 ; ANN-02 E1 Q2,Q21 | QCM/trace/code | M1007318 E2–3 | M1007322 E2–3 | Déterminer les alias, objets accessibles et effets visibles. |
| Passage de paramètres | Java copie la valeur (primitive ou référence) ; Python relie un nom local au même objet ; réaffectation locale ≠ modification de l’objet. | M1007316 p.12–16 | Java, Python, comparaison JS/C++ | références, portée | Prioritaire : TD de trace | ANN-02 E1 Q2 (lien avec alias) | QCM/trace | M1007318 E3 | M1007322 E3 | Prédire mutation contre réaffectation, expliquer défaut mutable Python. |
| Tableaux, ArrayList et tableaux multidimensionnels | Tableau de taille fixée ; ArrayList extensible, type générique d’éléments objet ; imbrications et accès aux indices. | M1007319 p.1–10 ; M1007296 p.5–8 | Java | types, boucle, référence | Prioritaire : collections des sujets et TD planning | ANN-01 E2 Q3–4 ; ANN-02 E3 Q2 | code/trace | M1007320 E1–2 | M1007323 | Créer, parcourir et contrôler indices et capacité. |
| Accessibilité et libération mémoire | Un objet inaccessible peut être collecté ; stratégies distinctes selon langages ; pas de garantie de libération des autres ressources. | M1007316 p.9,19–21 | 4 langages | pile, tas, référence | Importante : QCM sur mémoire | ANN-01 E1 Q14 ; ANN-02 E1 Q20 | QCM/trace | M1007318 E1 | M1007322 | Identifier objets accessibles et comparer GC, comptage, gestion C++. |

## 5. Vie des objets, documentation

Construction, invariant, mutabilité, égalité, copies, ressources. Le ramasse-miettes n’assure pas la fermeture immédiate d’un fichier. Documentation API et contrats traités aussi en ch.6.

| Notion | Définition | Source (page) | Langage | Prérequis | Importance / justification | Annale | Type | Exercice | Correction | Compétence autonome |
|---|---|---|---|---|---|---|---|---|---|---|
| Durée de vie et invariants | Le constructeur établit un état valide ; les opérations publiques maintiennent la propriété de cohérence ; ne plus accéder ne veut pas toujours dire destruction immédiate. | M1007324 p.1–7,11–13 | Java, Python, général | constructeur, mémoire | Prioritaire : validation E3 S2 | ANN-02 E3 Q1–2 | code/théorie | M1007327 E2,E4 ; M1007372 | M1007331 E2,E4 | Formuler invariant et coder contrôle des opérations. |
| Identité et égalité | Identité = même objet ; égalité = même valeur selon contrat. Java == références vs equals ; Python is vs ==. | M1007316 p.10–12 ; M1007324 p.7–8 ; M1007362 p.1–5 | Java, Python | références, comparaison | Prioritaire : correction de comportement et test TD | ANN-01 E1 Q10,Q18 ; ANN-02 E1 Q2 (prérequis) | QCM/trace/code | M1007327 E1 | M1007331 E1 | Comparer identité et valeur, écrire la comparaison appropriée. |
| Mutable, immuable, hash | Un objet mutable peut changer après construction ; immuable non ; état utilisé pour hash ne doit pas varier pendant présence dans collection hachée. | M1007324 p.5–8 ; M1007362 p.1–7 | Java, Python | état, égalité | Prioritaire : QCM et invariants | ANN-01 E1 Q10,Q18 ; ANN-02 E1 Q21 | QCM/code | M1007327 E2 | M1007331 E2 | Choisir mutabilité, établir invariant et éviter clé instable. |
| Copie superficielle, profonde, défensive | Une nouvelle collection peut encore référencer les mêmes objets internes ; profondeur selon mutabilité et propriété. | M1007324 p.8–11 ; M1007332 p.3–5 | Java, Python, général | alias, état | Prioritaire : QCM S2 et encapsulation | ANN-00 E1 Q18 ; ANN-02 E1 Q2,Q21, E3 Q2 | QCM/code | M1007327 E3 ; M1007334 E2 | M1007331 E3 ; M1007342 E2 | Protéger état entrant et sortant avec une copie adaptée. |
| Fin de vie des ressources | GC libère la mémoire, pas nécessairement les fichiers ; Java try-with-resources, Python with, destructeurs C++. | M1007324 p.11–13 ; M1007316 p.19–20 | Java, Python, C++, JS | durée de vie | Importante : exercice dédié et QCM GC | ANN-02 E1 Q20 (mémoire) | QCM/code | M1007327 E4 | M1007331 E4 | Distinguer fermeture explicite et destruction, coder fermeture sûre. |
| Documentation d’API | Description des opérations accessibles, leur usage, entrées/sorties, contraintes et erreurs, complémentaire au code. | M1007329 p.1–8 ; M1007336 p.1–8 | Java, Python, général | classe et contrat | Importante : TD et QCM API | ANN-01 E1 Q11 | QCM/théorie/code | M1007339 ; M1007340 ZIP | M1007343 ZIP | Écrire Javadoc/docstring utile, expliquer API sans confondre interface Java. |

## 6. Encapsulation

Protéger l’état et ne permettre que des opérations cohérentes. Une référence vers un objet mutable suffit à créer une fuite même si le champ est private.

| Notion | Définition | Source (page) | Langage | Prérequis | Importance / justification | Annale | Type | Exercice | Correction | Compétence autonome |
|---|---|---|---|---|---|---|---|---|---|---|
| Visibilité et accès | Public, private, protected et visibilité package Java ; conventions _ et name mangling Python ; JS/C++ ont leurs règles. | M1007332 p.1–10 | 4 langages | classe, attribut | Prioritaire : protection d’état et QCM | ANN-01 E1 Q2 ; ANN-02 E1 Q1–2,Q21 | QCM/code | M1007334 | M1007342 | Choisir visibilité, n’exposer que l’accès nécessaire. |
| Getters et setters sélectifs | Accéder/modifier par méthodes uniquement si opération cohérente ; pas de setter systématique. | M1007332 p.3–6 ; M1007323 p.4–5 | Java, Python | visibilité, invariant | Prioritaire : ANN-02 et Pendu | ANN-02 E1 Q1–2, E3 Q1–2 | QCM/code | M1007334 E1–2 ; M1007372 | M1007342 E1–2 | Créer méthodes utiles, empêcher modification directe des collections. |
| Encapsuler une collection et responsabilité | État et règles métier restent sous contrôle de la classe propriétaire ; prévoir ajout/retrait contrôlé et copie de sortie. | M1007332 p.3–6 ; M1007319 p.6–10 | Java, Python | copie, collection | Prioritaire : exercice complet S2 | ANN-02 E3 Q2 ; ANN-00 E1 Q18 | code/QCM | M1007334 E1–2 ; M1007372 | M1007342 E1–2 ; pas de corrigé collectif Pendu | Préserver capacité et intégrité même en cas d’exception. |

## 7. Espaces de noms

Chercher un nom dans les espaces appropriés, organiser et masquer le code d’un module ou paquetage. Enum Java : valeurs finies, type sûr et comportements associés.

| Notion | Définition | Source (page) | Langage | Prérequis | Importance / justification | Annale | Type | Exercice | Correction | Compétence autonome |
|---|---|---|---|---|---|---|---|---|---|---|
| Espaces de noms, portée et résolution | Un nom a une signification dans un espace donné ; Python local/enclosing/global/builtins, objets et modules. | M1007344 p.1–7 | Python, général | variables, fonctions | Importante : deux QCM blancs et TD | ANN-00 E1 Q13,Q16 | QCM/trace | M1007346 E1–2 | M1007353 E1–2 | Prédire résolution d’un nom, distinguer local et global. |
| Modules, import et export | Organiser le code, importer les noms nécessaires ; import Python exécute/charge module, Java import résout nom abrégé ; __all__ et point d’entrée Python. | M1007344 p.5–12 | 4 langages | portée, classes | Importante : TD, QCM | ANN-00 E1 Q16 ; ANN-01 E1 Q19 | QCM/code | M1007346 E2–3 | M1007353 E2–3 | Écrire et utiliser module/package sans import étoile systématique. |
| Énumérations Java | Type fermé de constantes nommées ; enum peut contenir champs, constructeur et méthodes ; limite les valeurs invalides. | M1007348 p.1–12 | Java | classe, validation | Importante : TD officiel spécifique ; pas observé dans sujets | Aucune question explicite identifiée | QCM/code potentiel | M1007350 | M1007354 | Définir enum simple/enrichi, parcourir values, choisir plutôt que chaînes arbitraires. |
| Pointeurs et références C++ approfondis | Pointeurs, références, opérateurs d’accès, allocation, pointeurs intelligents, règles de durée de vie. | M1007352 p.1–15 | C++ | mémoire | Facultative : approfondissement ; concepts mémoire socle au QCM | ANN-01 E1 Q14 (socle) | QCM socle, pas de code | — | — | Ne pas confondre approfondissement optionnel et mémoire générale. |

## 8. Héritage simple

Relation de spécialisation, appel du parent et redéfinition ; classes abstraites ; comparer héritage et composition.

| Notion | Définition | Source (page) | Langage | Prérequis | Importance / justification | Annale | Type | Exercice | Correction | Compétence autonome |
|---|---|---|---|---|---|---|---|---|---|---|
| Héritage simple et spécialisation | Une classe fille dérive d’un seul parent et peut enrichir ou redéfinir son comportement ; relation est-un justifiée. | M1007355 p.1–7 | Java, Python | classe | Prioritaire : code annales | ANN-01 E1 Q7 ; ANN-00 E3 Q2 | QCM/code | M1007357 E1–2 | M1007359 | Écrire extends ou parent Python, distinguer héritage de simple réutilisation. |
| Constructeurs et super | Initialiser la partie héritée avant l’état spécifique ; Java appel de constructeur parent selon règles ; Python super().__init__ si nécessaire. | M1007355 p.8–14 | Java, Python | constructeur, héritage | Prioritaire : 2 QCM S2, code | ANN-00 E1 Q14, E3 Q2 ; ANN-02 E1 Q3–4 | QCM/code | M1007357 E2 | M1007359 E2 | Écrire constructeur enfant et déterminer ordre d’initialisation. |
| Redéfinition vs surcharge | Redéfinition change implémentation d’une méthode héritée ; surcharge Java même nom signatures distinctes ; Python pas de surcharge par signatures classique. | M1007355 p.5–6 ; M1007360 p.6–12,23–24 | Java, Python, C++ | héritage, signature | Prioritaire : polymorphisme et QCM | ANN-01 E1 Q9 ; ANN-02 E1 Q8 ; ANN-00 E3 Q2 | QCM/code | M1007357 E2 ; EX-01 | M1007359 ; M1007365 | Choisir signature et appel correct, distinguer sélection statique/dynamique. |
| Classes et méthodes abstraites | Type incomplet destiné à la spécialisation ; méthodes abstraites exigent une implémentation concrète. | M1007355 p.14–18 ; M1007366 p.21–22 | Java, Python | héritage, contrat | Prioritaire : ANN-00 E3 et interfaces | ANN-00 E1 Q10,E3 Q1 ; ANN-01 E2 Q1 | QCM/code | M1007357 E2 ; EX-02 E1 | M1007359 ; M1007374 E1 | Écrire une classe abstraite, expliquer pourquoi on ne l’instancie pas. |
| Composition, agrégation, délégation | Relation contient/utilise : composition au sens fort implique propriété du composant, agrégation partage possible ; déléguer une opération au collaborateur. | M1007355 p.18–24 ; M1007366 p.19–22 ; ANN-00 E1 Q4 | général, Java, Python | classe, référence | Prioritaire : ANN-01 E3, QCM blanc et S2 | ANN-00 E1 Q1–4 ; ANN-01 E3 ; ANN-02 E1 Q5 | QCM/code/théorie | M1007357 E1 ; EX-02 E3 | M1007359 ; M1007374 | Choisir relation adaptée, conserver invariant par composition, expliquer cycle de vie (agrégation : distinction pédagogique). |

## 9. Polymorphisme

Plusieurs vues de l’objet et méthode choisie à l’exécution. La substituabilité évite les cascades de tests par type ; le contrat equals/hashCode illustre les effets d’une mauvaise redéfinition.

| Notion | Définition | Source (page) | Langage | Prérequis | Importance / justification | Annale | Type | Exercice | Correction | Compétence autonome |
|---|---|---|---|---|---|---|---|---|---|---|
| Polymorphisme d’héritage et liaison dynamique | Référence ou appel commun peut viser plusieurs objets réels ; la méthode redéfinie est sélectionnée à l’exécution. | M1007360 p.1–8 | Java, Python, C++ | héritage, redéfinition | Prioritaire : ACT-01 et 3 annales | ANN-00 E1 Q6–7,E3 ; ANN-01 E2 ; ANN-02 E2 | QCM/code | EX-01 E1–2 | M1007365 | Prédire quelle méthode s’exécute, écrire une boucle uniforme. |
| Vues multiples, type déclaré et type réel | En Java les opérations disponibles dépendent du type statique ; comportement redéfini dépend du type réel ; upcast sûr, downcast conditionnel. | M1007360 p.13–16 | Java, Python (comparaison) | polymorphisme, typage | Prioritaire : casting et refactorisation | ANN-00 E1 Q11 ; ANN-02 E2 Q1 | QCM/trace/code | EX-01 E1 | M1007365 E1 | Distinguer erreur compilation/exécution, limiter casts. |
| Substitution de Liskov | Un objet spécialisé peut remplacer le type de base sans violer les attentes valides de ses clients. | M1007360 p.3–6,16–19 ; M1007366 p.5–7 | général | héritage, invariant | Prioritaire : exercice et QCM | ANN-00 E1 Q5,E2 ; ANN-02 E1 Q6–7 | QCM/analyse/code | EX-01 ; EX-02 E2 | M1007365 ; M1007374 E2 | Détecter précondition renforcée, postcondition affaiblie, invariant cassé. |
| Duck typing et opérateurs polymorphes | Le comportement attendu prime sur le type déclaré ; méthodes spéciales Python fournissent aussi des comportements d’opérateurs. | M1007360 p.10–13 ; M1007366 p.12–18 | Python | classe, méthode | Prioritaire : explicitement ANN-02 E2 | ANN-00 E1 Q9 ; ANN-02 E2 Q2 | QCM/code | EX-01 E2 ; EX-02 | M1007365 E2 ; M1007374 | Écrire un appel commun sans isinstance, factoriser expressions. |
| Contrat equals/hashCode | Égalité réflexive, symétrique, transitive, cohérente, false pour null ; objets égaux ont même hash ; collision possible. | M1007360 p.17,19–23 ; M1007362 p.1–10 | Java | égalité, héritage, collection | Importante : gros complément et TD vie objet | Pas de question explicite identifiée sur hashCode | QCM/code | M1007327 E1–2 | M1007331 | Redéfinir ensemble equals et hashCode, éviter asymétrie et clés mutables. |

## 10. Contrats

Le comportement attendu peut être défini indépendamment de l’implémentation. Connaître pré/postconditions, invariants, interfaces Java, ABC, Protocols, duck typing et conception découplée.

| Notion | Définition | Source (page) | Langage | Prérequis | Importance / justification | Annale | Type | Exercice | Correction | Compétence autonome |
|---|---|---|---|---|---|---|---|---|---|---|
| Contrat, précondition, postcondition, invariant | Précondition : exigence à l’appel ; postcondition : garantie après appel valide ; invariant : cohérence permanente de l’objet observable. | M1007366 p.2–7 | général | invariant, méthode, LSP | Prioritaire : LSP et exercice FIFO | ANN-00 E2 ; ANN-02 E1 Q6–7,E3 | QCM/théorie/code | EX-02 E2 | M1007374 E2 | Formuler contrat et coder contrôle/exception, écrire tests limites. |
| Interface Java et polymorphisme | Type exprimant des opérations attendues ; une classe implements, plusieurs interfaces possibles ; interface peut avoir méthodes default. | M1007366 p.7–12 | Java | classe, contrat | Prioritaire : deux exercices S1, S2 | ANN-00 E1 Q10 ; ANN-01 E2,E3 ; ANN-02 E1 Q14,E2 Q1 | QCM/code | EX-02 E1,E3 | M1007374 E1,E3 | Déclarer interface, implémenter, collection du type interface, appeler. |
| ABC, Protocol et duck typing | Python peut utiliser contrat implicite, classe abstraite formelle ou Protocol structurel principalement vérifié par type-checker. | M1007366 p.12–18 ; M1007375 p.8–13 | Python | duck typing, héritage | Prioritaire : alternatives acceptées dans S1 | ANN-01 E2 Q1 ; ANN-02 E2 Q2 | QCM/code | EX-02 ; EX-01 E2 | M1007374 ; M1007365 | Choisir le mécanisme demandé, écrire comportement compatible. |
| Interface vs classe abstraite | Interface spécifie un rôle ; classe abstraite peut mutualiser état et implémentation ; pas de multi-héritage de classes en Java. | M1007366 p.21–22 ; M1007355 p.14–18 | Java, Python | contrats, héritage | Prioritaire : conception annales | ANN-00 E1 Q10,E3 ; ANN-01 E2,E3 | QCM/code | EX-02 E1 | M1007374 | Justifier rôle ou base commune, sans modèle artificiel. |
| ISP, inversion de dépendance et injection | Segmenter les interfaces en contrats ciblés, faire dépendre le client d’une abstraction, fournir le collaborateur à l’extérieur. | M1007366 p.19–24 | Java, Python, général | interface, composition | Prioritaire : refactoring ANN-01 E3 ; TD E3 | ANN-01 E1 Q5,E3 ; ANN-02 E1 Q5,E2 | QCM/code/analyse | EX-02 E3 | M1007374 E3 | Refactoriser service, créer interface et implémentation, injecter et déléguer. |

## 11. Héritage multiple

Python : MRO et diamant, mixins/protocols ; C++ : ambiguïté et héritage virtuel ; Java : interfaces multiples et composition.

| Notion | Définition | Source (page) | Langage | Prérequis | Importance / justification | Annale | Type | Exercice | Correction | Compétence autonome |
|---|---|---|---|---|---|---|---|---|---|---|
| Héritage multiple, diamant et MRO C3 | Plusieurs parents possibles en Python/C++ ; diamant crée ambiguïtés ; Python linéarise les classes selon MRO C3, super suit cet ordre. | M1007375 p.1–8,13–15 | Python, C++ | héritage simple, polymorphisme | Importante : QCM session 2 et TD | ANN-02 E1 Q16–17 ; ANN-00 E1 Q17 | QCM/code Python | M1007377 E1–2 | MAN-01 (non localisé) | Tracer une hiérarchie, prédire méthode et comprendre virtual base C++. |
| Mixins et Protocols | Un mixin ajoute une capacité ciblée ; Protocol décrit comportement structurel sans exiger héritage nominal. | M1007375 p.8–13 | Python | interface, héritage | Importante : cours/TD ; QCM MRO | ANN-02 E1 Q16–17 (notions connexes) | QCM/code | M1007377 E1,E3 | MAN-01 | Expliquer combinaison de capacités et préférer petits rôles. |
| Alternatives Java et composition | Java hérite d’une seule classe mais implémente plusieurs interfaces ; composition isole les responsabilités. | M1007375 p.15–25 | Java | interface, composition | Importante : code de conception fréquent | ANN-02 E1 Q14–16 ; ANN-01 E3 | QCM/code | M1007377 E3 ; EX-02 E3 | MAN-01 ; M1007374 E3 | Transposer un modèle à héritage multiple en interfaces/composition. |

## 12. Bien programmer objet

Titre visible sans ressource au 26/12 ; bonnes pratiques déjà traitées aux chap. 1, 8–11. Ne pas l’exclure par défaut.


## 13. Coder avec une IA générative

Titre visible sans ressource au 26/12 ; ne pas supposer le programme ni son évaluation.


## Exemples courts [SYNTHESE]

Ces exemples originaux servent uniquement à clarifier les notions, pas de nouveaux TD ni des corrections officielles.

**Référence et alias (ch.4, M1007316 p.12–16)** : en Python, si a = [1], b = a puis b.append(2), a vaut [1, 2]. Si b = [3] ensuite, a reste [1, 2]. La seconde affectation change b, pas la liste désignée par a.

**Encapsulation (ch.5–6, M1007332 p.3–6)** : si un objet Budget conserve une liste interne, renvoyer cette même liste permet de la modifier sans contrôle. Renvoyer une copie indépendante lorsque les éléments sont immuables, ou une copie adaptée aux éléments mutables ; ajouter des opérations validées.

**Polymorphisme (ch.9–10, M1007360 p.1–8, M1007366 p.7–10)** : une interface Action déclare execute(). Les classes concrètes implémentent execute() différemment. Le client parcourt des Action et appelle execute(), sans tester le type de chaque objet.

**Contrat (ch.10, M1007366 p.5–7)** : pour un compteur borné entre 0 et 10, un constructeur valide la valeur initiale, increment vérifie la borne avant modification, et l’état reste inchangé lorsqu’un incrément est interdit.

## Limites
La carte couvre les supports écrits publiés et les exemples/TD, pas les banques protégées, ni le contenu audiovisuel intégral, ni les chapitres 12–13 non publiés. Les notions sont regroupées par compétence : ce n’est pas une reproduction page à page des PDF. Les quatre approfondissements optionnels C++/JS sont référencés sans les élever au rang de requis.
