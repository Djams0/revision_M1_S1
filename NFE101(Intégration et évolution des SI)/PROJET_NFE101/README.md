# NFE101 — atelier guidé : intégration sémantique
**Remise : mardi 22 décembre 2026 à 23 h 59 (heure de Paris).** [Remise Moodle](https://par.moodle.lecnam.net/mod/assign/view.php?id=997101) · [Consignes vérifiées](00_Consignes_et_sources/Consignes_officielles.md).

## Démarrer maintenant
1. Ouvre ce dossier dans VS Code, puis [01_Mon_Projet/README.md](01_Mon_Projet/README.md).
2. En cas de doute sur une notion ou un résultat, ouvre l'étape correspondante dans [l'exemple corrigé](02_Exemple_Corrige_Complet/README.md). Ne copie pas ses données ni ses réponses dans ta remise.
3. Coche [la checklist](CHECKLIST.md) au fil du travail. Garde tes captures authentiques.
4. Rédige personnellement ton PDF. L'IA est autorisée seulement pour compréhension et correction d'erreurs ; explique tout ce que tu rends, indique son usage au début. Les modèles sont des supports d'apprentissage, pas du contenu à remettre.

## Trajet d'une donnée
```mermaid
flowchart LR
  CSV[CSV ouvert] --> SQL[(Tables SQL)]
  SQL --> JDBC[Connexion JDBC]
  OWL[Ontologie OWL] --> Ontop
  JDBC --> Ontop
  MAP[Mappings OBDA] --> Ontop
  SPARQL[Question SPARQL] --> Ontop --> RES[Résultats]
```
La classe indique **ce que signifie** l'objet. Le mapping décrit **où lire** et **comment identifier** l'objet. Ontop interroge la base, sans copier les données dans Protégé.

- [Audit Moodle](00_Consignes_et_sources/Audit_Moodle.md)
- [Correspondance cours / projet](00_Consignes_et_sources/Correspondance_cours_projet.md)
- [Glossaire](GLOSSAIRE.md)
- [Dépannage](03_Aide_et_Depannage/Erreurs_frequentes.md)
- [Vérifier avant remise](03_Aide_et_Depannage/Verification_avant_rendu.md)
