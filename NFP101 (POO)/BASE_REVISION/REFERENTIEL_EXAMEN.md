# Référentiel examen NFP101 — provisoire, pas de validation exhaustive

## Modalités et incertitudes

| Question | Ce qui est établi | Provenance / statut |
|---|---|---|
| Date et lieu | 30/01/2027, 9 h–11 h, amphi Jean Prouvé ; écrit présentiel 2 heures | [CNAM PUBLIC] PUB-02, p. 5, MAJ 17/12/2026 ; calendrier prévisionnel |
| Valeur UE | 6 ECTS indiqués au catalogue | [CNAM PUBLIC] PUB-01 |
| Validation et coefficients | Le catalogue institutionnel mentionne des devoirs de programmation et une épreuve finale d'analyse/réflexion, sans pondération détaillée | [CNAM PUBLIC] PUB-01 ; [A CONFIRMER] consignes actuelles, seuil propre UE/compensation, coefficients |
| Documents, matériel | Anciennes sessions : papier autorisé ; calculatrice interdite ; électronique communicante éteinte/rangée | [ANNALE] ANN-01/02 p. 1 ; [A CONFIRMER] pour 2027 |
| Forme | 21 QCM avec un ou plusieurs choix corrects + deux exercices non QCM sur chacun des trois sujets | [ANNALE] ANN-00/01/02 ; [A CONFIRMER] format actuel |
| Cotation QCM | 7 pts globaux historiques, pas de règle explicite de pénalité/score par choix dans les sujets | [ANNALE] ; [A CONFIRMER] intégralité des règles actuelles |
| Barèmes | Sessions réelles : 7+7+7 puis 7+6+8, indiqués à titre indicatif ; total brut 21, normalisation inconnue. Blanc ambigu | [ANNALE] ; aucune conversion sur 20 inventée |
| Langages autorisés | S1 E2 : Java OU Python (3 formes possibles en Python) ; S2 E2 : deux volets Java ET Python ; S2 E3 Q1 choix Java/Python. S1 E3 code fourni Java sans choix explicite. | [ANNALE] ANN-01 E2/E3, ANN-02 E2/E3 ; [A CONFIRMER] consignes 2027 |
| Code sur papier | Les sujets demandent du code de classe/méthodes ou fragments et parfois une justification. Donner exactement les signatures et le périmètre demandés. | [ANNALE] ANN-00 E2/E3, ANN-01 E2/E3, ANN-02 E2/E3 ; précision de notation et tolérance syntaxique inconnues |
| Chapitres obligatoires ou exclus | Le programme public confirme les concepts fondamentaux et quatre langages (Java/Python systématiques, C++/JS ponctuels) ; aucune exclusion vérifiée | [CNAM PUBLIC] PUB-01 ; [A CONFIRMER] Moodle |

**Divergence à éclaircir :** GIT-01, le guide préexistant, rapporte un devoir annoncé en novembre facultatif et hors évaluation, avec lien FOR-01. PUB-01 décrit en général une évaluation prenant en compte des devoirs et un examen final. Ce n'est pas forcément contradictoire (une activité précise peut être facultative), mais ni la pondération exacte ni le caractère facultatif du devoir ne sont confirmés pour 2026-2027. Ne pas traiter le guide Git comme une annonce officielle.

## Compétences indispensables selon les preuves disponibles

| Priorité provisoire | Capacité à vérifier seul | Preuves |
|---|---|---|
| P1 | Écrire une classe complète : état, constructeur cohérent, paramètres et méthodes métier ; reconnaître classe/instance et membre statique | ANN-00 E3 ; ANN-01 E2 ; ANN-02 E3 |
| P1 | Protéger les invariants, raisonner sur aliasing, copies, mutabilité et accès contrôlé | ANN-00 QCM 18 ; ANN-02 QCM 1,2,21 et E3 |
| P1 | Écrire un parent et un enfant ; initialiser et redéfinir proprement ; déterminer la méthode effectivement appelée | ANN-00 E3 ; ANN-02 QCM 3,4,8 |
| P1 | Définir un contrat, une interface et une implémentation ; traiter plusieurs types via une liste et des appels uniformes | ANN-01 E2 ; ANN-02 E2 ; ANN-00 E3 |
| P1 | Expliquer LSP, précondition, postcondition et invariant ; repérer une violation de contrat | ANN-00 E2 ; ANN-02 QCM 6,7 et E3 |
| P1 | Identifier un couplage fort ; extraire une responsabilité et déléguer à un collaborateur échangeable sans tests de type | ANN-01 E3 ; ANN-02 E2 ; ANN-00 QCM 1–6 |
| P2 | Java/Python : types, syntaxe, statique/dynamique, constructeur, visibilité, collections, modules/packages, `self`, `super`, `__init__` | PUB-01 ; ANN-00/01/02 E1 ; ANN-01/02 E2/E3 |
| P2 | C++ et JavaScript : reconnaître les différences de mémoire, héritage multiple, résolution dynamique et prototypes ; lire les notions de QCM | PUB-01 ; ANN-00 QCM 7,8,12,15,17 ; ANN-01 QCM 8,14,16 ; ANN-02 QCM 11,15,16,18–20 |

[DEDUCTION] Niveau minimal de maîtrise **opérationnel**, pas une garantie de 10/20 : comprendre les consignes, savoir écrire/prévoir du code simple sans aide, maîtriser encapsulation + interfaces + composition en Java et Python, justifier les QCM avec exemples/contre-exemples. Aucun calcul de note minimale fiable sans barème officiel. Pour augmenter la marge de sécurité, ajouter la résolution de cas complexes (héritage multiple/variance), l'analyse des pièges inter-langages et la lecture de code où le type déclaré diffère du type réel.

## Pièges

- Ne pas supposer que le QCM est à réponse unique. La grille ancienne admet plusieurs réponses.
- Ne pas assimiler `private` ou `final` à l'immuabilité du référent ; une collection mutable exposée fragilise les invariants.
- Ne pas confondre la surcharge avec le choix dynamique d'une redéfinition.
- Ne pas modifier le type réel d'un objet par un cast de référence ; ne pas fonder le client sur les classes concrètes si le contrat suffit.
- Ne pas choisir l'héritage uniquement pour réutiliser du code. Expliquer le contrat et la relation.
- Ne pas négliger Python en choisissant Java comme seul langage d'écriture (S2 demandait les deux).
- Distinguer modèle de mémoire pédagogique et détail d'implémentation. En C++, RAII est déterminant ; pas seulement libération manuelle. En Python, la MRO C3 respecte des contraintes de linéarisation, pas simplement un parcours en profondeur. Clarifier les termes exacts des QCM ambigus via les corrigés avant mémorisation.

Voir la [carte de notions](COURS/README.md), les [annales](ANNALES/README.md) et la [matrice](MATRICE_ANNALES.csv). Le référentiel sera révisé après consultation de Moodle et des corrigés ; aucune information marquée à confirmer ne devient certaine par répétition.
