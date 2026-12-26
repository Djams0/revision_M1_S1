# Rapport d'audit — NFP101
Date : 26 décembre 2026. Verdict : **NON CONCLUANT** vis-à-vis du périmètre Moodle, base provisoire exploitable pour repérer les sujets déjà disponibles mais insuffisante comme source de vérité définitive.

## Périmètre et preuves

- Dépôt `Djams0/revision_M1_S1` : branche principale `main`, public, dossier `NFP101 (POO)` préexistant (README et trois PDF). Aucune suppression, déplacement ou réécriture de l'existant.
- Programme public NFP101 : PUB-01, fiche mise à jour le 18/12/2026, rubriques « Compétences » et « Programme ».
- Calendrier officiel prévisionnel : PUB-02, version du 17/12/2026, p. 5/6.
- Trois sujets : ANN-00/01/02, copiés temporairement pendant l'analyse ; extraction textuelle, vérification visuelle de la structure de 28 pages, comparaison des empreintes Git des PDF avec les blobs source. Aucun nouveau PDF ajouté.
- GIT-01 : guide préexistant lu ; source secondaire pour les liens Moodle et l'hypothèse concernant un devoir.
- Moodle : le 26/12/2026 l'accès au cours a présenté un formulaire SSO ; la connexion a abouti à une erreur générique (« Une erreur a eu lieu lors du traitement de votre demande. »). Le périmètre actuel n'a pas pu être affiché. Aucun QCM évalué lancé, aucun devoir modifié, aucun message envoyé. Pas de nouvelle tentative automatique après le défaut.
- Liens Moodle signalés : 3 sujets déjà représentés par copies Git (identité Moodle à contrôler), 2 corrigés, 2 exercices et une discussion ; aucun de ces liens privés n'a été vérifié individuellement après échec SSO.

## Statistiques réelles

| Mesure | Nombre |
|---|---:|
| Entrées distinctes de l'index (dont 1 espace Moodle) | 12 |
| Entrées effectivement lues et analysées | 6 |
| Sources publiques institutionnelles | 2 |
| Guide Git préexistant lu | 1 |
| Sujets analysés | 3 (2 sessions réelles + 1 exemple) |
| Pages des sujets | 28 |
| QCM individuels analysés quant aux thèmes (pas les solutions officielles) | 63 |
| Exercices non QCM des annales | 6 |
| Questions/sous-questions non QCM référencées | 18 |
| Lignes de matrice | 81 |
| Corrigés officiels effectivement lus | 0 |
| Sections, supports actuels, TD actuels, vidéos, QCM Moodle, annonces ou forums effectivement consultés | 0 |
| Entrées index non analysées | 6 |

Le nombre total de ressources Moodle est **inconnu** ; 6/12 décrit les entrées identifiées dans ce périmètre partiel, pas un taux de couverture du cours. Les questions d'annale sont cartographiées, non corrigées.

## Contradictions et limites

- Le calendrier reste prévisionnel, convocation à confirmer.
- Le catalogue institutionnel évoque devoirs + examen, tandis que GIT-01 rapporte un devoir de novembre facultatif. Vérifier FOR-01, le règlement de l'UE et les autres devoirs.
- Les barèmes d'annales ne permettent pas d'inférer la notation actuelle. Le sujet exemple a des indications incohérentes/ambiguës ; ne pas reconstituer de points.
- Ne pas interpréter le choix Java/Python d'un exercice comme option universelle : session 2 impose les deux dans E2.
- Les corrigés, les chapitres réels, la nomenclature du professeur, la couverture précise du QCM et les règles 2027 n'ont pas été vérifiés.

## Conclusions pédagogiques provisoires

Les QCM abordent les quatre langages et les mécanismes conceptuels. Les exercices de code des trois sujets réinvestissent la construction de classes, les contrats et la sélection dynamique. La composition et la délégation réduisent le couplage ; l'encapsulation et les invariants portent une partie importante de la deuxième session. L'objectif est de savoir lire, raisonner, écrire et expliquer du code sans exécution, autant en Java qu'en Python.

## Checklist de contrôle

### Audit des ressources

- [ ] Toutes les sections Moodle examinées — accès SSO non obtenu.
- [ ] Tous les chapitres identifiés — carte conceptuelle uniquement.
- [ ] Tous les supports actuels inventoriés et analysés — inconnus.
- [ ] Exemples de code actuels étudiés — seuls ceux des trois sujets ont été lus.
- [ ] Exercices et corrections associés — deux corrigés signalés, aucun consulté.
- [ ] QCM Moodle accessibles analysés — non ; 63 questions historiques cartographiées.
- [ ] Annonces et forums consultés — non.
- [x] Trois annales connues du dépôt analysées ; les autres restent à rechercher dans Moodle.
- [x] Ressources non consultées et blocage explicitement signalés dans l'index.

### Fiabilité pédagogique

- [x] Date, durée, type et lieu vérifiés via calendrier prévisionnel.
- [ ] Modalités précises officielles de 2026-2027 vérifiées — non.
- [x] Informations anciennes séparées des données publiques actuelles ; éléments non confirmés signalés.
- [x] 81 entrées relient questions, notions, pages et références de corrections signalées.
- [ ] Chapitres Moodle et notions facultatives/exclues confirmés — non.
- [x] Langages et exigences historiques distingués.
- [x] Priorités provisoires justifiées par sujets et programme public.
- [x] Synthèses distinguées des documents officiels, sources indiquées, aucune correction inventée.

### Git et conservation

- [x] Structure sous le dossier NFP101 existant ; nouveau contenu textuel uniquement.
- [x] Index et matrice CSV structurés ; liens internes relatifs.
- [x] Aucun document privé nouveau ni identifiant d'authentification inclus ; règle d'ignorance des ressources privées.
- [ ] Validation de la PR par le propriétaire — non effectuée ; ne pas fusionner.
- La création de la branche, du commit et de la PR est à vérifier dans les métadonnées Git après publication ; la PR doit rester en brouillon tant que Moodle n'est pas analysé.

## Conditions pour changer le verdict

1. Obtenir l'accès au SSO et inventorier les sections et ressources imbriquées.
2. Lire/analyser toutes les ressources accessibles, en particulier annonces, consignes 2026-2027, corrections officielles, TD, QCM déjà corrigés et sujets antérieurs.
3. Relier chaque notion de la carte aux vrais chapitres et pages ; compléter les exigences par langage et les exclusions éventuelles.
4. Mettre à jour statistiques et matrice avec toutes les annales, corrections et éventuelles contradictions ; vérifier le barème.
5. Contrôler à nouveau la sécurité de diffusion, les liens, l'intégrité de la base et la comparaison Git. Ne présenter la base comme définitive que lorsque les sources essentielles sont effectivement vérifiées.
