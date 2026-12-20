# Audit Moodle — 20 décembre 2026
Périmètre : [NFE101 2026-27 S1](https://par.moodle.lecnam.net/course/view.php?id=30530), cours connecté. Inventaire de l'ensemble des sections visibles, énoncé et dépôt vérifiés, forum des annonces et discussions du projet examinés. Les PDF téléchargés ont fait l'objet d'extraction textuelle ; les ressources non textuelles et les enregistrements ne sont pas exhaustivement audités. Aucune ressource protégée n'est redistribuée (liens et notes seulement).

## Constat
- Le module prépare à l'intégration de schémas, contraintes, données, Web sémantique, ERP, échanges et patterns. Moodle annonce un projet avec soutenance et un écrit, autres modalités selon les enseignants ; 4–5 h/semaine indicative.
- L'annonce et le calendrier sont concordants, l'erreur 2027 a été rectifiée le 14/12.
- Le TP de référence utilise RH et projets, 4 tables regroupées dans une seule base SQL ; MySQL de démonstration, autre SGBD autorisé. Modèle conceptuel indépendant du stockage. Le TP présente aussi l'export R2RML et une extension multi-source optionnelle, non nécessaire au mini-projet.
- Le TP1 est la traduction langage/graphe/Turtle. Le TP2 explore l'inférence RDFS. Le TP3 présente Protégé, classes, propriétés et un raisonneur général (HermiT par exemple) ; pour le projet c'est le raisonneur Ontop. TP4 fait pratiquer SELECT, filtres, motifs, mises à jour et CONSTRUCT sur graphe statique ; mini-projet impose uniquement les trois catégories de SELECT.
- Attention pédagogique : une propriété directe portant le rôle d'une participation sur l'employé rendrait ambigu le lien rôle/projet s'il participe à plusieurs projets. Notre exemple évite la relation n-aire ; si nécessaire modéliser cette association en classe distincte.
- Forum : retour du 20/11 que les liens OWL/SPARQL fonctionnaient côté enseignante ; cela ne prouve pas l'accès actuel aux vidéos pour toi. Le forum du 14/12 confirme les dates. Choix BDD : avis relayé par un auditeur, pas une nouvelle consigne formelle.
- Le [dossier correction du TP](https://par.moodle.lecnam.net/mod/page/view.php?id=997035) liste un SQL, une ontologie Turtle, un OBDA et README pour une base, et un deuxième ensemble optionnel dans des archives externes. Le contenu des archives SharePoint n'a pas été vérifié ici.

## Inventaire de couverture
| Section | ressources | statut / intérêt |
|---|---|---|
| Généralités, objectifs, [planning](https://par.moodle.lecnam.net/course/section.php?id=449091) | annonce, forum, webconférence | page consultée, enregistrements non transcrits |
| [Introduction](https://par.moodle.lecnam.net/course/section.php?id=446855) | présentation 996984 | export non PDF ; contenu non vérifié |
| [Schémas](https://par.moodle.lecnam.net/course/section.php?id=446856), [TD1](https://par.moodle.lecnam.net/course/section.php?id=446857) | PDF 996985, 996990-92 ; vidéo 996986-89 ; fichiers Looping | supports texte disponibles ; vidéos et Looping non contrôlés |
| [Contraintes](https://par.moodle.lecnam.net/course/section.php?id=446858) | 996994-95 | vidéo inventoriée ; présentation non exportée |
| [Données](https://par.moodle.lecnam.net/course/section.php?id=446859), [TD2](https://par.moodle.lecnam.net/course/section.php?id=446860), [TD3](https://par.moodle.lecnam.net/course/section.php?id=446861) | PDF 996996/998, 997000/002/004/005/007/008 ; vidéos alternées | supports extraits, vidéos non transcrites |
| [WS intro](https://par.moodle.lecnam.net/course/section.php?id=446862) | 997010–13 | PDF évolution disponible ; représentation connaissances 997012 export en échec ; vidéos non transcrites |
| [RDF/RDFS](https://par.moodle.lecnam.net/course/section.php?id=446863) | 997014-20 | 2 cours, TP1, corrigé, TP2 extraits ; vidéos non transcrites |
| [OWL](https://par.moodle.lecnam.net/course/section.php?id=446864) | 997021-25 | cours TP corrigé extraits ; TTL et vidéo inventoriés |
| [SPARQL](https://par.moodle.lecnam.net/course/section.php?id=446865) | 997026-30 | cours TP corrigé extraits ; TTL et vidéo inventoriés |
| [RDB/RDF](https://par.moodle.lecnam.net/course/section.php?id=446866) | 997031-35 | cours et TP lus ; page de fichiers lue, archives/vidéos non vérifiées |
| [Projet](https://par.moodle.lecnam.net/course/section.php?id=446884) | 997100-101 | fiche et remise vérifiées intégralement |
| [ERP](https://par.moodle.lecnam.net/course/section.php?id=446867), cas et correction | 997036-46 | support ERP largement graphique, TD et correction extraits ; vidéos non transcrites |
| [API](https://par.moodle.lecnam.net/course/section.php?id=446869), [TP API](https://par.moodle.lecnam.net/course/section.php?id=446870) | 997047-56 | PDF et TP extraits ; vidéos non transcrites |
| [Open Data](https://par.moodle.lecnam.net/course/section.php?id=446871), [TP](https://par.moodle.lecnam.net/course/section.php?id=446872) | 997057-66 | cours/TP extraits ; optionnel pour module ; vidéos non transcrites |
| [Cloud](https://par.moodle.lecnam.net/course/section.php?id=446873) | 997067-70 | PDF extrait ; optionnel ; vidéos non transcrites |
| [Messaging](https://par.moodle.lecnam.net/course/section.php?id=446874), [TP](https://par.moodle.lecnam.net/course/section.php?id=446875), [suite](https://par.moodle.lecnam.net/course/section.php?id=446876) | 997071-85 | cours/TP et lien code extraits ; vidéos non transcrites |
| [Patterns](https://par.moodle.lecnam.net/course/section.php?id=446877), [TP Kafka streams](https://par.moodle.lecnam.net/course/section.php?id=446878) | 997086-93 | cours/TP extraits ; lien code inventorié ; vidéos non transcrites |
| [Regroupement 1](https://par.moodle.lecnam.net/course/section.php?id=446880), [2](https://par.moodle.lecnam.net/course/section.php?id=446881) | 2 et 27 novembre | dates visibles, enregistrements non étudiés |

Les liens individuels vers les étapes prioritaires figurent dans [la correspondance](Correspondance_cours_projet.md). Les contenus ERP, API, messaging, Kafka, Cloud ne sont pas requis par la fiche du mini-projet. Ni déclaration d'exhaustivité vidéo, ni version logicielle fixée par l'enseignante. Voir la documentation d'installation et les preuves de validation de l'exemple.

## Audit dépôt
Main observé : f9f0fcde1dc1c863557f508204e7542d577a23c4 (20/12). Répertoire NFE101 : PDF officiel identique, README de révision, ancien atelier SQL/TTL et guide. Les autres modules ont des README indépendants ; ne pas les modifier. Le README racine contient un ancien lien NFE101 (nom du dossier modifié).
Points forts : guide existant clair, 3 requêtes conformes ; atelier PostgreSQL simple et reproductible sur le papier.
Lacunes : ancien avertissement date 2027 devenu obsolète ; pas de dossier à compléter, pas de mapping importable, pas de fichiers SPARQL autonomes, pas de journal de test, source GTFS générique et licence non confirmée. L'exemple ajoute une durée non présente dans trips.txt, déjà signalée dans le guide. L'ancien atelier est conservé comme révision complémentaire.

## Complément correctif — 20/12/2026
- Session Moodle précédente expirée. L'activité de remise redirigeait vers une erreur SSO ; réouverture vers le formulaire CNAM, tentative sécurisée autorisée par l'étudiant, échec de soumission et timeout navigateur. Impossible de rouvrir le dépôt et les archives SharePoint cette fois-ci. Aucune nouvelle confirmation de date, de vidéo ou de correction n'est donc revendiquée.
- PDF officiel de deux pages relu à partir de la copie Git, hash Git 7533467b712cce8934abc93f1ba3521a759bd259 identique à la copie Moodle de l'audit initial. L'énoncé impose une base relationnelle réelle d'une plateforme ouverte. Conversion JSON/CSV → SQL non explicitée ; avis au forum entre étudiants n'est pas une décision de l'enseignante.
- [Documentation officielle Ontop](https://ontop-vkg.org/tutorial/basic/setup.html), [mapping et requêtes](https://ontop-vkg.org/tutorial/basic/university-1.html), [FAQ](https://ontop-vkg.org/guide/troubleshooting/faq.html) examinées en complément du TP : fenêtres JDBC Drivers, Ontop Mappings, sélecteur Reasoner Ontop, Ontop SPARQL. Ces références vérifient les manipulations proposées, mais ne remplacent pas les captures/vidéos du cours.
- Ressources RDB to RDF à revérifier personnellement dès accès : [PDF TP](https://par.moodle.lecnam.net/mod/resource/view.php?id=997033) et [corrections](https://par.moodle.lecnam.net/mod/page/view.php?id=997035), [cours vidéo](https://par.moodle.lecnam.net/mod/url/view.php?id=997032), TP OWL et SPARQL (liens dans la correspondance). Le précédent inventaire et son analyse restent valables comme traces de l'audit initial, pas comme nouvel accès.
- Les limites GUI sont indiquées : instructions vérifiées par documentation, schémas identifiés comme pédagogiques, aucune capture prétendument issue de Protégé. Les tests CLI sont séparés.
