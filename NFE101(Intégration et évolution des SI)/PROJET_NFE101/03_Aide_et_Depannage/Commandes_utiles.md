# Commandes utiles Windows
- Git : `git status`, `git fetch origin`, `git branch --show-current`, `git diff` ; avant commit, `git status --short` et vérifier qu'aucun .properties, secret ou capture confidentielle n'est suivi.
- PowerShell : `Get-Content fichier.csv -TotalCount 3`, `Get-FileHash fichier.zip -Algorithm SHA256`, `Expand-Archive fichier.zip dossier`.
- MySQL : `mysql -u root -p` (mot de passe interactif, jamais dans la commande), `SELECT VERSION();`, `SHOW DATABASES;`, `USE nom_base;`, `SHOW TABLES;`, `SHOW CREATE TABLE nom_table;`, `SELECT COUNT(*) FROM nom_table;`.
- Protégé : File → Open, File → Save as Turtle, Window → Tabs, Ontop Mappings, Reasoner → Ontop → Start reasoner, Ontop SPARQL → Run query.
Ne pas effacer tes données pour corriger une erreur sans sauvegarde.

- JSON : `Get-FileHash originals/anime-offline-database-minified.json -Algorithm SHA256`, `python inspecter.py` (inspection seule), `Get-Content transformed/NOM.csv -TotalCount 5 -Encoding UTF8`.
