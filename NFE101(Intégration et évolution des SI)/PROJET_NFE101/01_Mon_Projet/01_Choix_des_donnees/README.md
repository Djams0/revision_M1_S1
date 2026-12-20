# 1. Choisir et justifier MA source anime (provisoire)
[Énoncé](https://par.moodle.lecnam.net/mod/resource/view.php?id=997100) · [TP RDB/RDF](https://par.moodle.lecnam.net/mod/resource/view.php?id=997033) · [Correction analogue](../../02_Exemple_Corrige_Complet/01_Choix_des_donnees/README.md) · [Comparatif et preuves](../../00_Consignes_et_sources/Choix_dataset_audit.md).

## 1. Objectif et condition de départ
Monter une vraie base relationnelle à partir d'une source ouverte et être capable d'expliquer chaque choix. **Anime retenu provisoirement avec ton accord ; la conversion JSON → SQL doit être confirmée par l'enseignante.** Ni le sujet ni le forum précédemment étudié ne l'autorisent explicitement. Vérifie également la date de remise ; dernier constat 22/12/2026 23h59, session actuelle Moodle non relue. Pendant cette réserve, installe les outils et fais la bibliothèque ; pas de remise sans choix conforme.

## 2. Source proposée
[Manami anime-offline-database, release 2026-27](https://github.com/manami-project/anime-offline-database/releases/tag/2026-27) ; [licence ODbL/DbCL](https://github.com/manami-project/anime-offline-database/blob/2026-27/LICENSE), agrégation de métadonnées, pas de catalogue d'images à exploiter. Archive JSON de 62,3 Mo, inutile de garder tout le volume dans SQL. Des studios peuvent être absents, multiples ou orthographiés différemment. Les sources URI des anime donnent des identifiants de fournisseurs, pas de garantie d'un ID global par titre. Le studio n'a pas de PK native : tu dois justifier la clé choisie.
Exemple fictif uniquement : « La Comète de papier » a été fabriqué par deux studios fictifs, « Nuage d'encre » et « Lune Bleue ». Si tu les mets dans une seule cellule séparée par virgule, tu ne peux pas mettre de FK fiable ; une table d'association représente les liens.
```mermaid
erDiagram
  LIVRE ||--o{ LIVRE_THEME : porte
  THEME ||--o{ LIVRE_THEME : reference
```
L'exemple livre/thème est indépendant. À toi de décider les classes et clés du domaine anime. Le périmètre minimal peut être un petit nombre (p. ex. 15–30) d'anime réels avec au moins un studio renseigné et des relations variées. C'est une suggestion pédagogique, non un minimum officiel.

## 3. TODO personnel (ne pas copier dans le rapport)
- Confirmation de l'enseignante / lien de la réponse : TODO
- Source, version, licence, date de récupération : TODO
- Domaine et périmètre : TODO
- Quel identifiant stable vais-je préférer, comment tester unicité et absence ? TODO
- Quelles colonnes sont essentielles / inutiles ? TODO
- Trois questions en français (liste, traversée d'une relation, condition) : TODO
- Quel risque si un même anime possède deux studios ? TODO

## 4. Contrôle
- [ ] Je sais distinguer open data, dépôt public et licence.
- [ ] J'ai confirmé que je peux construire la base SQL depuis JSON ou choisi une source conforme.
- [ ] Je comprends qu'un titre n'est pas forcément un identifiant.
- [ ] Je peux expliquer pourquoi une relation plusieurs-à-plusieurs peut exiger une table d'association.
- [ ] Je n'ai pas choisi de données confidentielles ou images protégées.

**Suite :** [téléchargement et inspection](../02_Datasets/README.md). [Repli COG](../../04_Alternatives/COG_2026/README.md), réserve CSV identique.
