# 8. Tester au fur et à mesure

Source du cours : [Moodle](https://par.moodle.lecnam.net/mod/resource/view.php?id=997033). [Correction analogue](../../02_Exemple_Corrige_Complet/08_Tests_et_validation/README.md).
**Travaille dans ce dossier.** Les exemples illustrent la méthode, pas la solution de ton projet.


Ouvre [journal.md](journal.md) : remplis les preuves réellement obtenues, y compris les erreurs. Contrôle les nombres, quelques lignes, valeurs, IRIs, conditions. Si la jointure ne renvoie rien, compare les IRI des deux mappings. Si filtre numérique bizarre, vérifier SQL et datatype. Si tu modifies une valeur SQL (sur copie de test uniquement), une nouvelle requête Ontop doit refléter l'état de la base sans recréer les triplets ; rétablis la valeur d'origine. Ne fais pas de test destructif sur source réelle.


## Point de contrôle
- [ ] Chaque SELECT source fonctionne.
- [ ] Chaque résultat SPARQL comparé à SQL.
- [ ] J'ai expliqué au moins une erreur ou difficulté réelle.

**Suite :** [étape suivante](../09_Captures_ecran/README.md).

## Tableau de rapprochement à remplir
| Requête | Hypothèse avant test | SQL de comparaison | Résultat observé | Écart / résolution |
|---|---|---|---|---|
| Instances | TODO | TODO | TODO | TODO |
| Jointure | TODO | TODO | TODO | TODO |
| Filtre | TODO | TODO | TODO | TODO |
Procède indépendamment : SQL compte, SPARQL compte, quelques identifiants exacts, cohérence des valeurs et liens multiples. Sans ORDER BY, compare des ensembles. 
**Question :** une jointure à zéro résultat indique-t-elle toujours une absence de données ? Identifie deux causes possibles. 
**Suite :** [captures](../09_Captures_ecran/README.md).
