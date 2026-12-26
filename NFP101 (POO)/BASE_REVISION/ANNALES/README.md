# Annales — observations vérifiées

Les trois PDF suivants étaient déjà dans le dépôt. Leurs pages, consignes, titres et questions ont été examinés ; les fichiers ont été récupérés sans changement et leurs empreintes Git vérifiées. On ne reproduit ni les sujets ni leur contenu textuel intégral ici.

| ID | Sujet | Pages | QCM | Exercices non QCM (barème affiché) | Correction |
|---|---|---:|---|---|---|
| ANN-00 | [Exemple, 10/01/2026](../../sujet-0-nfp101.pdf) | 9 | 21, total annoncé 7 pts | E2 analyse LSP (barème non explicite) ; E3 code héritage/polymorphisme (6+4+4 pts) | COR-00 [signalé](https://par.moodle.lecnam.net/mod/resource/view.php?id=1007285), non lu |
| ANN-01 | [Session 1, 31/01/2026](../../exam-nfp101-2026-1.pdf) | 9 | 21, 7 pts | E2 polymorphisme d'interface (7) ; E3 couplage/composition (7) | COR-01 [signalé](https://par.moodle.lecnam.net/mod/resource/view.php?id=1007399), non lu |
| ANN-02 | [Session 2, 25/04/2026](../../exam-nfp101-2026-2.pdf) | 10 | 21, 7 pts | E2 code Java et Python (6) ; E3 encapsulation et invariants (8) | Non localisé |

[ANNALE] Les deux sessions réelles sont des épreuves de deux heures, avec documents papier autorisés, calculatrice interdite et équipements communicants rangés et éteints (p. 1). Chaque QCM peut avoir plusieurs réponses correctes ; grille à la dernière page. Les barèmes globaux des sessions réelles totalisent 21 points **indicatifs**, pas un barème de conversion sur 20 confirmé. Aucun détail de cotation par proposition ou pénalité n'est imprimé dans ces sujets. Ne rien présumer pour 2027.

[ANNALE] Le sujet exemple se présente explicitement comme représentatif, mais n'a pas été utilisé en session réelle. Son QCM porte 7 pts et le titre de la Q5 comporte 4 pts, tandis que E3 affiche déjà 14 pts. Ce barème est ambigu ; ne pas corriger ou reconstruire un total.

## Lecture par sujet

**ANN-00** (p. 1–5 QCM ; p. 5–7 E2 ; p. 7–8 E3).
- QCM : dépendances, héritage/composition, contrat de sous-typage, appel polymorphe, objets/mémoire, Python et JavaScript, mécanisme C++, espace de noms, visibilité et partage.
- Analyse : vérifier la substituabilité d'une classe spécialisée lorsqu'une opération du parent devient conditionnelle.
- Code : déduire une base commune, spécialiser une classe, construire une collection hétérogène de sous-types et appeler une opération de façon uniforme. Java ou Python explicitement proposé pour Q1/Q2 ; Q3 programme principal cohérent avec le langage choisi.
- Pièges [SYNTHESE] : éviter de confondre héritage syntaxique et contrat ; initialiser la partie parent ; ne pas tester systématiquement les classes concrètes.

**ANN-01** (p. 2–5 QCM ; p. 5–7 E2 ; p. 7–8 E3).
- QCM : concepts classiques, types statiques/dynamiques, compilation et types Java, immutabilité Python/Java, gestion mémoire C++, prototypes JS.
- E2 : déclarer un contrat opérationnel, implémenter une classe avec son état, gérer une collection d'objets polymorphes et effectuer une mise à jour par appel uniforme. Java ou Python au choix (ABC, Protocol ou duck typing acceptés expressément dans ce sujet).
- E3 : reconnaître un couplage aux formats concrets ; extraire une interface et une implémentation ; déléguer à un collaborateur interchangeable. Code de départ Java ; choix alternatif non exprimé.
- Pièges [SYNTHESE] : respecter exactement signatures, paramètres et règles métier ; ne pas réintroduire de traitements par type ; permettre de remplacer le collaborateur.

**ANN-02** (p. 2–5 QCM ; p. 5–8 E2 ; p. 8–9 E3).
- QCM : protection d'objets mutables, ordre des constructeurs, redéfinition, substituabilité et postconditions, pile/tas, MRO, héritage multiple, prototypes, runtime.
- E2 : corriger l'approche à tests de types et casts. Une partie Java (3 pts) et une partie Python (3 pts) sont toutes les deux posées : ne pas se préparer comme si le choix unique de langue était assuré.
- E3 : deux classes avec validation d'état individuel, contrainte sur une collection, opérations d'ajout/retrait, encapsulation et représentation textuelle. Q1 (4 pts) indique Java ou Python ; Q2 (4 pts) doit rester cohérente avec Q1.
- Pièges [SYNTHESE] : sécuriser les références mutables dès la construction et dans les accesseurs ; ne pas modifier la collection en cas d'échec de validation ; le polymorphisme doit permettre une extension sans changer le client.

## Comparaison

| Dimension | Exemple | Session 1 | Session 2 |
|---|---|---|---|
| QCM multi-réponses | Oui | Oui | Oui |
| Contrats / héritage | LSP et spécialisation | Contrat d'interface | LSP/postconditions au QCM |
| Appels polymorphes | Collection de sous-types | Interface et collection | Java + duck typing Python |
| Conception | Couplage au QCM | Composition, délégation | Refactorisation sans tests de types |
| Encapsulation | Référence mutable au QCM | QCM, état de classe | QCM + exercice complet |
| Langages de programmation | Java/Python dans E3 | Java/Python E2 ; E3 Java fourni | Java ET Python E2 ; choix Q1 E3 |

**[DEDUCTION]** Le polymorphisme et la conception orientée contrat reviennent dans les trois sujets. L'encapsulation progresse jusqu'à un exercice entier. En revanche, la preuve ne permet pas de prédire une répartition identique en janvier 2027.

La [matrice CSV](../MATRICE_ANNALES.csv) recense 63 questions QCM + 18 questions/sous-questions non QCM. Le champ `points` reste vide lorsqu'aucun point individuel incontestable n'est indiqué. Les barèmes d'exercice ou de groupes sont notés en observation pour éviter les doubles comptes. Les références aux corrections signalées ne signifient pas que ces corrections ont été consultées.
