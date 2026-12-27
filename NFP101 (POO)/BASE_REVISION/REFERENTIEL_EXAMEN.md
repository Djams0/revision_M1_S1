# Référentiel examen NFP101 — au 27 décembre 2026

## 1. Modalités et hiérarchie des preuves

| Sujet | Statut | Source |
|---|---|---|
| Première session | **[OFFICIEL] 30 janvier 2027, 9 h–11 h**, deux heures, examen écrit en salle, Jean Prouvé à Paris ; convocation à vérifier | ANN-OFF, 10/12/2026 ; FOR-02, 23/11/2026 ; PUB-02 p. 5 |
| Identité | [OFFICIEL] pièce d'identité physique, une photo ne suffit pas | ANN-OFF |
| Documents | [OFFICIEL] papier imprimé ou manuscrit autorisé (cours, notes, fiches) | FOR-02, réponse du 10/12 ; ANN-OFF |
| Structure | [OFFICIEL] 3 exercices : un QCM du genre tests de chapitres et deux exercices du genre TD | FOR-02, 23/11 |
| Langages | [OFFICIEL] Python ou Java imposé ou au choix ; C++ et/ou JS au QCM, aucun exercice de code dans ces deux derniers | FOR-02, 23/11 |
| Rédaction sur papier | [OFFICIEL] code et compréhension Java/Python, explication des concepts ; entraînement sur papier nécessaire | FOR-02 ; M1007288 §3 |
| Devoir Pendu | [OFFICIEL] facultatif, non pris en compte dans l'évaluation ; retour pédagogique | FOR-01, 25/11 ; ACT-01, 7/12 et 14/12 |
| Optionnels | [OFFICIEL] approfondissements optionnels C++ et JS pas évalués (M1007304, M1007305, M1007314, M1007352) ; leurs concepts traités dans le socle restent au programme | M1007288 §6 ; FOR-02 |
| Seconde session | [OFFICIEL] 5–10 avril 2027 ; 10 avril seulement probable ; absents ou non-validés de la première session admis | ANN-OFF |
| Calculatrice et matériel communicant | [ANNALE] interdits / éteints et rangés en 2025–2026 ; [A CONFIRMER] consignes exactes 2027 | ANN-01 et ANN-02 p. 1 |
| QCM | [ANNALE] 21 questions, 7 points indicatifs, vrai/faux, une ou plusieurs bonnes réponses ; grille séparée. Les tests Moodle suivent aussi le choix unique ou multiple | ANN-00/01/02 ; M1007295, M1007302, M1007312 |
| Validation de l’UE | **[CNAM PUBLIC] 10/20 minimum par UE et aucune compensation** entre modules du Master SIBI HTT. | PUB-03, rubrique Modalités d’évaluation |
| Barème | [A CONFIRMER] points 2027, règle de correction partielle, pénalités et éventuelle pondération des tests ; aucune formule spécifique confirmée par le professeur | FOR-02 ; M1007288 §2 ; anciennes annales |
| Niveau de détail | [ANNALE] le préambule du corrigé S1 indique que sa rédaction est beaucoup plus détaillée qu'attendu des candidats ; ne garantit aucune tolérance syntaxique en 2027 | COR-01 p. 1 |
| Périmètre | [OFFICIEL] chapitres 1 à 11 publiés et TD associés ; titres 12–13 visibles sans contenu au 27/12 ; aucune exclusion générale de ces titres annoncée | MOODLE-01, ACT-01 |

**Contradiction apparente à ne pas masquer :** M1007288 est daté du 04/09/2025 et décrit une évaluation principalement via examen plus une petite part de devoirs. L'annonce actuelle FOR-01 précise que le devoir proposé le 25/11/2026 est non évalué. La vidéo M1007287, également de la présentation 2025, évoque elle aussi des devoirs à faible pondération : ne pas la prendre pour une consigne récente. Priorité à cette annonce pour le devoir Pendu. Cela ne démontre ni un coefficient d'examen de 100 %, ni une note éliminatoire, ni l'absence de toute autre activité évaluée. Les huit tests revérifiés le 27/12 affichent la meilleure note et 4 tentatives, sauf héritage multiple (7) ; les tests déjà relus sont consignés dans les exercices. Ces modalités internes ne prouvent pas une part dans le résultat UE.

Les trois sujets historiques ont 21 QCM et deux exercices ; les deux sessions réelles affichent des totaux indicatifs de 21 points. Aucun mode officiel de conversion sur 20 ni cotation par proposition n'est donné. Le blanc a un barème ambigu (voir annales). Ne pas bâtir un objectif chiffré sur ces totaux.

## 2. Socle minimal de compétences [DEDUCTION]

Pour viser la validation, sans garantir une note :

