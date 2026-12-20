# 2. Télécharger et inspecter les données

Source du cours : [Moodle](https://par.moodle.lecnam.net/mod/resource/view.php?id=997033). [Correction analogue](../../02_Exemple_Corrige_Complet/02_Datasets/README.md).
**Travaille dans ce dossier.** Les exemples illustrent la méthode, pas la solution de ton projet.


Depuis ce dossier, PowerShell :
```powershell
New-Item -ItemType Directory -Force originals, transformed | Out-Null
Invoke-WebRequest 'https://www.insee.fr/fr/statistiques/fichier/8740222/cog_ensemble_2026_csv.zip' -OutFile originals/cog_2026.zip
Expand-Archive originals/cog_2026.zip -DestinationPath originals -Force
Get-FileHash originals/cog_2026.zip -Algorithm SHA256
Get-Content originals/v_commune_2026.csv -TotalCount 3
```
Les fichiers de région/département d'origine sont déjà fournis (identiques au ZIP) ; la commune complète n'est pas incluse pour ne pas encombrer Git. Ne modifie pas les originaux. Renseigne [PROVENANCE.md](PROVENANCE.md).
Dans [inspecter.py](inspecter.py), change le nom de fichier si nécessaire, lance `python inspecter.py` depuis ce dossier. Le script aide à lire ; il ne crée ni ton schéma ni tes mappings.
**TODO :** utilise ton outil préféré (Python csv, Excel seulement si tu gardes les zéros initiaux, ou SQL staging). Sélectionne colonnes et périmètre dans des copies CSV sous transformed/. Vérifie les codes uniques et les codes enfants/parents. Ne fabrique aucune ligne. Ne confonds pas région/dept avec commune. Note le nombre initial et final par table et les règles appliquées.


## Point de contrôle
- [ ] J'observe colonnes et formats réels.
- [ ] Les transformations sont tracées.
- [ ] Les clés restent identiques aux sources.

**Suite :** [étape suivante](../03_Base_de_donnees/README.md).
