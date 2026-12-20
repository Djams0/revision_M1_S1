# Exigences vérifiées le 20/12/2026
Sources primaires : [fiche officielle](https://par.moodle.lecnam.net/mod/resource/view.php?id=997100), [activité de remise](https://par.moodle.lecnam.net/mod/assign/view.php?id=997101), [annonce du 27/11](https://par.moodle.lecnam.net/mod/forum/discuss.php?d=84676), [correction du calendrier le 14/12](https://par.moodle.lecnam.net/mod/forum/discuss.php?d=85022).
Le PDF existant dans Git a le même hash Git que celui téléchargé du Moodle : 7533467b712cce8934abc93f1ba3521a759bd259.

## Obligatoire (reformulation)
- Reprendre le TP RDB to RDF sur une base ouverte réelle avec plusieurs tables et au moins deux reliées par FK.
- Construire/adapter une ontologie OWL du domaine ; utiliser **Protégé Desktop**, pas WebProtégé.
- Connecter Ontop par JDBC à la base SQL ; écrire les mappings OBDA ; démarrer le raisonneur Ontop.
- Exécuter au minimum trois questions SPARQL : instances, relation via propriété objet, filtre ou condition.
- Un seul PDF personnel, au plus 5 pages de rapport et 3 pages d'annexes. Nom sur rapport et dans filename (nom_prenom_projetNFE101.pdf).
- Décrire source, URL et schéma, SQL en annexe ; ontologie et Turtle en annexe ; connexion, saisie des mappings, requêtes/résultats, difficultés/solutions. Illustrer par captures Protégé et captures nécessaires.
- Chaque capture doit être plein écran, rubans/barres haut et bas inclus. Éviter d'afficher les secrets.
- Dépôt ouvert le 20/12/2026 09:00 ; clôture annoncée 22/12/2026 23:59. L'activité affichait le bouton de dépôt lors de la mission initiale ; la session corrective n'a pas permis de revérifier ce statut.
- IA : aide à la compréhension et correction d'erreurs autorisées uniquement ; rapport généré par IA expose à non-validation. Indiquer dès le début les parties où elle a servi et pouvoir tout expliquer. Une soutenance individuelle pourra être exigée en cas de doute.

## Recommandations du cours
Le [TP RDB/RDF](https://par.moodle.lecnam.net/mod/resource/view.php?id=997033) utilise MySQL via XAMPP/phpMyAdmin, autorise un autre SGBD, et rassemble les tables dans une seule base pour le plugin. Il recommande des IRI stables, une cible par mapping et le test du SELECT source. Une intégration multi-base est optionnelle dans le TP, inutile ici.
La discussion [choix BDD](https://par.moodle.lecnam.net/mod/forum/discuss.php?d=85026) relaie un conseil de privilégier la variété des relations plutôt que le volume ; la reconstitution CSV est évoquée entre auditeurs, pas comme validation écrite par l'enseignante. L'énoncé n'explicite pas l'acceptation d'une base reconstituée à partir de CSV/JSON. Demander une confirmation : le choix anime est provisoire et ne remplace pas la consigne officielle.

## Suggestions pédagogiques (non imposées)
3 tables, 2 FK, petit périmètre, test SQL par requête SPARQL, sauvegarde des fichiers, capture de toutes les étapes. Prévoir un rapport compact : pas de code généré prêt à remettre. Ne pas introduire Docker ni API.

## Relu dans la mission corrective
La copie du PDF dans Git, vérifiée identique au PDF Moodle lors de la mission initiale, a été récupérée à nouveau et son SHA vérifié. Les deux pages ont été relues. La source exige bien une base relationnelle réelle choisie sur une plateforme ouverte. La date n'est pas inscrite dans ce PDF ; la précédente vérification de l'annonce et du dépôt demeure l'unique preuve de date, **à revérifier**. Voir [audit de la session corrective](Audit_Moodle.md) et [réserve dataset](Choix_dataset_audit.md).
