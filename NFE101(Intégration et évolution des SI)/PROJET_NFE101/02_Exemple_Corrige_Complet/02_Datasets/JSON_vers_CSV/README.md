# Micro-exercice indépendant : objets JSON imbriqués → tables
Données **synthétiques** de livres et thèmes, distinctes de tes anime. Ce n'est pas l'import évalué. Voir aussi la [bibliothèque principale](../../03_Base_de_donnees/README.md).
Objectif : comprendre pourquoi plusieurs valeurs dans une liste ne doivent pas être mises dans une cellule si on veut une FK.
Ouvre [livres.json](livres.json). Il contient deux livres et trois liens vers deux thèmes. Observe qu'un thème peut être partagé et qu'un livre peut avoir plusieurs thèmes.
```mermaid
erDiagram
  LIVRE ||--o{ LIVRE_THEME : porte
  THEME ||--o{ LIVRE_THEME : reference
```
Dans PowerShell depuis ce dossier : `python exemple_transformer.py` (ou `py -3 exemple_transformer.py`). Le script écrit trois CSV dans un **répertoire temporaire**, puis vérifie leurs relations avec SQLite mémoire. Il affiche leur contenu et le résultat d'une requête JOIN. Aucun fichier de projet personnel n'est écrit. Lire la boucle avant de lancer et prédis combien de liens tu verras.
Le résultat attendu : 2 livres, 2 thèmes, 3 liens, 0 orphelin ; le livre L7 a 2 thèmes. Remplace une valeur fictive dans une copie locale du JSON et observe. Question : si un même thème apparaît deux fois dans le tableau, comment garantir une paire unique ? Pourquoi les noms de studios réels doivent être vérifiés avant déduplication ?
En SQL, crée parents avant la liaison ; pour l'import de TES CSV dans MySQL, suis [étape personnelle](../../../01_Mon_Projet/03_Base_de_donnees/README.md). SQLite de cet exercice n'est pas le moteur imposé, ni une validation Ontop. Reprends uniquement l'idée, pas la solution du projet évalué.
