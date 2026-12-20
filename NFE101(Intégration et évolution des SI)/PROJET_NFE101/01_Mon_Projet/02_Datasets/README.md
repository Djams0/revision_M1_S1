# 2. Télécharger, inspecter et préparer MES données anime
[TP RDB/RDF](https://par.moodle.lecnam.net/mod/resource/view.php?id=997033) · [Correction bibliothèque](../../02_Exemple_Corrige_Complet/02_Datasets/README.md) · [Exercice JSON indépendant](../../02_Exemple_Corrige_Complet/02_Datasets/JSON_vers_CSV/README.md). Le parcours anime est provisoire jusqu'à confirmation de la professeure.

## 1. Objectif
Le JSON contient des objets et listes imbriquées ; SQL exige des colonnes et des relations. Ne transforme jamais le fichier original. Le script fourni inspecte, pas de transformation évaluée.

## 2. Télécharger la version figée
Dans VS Code, clic droit sur ce dossier → Open in Integrated Terminal (PowerShell). Assure-toi que `Get-Location` se termine par 02_Datasets. Le fichier est grand (~62,3 Mo) ; attend la fin.
```powershell
New-Item -ItemType Directory -Force originals, transformed | Out-Null
Invoke-WebRequest -Uri 'https://github.com/manami-project/anime-offline-database/releases/download/2026-27/anime-offline-database-minified.json' -OutFile 'originals/anime-offline-database-minified.json'
Get-Item 'originals/anime-offline-database-minified.json' | Select-Object Name,Length
Get-FileHash 'originals/anime-offline-database-minified.json' -Algorithm SHA256
python --version
python inspecter.py
```
Attendu : longueur 62331136, SHA256 395be786fb2f98f1fca9e963911b9332110098a080e7e2569902bbc5641d1a41 (métadonnées GitHub du tag et hash recalculé lors de cette mission). En cas de divergence, arrête et télécharge la même release ; ne traite pas du HTML comme JSON. Si Python n'est pas trouvé, essaie `py -3 inspecter.py`. Le script utilise uniquement la bibliothèque standard. Ne pas ouvrir 62 Mo en une seule ligne dans VS Code.
Note tes observations dans [PROVENANCE](PROVENANCE.md) et conserve le fichier localement uniquement.

## 3. Comprendre la structure
Le [schéma source](https://github.com/manami-project/anime-offline-database/blob/2026-27/schemas/anime-offline-database-minified.schema.json) définit la racine `data` (liste), `sources` (liens), `title`, `type`, `episodes`, `status`, `animeSeason` (objet, year facultatif), `studios` (liste de chaînes). Les tags mélangent genres et mots-clés : ne les prends pas si tu as choisi studios. Les liens images ne sont pas nécessaires. Le script affiche quelques titres et relations, évalue les candidats URL MAL, valeurs manquantes et ambiguïtés. Les ID MAL sont un exemple d'option, pas un choix obligatoire ; si plusieurs liens MAL ou pas de lien, exclure de ton périmètre ou choisir une règle justifiée, jamais un ID inventé pour masquer le problème.
Exemple **hors projet** :
```json
{"ref":"L7","titre":"Le Lac imaginaire","themes":["Aventure","Nature"]}
```
Un objet → une ligne livre ; un thème distinct → une ligne thème ; chaque association → une ligne avec les deux références. Fais d'abord [l'exercice JSON](../../02_Exemple_Corrige_Complet/02_Datasets/JSON_vers_CSV/README.md).

## 4. TODO — transformation à faire soi-même
1. Crée un petit échantillon documenté à partir de `data`, sans changer les originaux. Choisis des anime avec identifiant fiable, titre, studios présents ; garde au moins un cas à deux studios si possible. Note tes critères, les exclusions et le nombre exact.
2. Détermine comment obtenir un identifiant stable de chaque anime via une source URI ; ne confonds pas deux IDs provenant de fournisseurs différents. Ne prends jamais le titre comme PK sans preuve d'unicité.
3. Détermine comment identifier les studios (noms bruts ou IDs locaux et table de correspondance). N'assimile pas deux noms différents sans justification ; conserve la valeur initiale. La relation anime/studio peut être plusieurs-à-plusieurs.
4. En t'appuyant sur `json.load` et `csv.DictWriter` de l'exercice indépendant, écris ton propre script `transformer.py` dans ce dossier. Écris trois fichiers CSV cohérents en UTF-8, en-têtes explicites ; ne distribue pas des images ou l'archive entière. Tu peux aussi faire un extrait vérifié à la main si la prof l'accepte. **Aucun script final de transformation anime n'est fourni.**
5. Contrôle par des ensembles : PK uniques, paires association uniques, toutes les FK des enfants présentes dans leur parent ; nombre de lignes avant/après, aucune valeur obligatoire manquante. Vérifie que le type numérique est réel et qu'un zéro épisode peut signifier inconnu (ne l'interprète pas comme durée).
6. Ouvre les trois CSV dans VS Code ou avec Python csv, pas Excel qui peut modifier un ID ou un encodage. Pour vérifier manuellement : `Get-Content transformed/NOM.csv -TotalCount 5 -Encoding UTF8` (remplace NOM).

## 5. Point de contrôle
- [ ] Hash et licence notés ; mes originaux sont intacts et locaux.
- [ ] Je sais pourquoi un tableau JSON n'est pas une FK.
- [ ] Je peux expliquer mon choix d'identifiant et ma règle de gestion des doublons/alias.
- [ ] Les CSV ont des entêtes, les relations sont vérifiables, j'ai noté les nombres réels et exclusions.
- [ ] Je peux retrouver chaque ligne transformée dans la source.
Question : pourquoi deux studios dans un même anime ne doivent-ils pas donner deux lignes anime identiques ?
**Suite :** [base de données](../03_Base_de_donnees/README.md).

**Contrôle de la source effectué le 20/12** : 41 537 objets, 19 755 avec un seul ID MAL reconnu et un studio non vide, 6 043 avec plusieurs studios ; 17 348 sans studio. 8 objets avec plusieurs IDs MAL, 10 976 sans ID MAL reconnu. Les candidats sont donc nombreux ; ce n'est pas ton futur nombre de lignes, ni une validation des alias. L'asset réel n'est pas commité, pour éviter volume et redistribution.
