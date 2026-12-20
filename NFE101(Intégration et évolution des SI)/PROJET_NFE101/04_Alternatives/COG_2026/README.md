# Repli COG 2026 — pas le parcours anime
Si la professeure refuse JSON mais accepte des fichiers relationnels CSV, ce choix reste disponible. Si elle impose une base SQL déjà constituée, le COG CSV possède lui aussi la même réserve : chercher une source SQL native avant de choisir.
Source [Insee COG 2026](https://www.insee.fr/fr/information/8740222), [catalogue Licence Ouverte](https://www.data.gouv.fr/datasets/code-officiel-geographique-1).
Les deux CSV originaux de région/département proviennent du ZIP COG contrôlé lors de la première mission ; 18 régions et 101 départements, identifiants texte REG/DEP. ZIP SHA256 : 5c037e2977c9d476cfe2e7b7f923bbe09a87cbe448c59e492a71ef6a917aa53f. Le troisième fichier commune est facultatif. Pour éviter la complexité, deux tables déjà liées par REG suffisent.
Depuis ce dossier, dans PowerShell :
```powershell
Invoke-WebRequest 'https://www.insee.fr/fr/statistiques/fichier/8740222/cog_ensemble_2026_csv.zip' -OutFile cog_2026.zip
Get-FileHash cog_2026.zip -Algorithm SHA256
Expand-Archive cog_2026.zip -DestinationPath cog_originals
```
Ne pas écraser les fichiers fournis. Déterminer toi-même le périmètre, les PK/FK, les types et les requêtes. Préserver les zéros et codes 2A/2B en texte. Réutiliser les étapes SQL/OWL/Ontop/SPARQL générales de [Mon projet](../../01_Mon_Projet/README.md), ignorer les analogies anime. Le [micro-exercice source ouverte](../../02_Exemple_Corrige_Complet/02_Datasets/Source_ouverte.md) est une démonstration de lecture et contrôle, non un projet OBDA complet.
