# 3. Construire MA base relationnelle

Source du cours : [Moodle](https://par.moodle.lecnam.net/mod/resource/view.php?id=997033). [Correction analogue](../../02_Exemple_Corrige_Complet/03_Base_de_donnees/schema.sql).
**Travaille dans ce dossier.** Les exemples illustrent la méthode, pas la solution de ton projet.


Ouvre [schema.sql](schema.sql), [import.sql](import.sql), puis [controle.sql](controle.sql). Le cours rappelle qu'une FK pointe vers une PK. SQL connaît les valeurs ; l'ontologie représentera leur sens.
Dans ton client MySQL, crée une base personnelle dédiée (nom à choisir). Crée d'abord les parents, puis enfants ; importe en même ordre. Utilise l'assistant d'import CSV de phpMyAdmin ou client SQL, vérifie le séparateur virgule, encodage UTF-8, les colonnes et ligne d'en-tête. Si tu écris INSERT, échappe l'apostrophe correctement et respecte les types. Pour l'annexe : conserve le SQL que tu as réellement utilisé et un extrait représentatif expliqué si volume important (la fiche demande le .sql ; limite 3 pages annexes).
Dessine le schéma avec cardinalités dans [schema.md](schema.md). Exécute contrôle.sql après adaptation. Capture le modèle et une jointure réussie.


## Point de contrôle
- [ ] Au moins 2 tables liées par vraie FK.
- [ ] Import sans erreur ni doublon.
- [ ] Une jointure renvoie ce que je prédis.

**Suite :** [étape suivante](../04_Ontologie/README.md).