1. Lire une classe : attributs d'instance ou de classe, constructeur, méthodes, visibilité ; écrire une petite classe complète dans les deux langages. (M1007307 p.1–9, M1007310/M1007315)
2. Prédire la sortie et tracer un objet : distinction identité/égalité, alias, passage de référence par valeur en Java, affectations Python, mutation et réaffectation ; savoir dessiner pile et tas. (M1007316, M1007318/M1007322)
3. Créer un objet cohérent et protéger ses invariants : validation dans le constructeur et les méthodes, copie défensive, ne pas donner des setters ou getters sans raison, collections et exceptions. (M1007324, M1007332, M1007334/M1007342, M1007372)
4. Écrire une classe fille avec constructeur correctement chaîné, redéfinir avec la bonne signature, distinguer surcharge, redéfinition et liaison dynamique. (M1007355, M1007357/M1007359)
5. Utiliser un type parent/interface en Java et un comportement commun en Python : parcours de collection et appel de méthode sans branche par sous-type ; expliquer substituabilité. (M1007360, EX-01/M1007365, EX-02/M1007374)
6. Résoudre une petite conception : choisir entre héritage, composition et délégation ; isoler le contrat et rendre le collaborateur interchangeable. Identifier préconditions, postconditions, invariants et responsabilité. (M1007355, M1007366, ANN-01 E3)
7. Répondre aux QCM sur distinctions des langages : Java statique et C++ statique, Python/JS dynamiques, prototypes JS, C++ mémoire/virtual/héritage multiple, Java packages/interfaces, Python portée/MRO/mutabilité. (M1007296, M1007307, M1007316, M1007344, M1007375)

**Pour viser une marge de sécurité :** écrire les deux langages sans aide, justifier les choix et les cas limites ; maîtriser le contrat equals/hashCode, la résolution MRO, les protocoles/ABC, l'inversion de dépendance et ISP, le cycle de vie des ressources, les enums et la documentation ; ne pas limiter les révisions aux annales disponibles.

## 3. Langages — exigences concrètes

| Langage | Être capable de... | Erreurs à éviter |
|---|---|---|
| Java | class, champs privés, constructeur sans retour, static, extends, super, abstract, interface, implements, @Override, List/ArrayList, validation et exceptions, equals/hashCode, types/visibilité, enum, package/import | croiser type déclaré et objet réel ; omettre l'initialisation parent ; confondre == et equals, final et immutabilité profonde ; confondre tableau taille fixe et ArrayList |
| Python | classes, __init__, self, attributs d'instance / classe, @classmethod, __str__, __eq__, listes/dicts, super(), duck typing, ABC/Protocol selon consigne, exceptions et modules | propriété confondue avec champ de classe ; muter une liste partagée, arguments par défaut mutables, oublier self, return, indentation, is vs ==, ordre MRO simplifié à tort |
| C++ | comprendre typage, gestion de la mémoire, références/pointeurs, objets, virtual, héritage multiple et diamant ; concepts seulement au QCM | considérer tous les objets sur le tas, toutes les méthodes virtuelles ou le GC comme automatique |
| JavaScript | distinguer prototypes, objets littéraux, classes ES6 comme syntaxe sur prototypes, dynamisme, typage et références | assimiler classes JS à Java ; supposer que les prototypes disparaissent avec ES6 |

[SYNTHESE] Le code manuscrit doit satisfaire explicitement l'interface et les règles métier. Définir les attributs, signatures, initialisation, contrôle des cas invalides, valeur de retour, appels et collection ; ne pas ajouter de milliers de lignes ou de décorations de code. Lorsqu'une question demande seulement un changement ciblé, ne pas réécrire inutilement le code fourni. Les corrigés officiels donnent des modèles et non une garantie de notation.

## 4. Pièges récurrents dans les annales

- [ANNALE] ANN-00 E2, COR-00 p.2 : la classe fille ne doit pas renforcer les préconditions du parent ni introduire un comportement incompatible.
- [ANNALE] ANN-01 E2/E3, COR-01 p.3–15 : déclarer un contrat et faire dépendre la collection/le client du contrat, pas des classes concrètes ; injecter et déléguer au collaborateur.
- [ANNALE] ANN-02 E2 : supprimer les tests de type/casts inutiles en Java et Python. E3 : état valide, collection protégée et borne globale. Corrigé non localisé.
- [ANNALE] QCM : plusieurs réponses possibles, confusions entre API et interface Java, classes et prototypes, immutabilité et constance de référence, pile et tas, type statique et dynamique. COR-01 p.1–2 fournit une grille et quelques explications.
- [SYNTHESE] Un getter renvoyant une liste interne peut contourner une validation ; une copie superficielle ne protège pas les objets mutables imbriqués. Private seul ne garantit pas l'encapsulation.
- [SYNTHESE] En Python super() suit le MRO ; l'ordre de recherche en diamant n'est pas simplement « gauche à droite » pour une hiérarchie arbitraire.

Voir la [cartographie précise](COURS/README.md) et la [matrice question → support/TD/correction](MATRICE_ANNALES.csv). Les priorités ne sont ni des points ni une exclusion des notions non rencontrées.

## Actualisation du 27/12

ANN-OFF et FOR-02 relus : aucune nouvelle annonce sur l'horaire, les coefficients, les pénalités, les réponses partiellement correctes ou le matériel électronique. Les chapitres 12–13 restent vides. La transcription de M1007287 confirme que l'épreuve demande d'appliquer les concepts et de lire/critiquer/écrire Java et Python plutôt que recopier un support ; la présentation est ancienne, les précisions du forum 2026 prévalent. Les vidéos M1007293, M1007361 et M1007369 mettent particulièrement l'accent sur le polymorphisme, le contrat et le style objet. Voir [apports vidéo et précisions techniques](COURS/README.md#apports-des-vidéos--lecture-ciblée-du-27122026).
